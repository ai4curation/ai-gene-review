"""Place a gene's curated sequence features against its AlphaFold model.

What this answers is narrow and deliberately so: for each UniProt feature a GO
claim might rest on -- an active site, a binding residue, a transmembrane helix, a
domain -- is the predicted model confident enough there to be worth citing at all?
A low-confidence region is a prompt to go back to the claim's own evidence, not a
reason to touch the annotation; a confident region corroborates nothing by itself.
The report is written so a reviewer can quote a span and say which it is.
"""

from __future__ import annotations

from dataclasses import asdict, replace
from pathlib import Path
from typing import Any

from ai_gene_review.alphafold.afdb import (
    AlphafoldUnavailable,
    load_confidence,
    load_geometry,
    load_prediction,
    load_uniprot_path,
)
from ai_gene_review.alphafold.features import (
    band_fractions,
    low_confidence_spans,
    mean_plddt,
    ordered_spans,
)
from ai_gene_review.alphafold.models import (
    ADJACENT_MAX_ANGSTROM,
    BOND_MAX_ANGSTROM,
    CA_COMPATIBLE_MAX_ANGSTROM,
    CONFIDENT_CUTOFF,
    LOW_CUTOFF,
    MIN_FOLDED_FLANK,
    AlphafoldEntry,
    ConfidenceSpan,
    DisulfidePlacement,
    DisulfideVerdict,
    FeatureConfidence,
    MembraneContext,
    MembranePlacement,
    ModelGeometry,
    RegionPlacement,
    RegionVerdict,
    ResidueGeometry,
    StructuralEvidenceReport,
    StructureConfidence,
    distance,
)
from ai_gene_review.alphafold.targets import gene_uniprot_file
from ai_gene_review.sequence_read.core import Feature, ProteinRecord, read_uniprot

#: UniProt feature types a molecular-function or cellular-component claim rests on.
REVIEW_FEATURE_TYPES: tuple[str, ...] = (
    "ACT_SITE",
    "BINDING",
    "SITE",
    "DNA_BIND",
    "ZN_FING",
    "DOMAIN",
    "MOTIF",
    "COILED",
    "TRANSMEM",
    "INTRAMEM",
    "SIGNAL",
    "TRANSIT",
    "PROPEP",
    "CHAIN",
    "REGION",
)

#: The feature types whose placement in the model's ordered blocks is read as well
#: as their confidence, because confidence alone cannot tell an anchor from a
#: helix packed into a domain. ``INTRAMEM`` counts: it is membrane-embedded, so it
#: shares a membrane domain's block with the segments around it.
MEMBRANE_FEATURE_TYPES: tuple[str, ...] = ("TRANSMEM", "INTRAMEM")

#: UniProt's ``PE`` levels, so a caveat can name the one the entry carries.
PROTEIN_EXISTENCE = {
    1: "evidence at protein level",
    2: "evidence at transcript level",
    3: "inferred from homology",
    4: "predicted",
    5: "uncertain",
}

STANDING_CAVEAT = (
    "pLDDT is the model's confidence in its own coordinates, not evidence for or "
    "against a function: a confident region corroborates no annotation on its own, "
    "and a low-confidence region is a prompt to re-read the claim's own evidence."
)

MEMBRANE_CAVEAT = (
    "The model places {segments} inside an ordered block that keeps foldable "
    "sequence on both sides. Confidence on the segment says nothing here: a "
    "membrane anchor and a helix packed into a folded domain both model as "
    "well-ordered, and only where the segment sits in the block decomposition "
    "separates them. Read the segment's own evidence, and check whether the "
    "feature was asserted by the rule or signature now being assessed."
)

DISULFIDE_CAVEAT = (
    "A disulfide the model forms is the weakest kind of corroboration: AlphaFold "
    "reproduces the pairings it is confident of, and the structures these bonds "
    "were read off are in its training data, so a 'bonded' row is not independent "
    "evidence. The informative row is a 'separated' pairing in a confidently "
    "modelled region."
)


def classify_region(
    confidence: StructureConfidence, start: int, end: int
) -> RegionPlacement:
    """Verdict, mean and minimum pLDDT for one 1-based inclusive range.

    A range that runs past the end of the model is assessed over the overlap
    only, and ``assessed_start``/``assessed_end`` record that, so a clipped span
    is never quoted as if the model covered all of it.

    >>> conf = StructureConfidence("P1", (95.0, 93.0, 20.0, 18.0), "MKTA")
    >>> classify_region(conf, 1, 2).verdict.value
    'well_ordered'
    >>> classify_region(conf, 3, 4).verdict.value
    'likely_disordered'
    >>> classify_region(conf, 9, 12).verdict.value
    'out_of_range'
    >>> placed = classify_region(conf, 2, 9)
    >>> placed.clipped, placed.assessed_start, placed.assessed_end
    (True, 2, 4)
    """
    if end < 1 or start > confidence.length:
        return RegionPlacement(start=start, end=end, verdict=RegionVerdict.OUT_OF_RANGE)
    lo, hi = max(1, start), min(confidence.length, end)
    mean = confidence.mean_over(lo, hi)
    minimum = min(confidence.plddt[lo - 1 : hi])
    if mean >= CONFIDENT_CUTOFF:
        verdict = RegionVerdict.WELL_ORDERED
    elif mean >= LOW_CUTOFF:
        verdict = RegionVerdict.PARTLY_ORDERED
    else:
        verdict = RegionVerdict.LIKELY_DISORDERED
    return RegionPlacement(
        start=start,
        end=end,
        verdict=verdict,
        mean_plddt=round(mean, 2),
        min_plddt=round(minimum, 2),
        assessed_start=lo,
        assessed_end=hi,
    )


def feature_confidence(
    record: ProteinRecord,
    confidence: StructureConfidence,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> list[FeatureConfidence]:
    """Every curated feature of the given types, with the model's confidence on it.

    A feature covering the whole modelled sequence is left out: its mean pLDDT is
    the report's own ``mean_plddt``, so the row restates the model-wide figure
    rather than saying anything about the feature. UniProt annotates such spans
    freely -- ``CHAIN 1..N`` on every entry that is not processed -- and they
    would otherwise dominate the table. Only exactly-full-span features are
    dropped: a ``REGION`` over most of a scaffold is kept, since its mean can
    differ from the model-wide one.
    """
    rows = [
        FeatureConfidence(
            feature_type=feature.type,
            placement=classify_region(confidence, feature.start, feature.end),
            note=feature.note,
            evidence=feature.evidence,
        )
        for feature in record.of_type(*feature_types)
        if not (feature.start <= 1 and feature.end >= confidence.length)
    ]
    return sorted(rows, key=lambda row: (row.start, row.end, row.feature_type))


def _containing_block(
    ordered: list[ConfidenceSpan], start: int, end: int
) -> ConfidenceSpan | None:
    """The ordered span overlapping ``start..end`` most, or ``None`` if none does.

    A segment straddling the edge of a block belongs to the block holding most of
    it; ties go to the earlier span, which is the order ``ordered_spans`` returns.
    """
    best: tuple[int, ConfidenceSpan] | None = None
    for span in ordered:
        overlap = min(span.end, end) - max(span.start, start) + 1
        if overlap > 0 and (best is None or overlap > best[0]):
            best = (overlap, span)
    return best[1] if best else None


def _separated_by_linker(
    ordered: list[ConfidenceSpan],
    linkers: list[ConfidenceSpan],
    block: ConfidenceSpan,
    *,
    before: bool,
) -> bool:
    """Whether a low-confidence span separates ``block`` from the sequence on one side.

    Not simple adjacency. Both span lists need a run of five residues, so a
    stretch that crosses the cutoff every few residues yields neither an ordered
    nor a low-confidence span, and a block can sit next to such a stretch with the
    real linker further out: O27227's C-terminal block starts at 204 behind a
    seven-residue blip at pLDDT 74, with the 43.8 linker at 169-183 beyond it. So
    the question asked is whether, moving outwards from the block, a
    low-confidence span comes before any ordered block long enough to fold.

    >>> from ai_gene_review.alphafold.models import ConfidenceBand
    >>> body = ConfidenceSpan(1, 168, ConfidenceBand.VERY_HIGH, 96.6)
    >>> blip = ConfidenceSpan(196, 202, ConfidenceBand.CONFIDENT, 74.25)
    >>> anchor = ConfidenceSpan(204, 238, ConfidenceBand.CONFIDENT, 87.7)
    >>> linker = ConfidenceSpan(169, 183, ConfidenceBand.VERY_LOW, 43.81)
    >>> _separated_by_linker([body, blip, anchor], [linker], anchor, before=True)
    True
    >>> _separated_by_linker([body, blip, anchor], [linker], body, before=True)
    False

    A span long enough to fold *is* what stops the search, which is the whole
    point of not testing adjacency: put the body between the linker and the
    anchor and the two are no longer separated.

    >>> moved = ConfidenceSpan(190, 300, ConfidenceBand.VERY_HIGH, 95.0)
    >>> far = ConfidenceSpan(320, 360, ConfidenceBand.CONFIDENT, 87.7)
    >>> _separated_by_linker([blip, moved, far], [linker], far, before=True)
    False
    """
    outward = [
        span.end if before else span.start
        for span in linkers
        if (span.end < block.start if before else span.start > block.end)
    ]
    if not outward:
        return False
    nearest = max(outward) if before else min(outward)
    intervening = (
        range(nearest + 1, block.start) if before else range(block.end + 1, nearest)
    )
    return not any(
        span.length >= MIN_FOLDED_FLANK
        and span.start in intervening
        and span.end in intervening
        for span in ordered
    )


def _membrane_comment(row: MembranePlacement) -> str:
    """One sentence saying what the block decomposition shows for this segment."""
    if row.context is MembraneContext.OUT_OF_RANGE:
        return "The model does not reach this segment, so it places it nowhere."
    if row.context is MembraneContext.NOT_IN_ORDERED_BLOCK:
        return (
            "No ordered block covers this segment: the model is not confident "
            "enough here to say where the segment sits, which is a prompt to read "
            "the segment's own evidence rather than a reading against it."
        )
    block = f"{row.block_start}..{row.block_end}"
    clipped = (
        f" The model covers only {row.assessed_start}..{row.assessed_end} of the "
        "segment, so the confidence and the ordered flanks are measured over that "
        "part alone."
        if row.clipped
        else ""
    )
    if row.context is MembraneContext.SHARED_ORDERED_BLOCK:
        return (
            f"Ordered block {block} carries {row.segments_in_block} annotated "
            "membrane segments, so the model places them together, as it would a "
            f"polytopic membrane domain.{clipped}"
        )
    if row.context is MembraneContext.OWN_ORDERED_BLOCK:
        linker = (
            " A low-confidence span separates the block from the rest of the protein."
            if row.linker_before or row.linker_after
            else ""
        )
        others = (
            f" The entry carries {row.segments_in_entry} membrane segments in all, "
            "so read this row with the rest: a polytopic protein's confidence dips "
            "between helices, which puts some of them in blocks of their own."
            if row.segments_in_entry > 1
            else ""
        )
        return (
            f"The segment accounts for ordered block {block}, which keeps only "
            f"{row.ordered_before} ordered residue(s) before it and "
            f"{row.ordered_after} after: the model places it apart from any "
            f"folded body, which is what an anchor looks like.{linker}{others}"
            f"{clipped}"
        )
    return (
        f"The segment sits inside ordered block {block}, which keeps "
        f"{row.ordered_before} ordered residue(s) before it and "
        f"{row.ordered_after} after -- enough on both sides to fold. The model "
        "places the segment within a folded block rather than apart from one; "
        f"confidence on the segment itself does not distinguish the two.{clipped}"
    )


def membrane_placement(
    record: ProteinRecord,
    confidence: StructureConfidence,
    *,
    ordered: list[ConfidenceSpan] | None = None,
    low_confidence: list[ConfidenceSpan] | None = None,
) -> list[MembranePlacement]:
    """Each curated membrane segment, read against the model's ordered blocks.

    ``feature_confidence`` already reports how confidently the model places a
    ``TRANSMEM`` row, and that figure is the one thing a membrane claim cannot be
    read from: an anchor and a helix buried in a folded domain both come out
    well-ordered. This says where the segment sits instead -- which ordered block
    holds it, how much ordered sequence the block keeps on each side, how many
    membrane segments share it, and whether a low-confidence linker separates it.

    Unconditional: unlike ``feature_confidence`` this takes no ``feature_types``,
    because these rows answer a different question and a caller narrowing the
    confidence table is not asking for the membrane one to go away.

    >>> rec = ProteinRecord(accession="P1", sequence="M" * 30, crc64="",
    ...                     sequence_version=1,
    ...                     features=[Feature("TRANSMEM", 21, 30)])
    >>> conf = StructureConfidence("P1", (30.0,) * 20 + (95.0,) * 10, "M" * 30)
    >>> row, = membrane_placement(rec, conf)
    >>> row.context.value, row.block_start, row.linker_before
    ('own_ordered_block', 21, True)
    """
    spans = ordered_spans(confidence) if ordered is None else ordered
    linkers = (
        low_confidence_spans(confidence) if low_confidence is None else low_confidence
    )
    features = sorted(
        record.of_type(*MEMBRANE_FEATURE_TYPES), key=lambda f: (f.start, f.end)
    )
    # Resolve every segment's block once. A block's segments are the ones it holds
    # -- those overlapping it more than any other block -- so the count below is by
    # identity against this mapping, not by overlap: a segment whose own block is
    # the next one along can edge a residue or two into this one, and counting that
    # would flip the reading to polytopic.
    held_by = {
        id(feature): _containing_block(
            spans, max(1, feature.start), min(confidence.length, feature.end)
        )
        for feature in features
    }
    rows: list[MembranePlacement] = []
    for feature in features:
        if feature.end < 1 or feature.start > confidence.length:
            rows.append(
                MembranePlacement(
                    feature_type=feature.type,
                    start=feature.start,
                    end=feature.end,
                    context=MembraneContext.OUT_OF_RANGE,
                    segments_in_entry=len(features),
                    note=feature.note,
                    evidence=feature.evidence,
                )
            )
            continue
        lo, hi = max(1, feature.start), min(confidence.length, feature.end)
        mean = round(confidence.mean_over(lo, hi), 2)
        block = held_by[id(feature)]
        if block is None:
            rows.append(
                MembranePlacement(
                    feature_type=feature.type,
                    start=feature.start,
                    end=feature.end,
                    context=MembraneContext.NOT_IN_ORDERED_BLOCK,
                    segments_in_entry=len(features),
                    mean_plddt=mean,
                    assessed_start=lo,
                    assessed_end=hi,
                    note=feature.note,
                    evidence=feature.evidence,
                )
            )
            continue
        before = max(0, lo - block.start)
        after = max(0, block.end - hi)
        sharing = sum(1 for other in features if held_by[id(other)] is block)
        if sharing > 1:
            context = MembraneContext.SHARED_ORDERED_BLOCK
        elif max(before, after) < MIN_FOLDED_FLANK:
            context = MembraneContext.OWN_ORDERED_BLOCK
        else:
            context = MembraneContext.WITHIN_LARGER_BLOCK
        rows.append(
            MembranePlacement(
                feature_type=feature.type,
                start=feature.start,
                end=feature.end,
                context=context,
                block_start=block.start,
                block_end=block.end,
                ordered_before=before,
                ordered_after=after,
                segments_in_block=sharing,
                segments_in_entry=len(features),
                linker_before=_separated_by_linker(spans, linkers, block, before=True),
                linker_after=_separated_by_linker(spans, linkers, block, before=False),
                mean_plddt=mean,
                assessed_start=lo,
                assessed_end=hi,
                note=feature.note,
                evidence=feature.evidence,
            )
        )
    return [replace(row, comment=_membrane_comment(row)) for row in rows]


def _plddt_at(confidence: StructureConfidence, *positions: int) -> float | None:
    """Lowest pLDDT over the given positions, or ``None`` outside the model."""
    if any(not 1 <= position <= confidence.length for position in positions):
        return None
    return round(min(confidence.at(position) for position in positions), 2)


def _nearest_cysteine(
    geometry: ModelGeometry, position: int
) -> tuple[int | None, float | None]:
    """The closest *other* modelled cysteine's Sγ, and how far away it is.

    This is all a monomer model can say about an interchain bond: whether it
    leaves the annotated cysteine free, or pairs it with something else.
    """
    origin = geometry.at(position)
    if origin is None or origin.sg is None:
        return None, None
    best: tuple[float, int] | None = None
    for number, other in geometry.residues.items():
        if number == position or other.residue != "C" or other.sg is None:
            continue
        gap = distance(origin.sg, other.sg)
        if best is None or gap < best[0]:
            best = (gap, number)
    if best is None:
        return None, None
    return best[1], round(best[0], 2)


def _unplaceable(
    first: int,
    second: int | None,
    residues: list[ResidueGeometry | None],
    feature: Feature,
) -> DisulfidePlacement | None:
    """The row for a pairing the model cannot be asked about, or ``None``.

    Two cases: a position the model does not cover, and a position where the
    model's residue is not a cysteine, which means the model was built on another
    sequence version or isoform and every position here is shifted.
    """
    if any(residue is None for residue in residues):
        return DisulfidePlacement(
            first=first,
            second=second,
            verdict=DisulfideVerdict.OUT_OF_RANGE,
            comment="The model does not cover both annotated positions.",
            note=feature.note,
            evidence=feature.evidence,
        )
    wrong = [
        residue
        for residue in residues
        if residue is not None and residue.residue != "C"
    ]
    if wrong:
        found = ", ".join(f"{residue.residue}{residue.position}" for residue in wrong)
        return DisulfidePlacement(
            first=first,
            second=second,
            verdict=DisulfideVerdict.NOT_A_CYSTEINE,
            comment=(
                f"The model has {found} where UniProt annotates a cysteine, so it "
                "is built on a different sequence and the positions do not line up."
            ),
            note=feature.note,
            evidence=feature.evidence,
        )
    return None


def _is_alternate(note: str) -> bool:
    """Whether UniProt records this pairing as one of a mutually exclusive set.

    ``/note="Alternate"`` means the entry lists several connectivities over the
    same cysteines, so any one model forms one of them and necessarily leaves the
    others open. ENDOU is the case that showed this: six of its fourteen rows are
    alternates, and all six read ``separated`` against the connectivity the model
    did choose.

    >>> _is_alternate("Alternate"), _is_alternate("Interchain")
    (True, False)
    """
    return "alternate" in note.lower()


def _paired_verdict(
    sg_gap: float | None, ca_gap: float, min_plddt: float | None, alternate: bool
) -> tuple[DisulfideVerdict, str]:
    """Verdict and reading for a pairing both of whose cysteines the model covers."""
    if sg_gap is None:
        # No Sγ in the file, so the bond itself cannot be seen; Cα-Cα is the
        # fallback the pilot named, and it can only say compatible or not.
        if ca_gap <= CA_COMPATIBLE_MAX_ANGSTROM:
            return (
                DisulfideVerdict.ADJACENT,
                f"The model file carries no Sγ atom. Cα-Cα is {ca_gap} Å, within "
                "the 3.8-6.8 Å a disulfide spans, so the pairing is compatible "
                "with the backbone; whether the bond is drawn cannot be read here.",
            )
        return (
            DisulfideVerdict.SEPARATED,
            f"The model file carries no Sγ atom, and Cα-Cα is {ca_gap} Å, beyond "
            "the reach of a disulfide whatever the side chains do.",
        )
    if sg_gap <= BOND_MAX_ANGSTROM:
        return (
            DisulfideVerdict.BONDED,
            f"The model forms this bond: Sγ-Sγ {sg_gap} Å, the canonical 2.0 Å.",
        )
    if sg_gap <= ADJACENT_MAX_ANGSTROM:
        return (
            DisulfideVerdict.ADJACENT,
            f"The sulfurs face each other at {sg_gap} Å but are not at bonding "
            "distance, as a reduced pair would sit.",
        )
    if alternate:
        tail = (
            "UniProt records this as an alternative connectivity, so the model "
            "forming a different pairing over the same cysteines is expected and "
            "is not a discrepancy."
        )
    elif min_plddt is not None and min_plddt >= CONFIDENT_CUTOFF:
        tail = (
            "Both cysteines are confidently modelled, so this is worth reading "
            "against the bond's own evidence."
        )
    else:
        tail = (
            "Confidence is low at one or both cysteines, so the separation says little."
        )
    return (
        DisulfideVerdict.SEPARATED,
        f"The model places the sulfurs {sg_gap} Å apart, so it does not form this "
        f"pairing. {tail}",
    )


def _place_disulfide(
    feature: Feature, geometry: ModelGeometry, confidence: StructureConfidence
) -> DisulfidePlacement:
    """One ``DISULFID`` feature placed against the model's coordinates."""
    first = feature.start
    second = feature.end if feature.end != feature.start else None
    positions = [first] if second is None else [first, second]

    blocked = _unplaceable(
        first, second, [geometry.at(position) for position in positions], feature
    )
    if blocked is not None:
        return blocked

    min_plddt = _plddt_at(confidence, *positions)
    if second is None:
        partner, gap = _nearest_cysteine(geometry, first)
        if partner is None:
            reading = "The model has no other cysteine to compare it with."
        elif gap is not None and gap <= BOND_MAX_ANGSTROM:
            reading = f"The monomer model bonds it to Cys{partner} instead, at {gap} Å."
        else:
            reading = f"The nearest modelled cysteine is Cys{partner} at {gap} Å, so the model leaves this one free."
        return DisulfidePlacement(
            first=first,
            second=None,
            verdict=DisulfideVerdict.UNPAIRED,
            min_plddt=min_plddt,
            nearest_cysteine=partner,
            nearest_sg_distance=gap,
            comment=(
                "UniProt annotates one side only, as it does for an interchain "
                f"bond, and a monomer model has no partner chain. {reading}"
            ),
            note=feature.note,
            evidence=feature.evidence,
        )

    begin, finish = geometry.residues[first], geometry.residues[second]
    sg_gap = (
        round(distance(begin.sg, finish.sg), 2)
        if begin.sg is not None and finish.sg is not None
        else None
    )
    ca_gap = round(distance(begin.ca, finish.ca), 2)
    alternate = _is_alternate(feature.note)
    verdict, comment = _paired_verdict(sg_gap, ca_gap, min_plddt, alternate)
    return DisulfidePlacement(
        first=first,
        second=second,
        verdict=verdict,
        sg_distance=sg_gap,
        ca_distance=ca_gap,
        min_plddt=min_plddt,
        alternate=alternate,
        comment=comment,
        note=feature.note,
        evidence=feature.evidence,
    )


def disulfide_placement(
    record: ProteinRecord,
    geometry: ModelGeometry,
    confidence: StructureConfidence,
) -> list[DisulfidePlacement]:
    """Every curated ``DISULFID`` pairing, placed by the model's own geometry.

    ``DISULFID`` is deliberately not in :data:`REVIEW_FEATURE_TYPES`: UniProt
    writes a bond as the range between its two cysteines, so averaging pLDDT over
    it scores the intervening loop and says nothing about the pairing. What a
    model can answer is geometric -- are the two sulfurs at bonding distance --
    and that is what this reports.
    """
    return [
        _place_disulfide(feature, geometry, confidence)
        for feature in sorted(
            record.of_type("DISULFID"), key=lambda f: (f.start, f.end)
        )
    ]


def build_report(
    record: ProteinRecord,
    confidence: StructureConfidence,
    *,
    entry: AlphafoldEntry | None = None,
    geometry: ModelGeometry | None = None,
    gene: str | None = None,
    organism: str | None = None,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> StructuralEvidenceReport:
    """Assemble the per-gene structural-evidence report.

    ``geometry`` is optional: without it the report carries no
    ``disulfide_placement`` rows, since a pairing cannot be judged from
    confidence alone.

    >>> rec = ProteinRecord(accession="P1", sequence="MKTA", crc64="", sequence_version=1)
    >>> conf = StructureConfidence("P1", (95.0, 93.0, 20.0, 18.0), "MKTA")
    >>> report = build_report(rec, conf, gene="X")
    >>> report.sequence_matches_uniprot, round(report.mean_plddt, 2)
    (True, 56.5)
    """
    caveats = [STANDING_CAVEAT]
    ordered = ordered_spans(confidence)
    linkers = low_confidence_spans(confidence)
    membranes = membrane_placement(
        record, confidence, ordered=ordered, low_confidence=linkers
    )
    interior = [
        row for row in membranes if row.context is MembraneContext.WITHIN_LARGER_BLOCK
    ]
    if interior:
        segments = ", ".join(f"{row.start}..{row.end}" for row in interior)
        plural = "segment" if len(interior) == 1 else "segments"
        caveats.append(MEMBRANE_CAVEAT.format(segments=f"{plural} {segments}"))
    disulfides = (
        disulfide_placement(record, geometry, confidence)
        if geometry is not None
        else []
    )
    if disulfides:
        caveats.append(DISULFIDE_CAVEAT)
        unformed = [
            row
            for row in disulfides
            if row.verdict is DisulfideVerdict.SEPARATED
            and not row.alternate
            and row.min_plddt is not None
            and row.min_plddt >= CONFIDENT_CUTOFF
        ]
        if unformed:
            pairs = ", ".join(f"{row.first}..{row.second}" for row in unformed)
            caveats.append(
                f"The model does not form {len(unformed)} annotated disulfide(s) "
                f"({pairs}) despite modelling both cysteines confidently. Read the "
                "pairing's own evidence: a curated bond read off a crystal "
                "structure outranks the model, and the usual cause is that the "
                "bond forms in a state or an oligomer the monomer model is not in."
            )
    matches = record.sequence == confidence.sequence if record.sequence else None
    if matches is False:
        # A leading AFDB fragment (F1) starts at residue 1, so it is a prefix of the
        # record. Anything else is a different sequence -- an updated entry, or an
        # isoform (AFDB models Q09666 as isoform 2) -- which silently shifts every
        # feature position below. Length alone cannot tell the two apart.
        if record.sequence.startswith(confidence.sequence):
            caveats.append(
                f"The cached model covers {confidence.length} of the record's "
                f"{len(record.sequence)} residues: AFDB fragments long proteins, so "
                "positions beyond the fragment are not assessed here."
            )
        else:
            caveats.append(
                f"The model sequence ({confidence.length} residues) is not a prefix "
                f"of the cached UniProt sequence ({len(record.sequence)} residues), "
                "so the model is built on a different sequence -- another version or "
                "isoform of the entry. Every feature position below is placed against "
                "that sequence rather than this one and needs rechecking before it is "
                "cited."
            )
    if record.of_type("SIGNAL", "TRANSIT", "PROPEP"):
        caveats.append(
            "Cleaved segments (signal, transit, propeptide -- including a "
            "C-terminal GPI-anchor propeptide) model poorly by construction; low "
            "pLDDT there says nothing about the mature protein."
        )
    existence = record.protein_existence
    if existence is not None and existence != 1:
        # AFDB models every UniProt entry, pseudogene-derived conceptual ORFs
        # included, and folds them as confidently as anything else. A confident
        # model of a sequence no one has observed as a protein is not evidence
        # that the protein is made; ATP6AP1L is the worked case.
        caveats.append(
            f"UniProt records this entry as PE {existence}, "
            f"{PROTEIN_EXISTENCE.get(existence, 'an unrecognised level')}: AFDB "
            "models the conceptual sequence whether or not a protein is made, so "
            "confidence here speaks to foldability, not to the product existing."
        )

    return StructuralEvidenceReport(
        accession=confidence.accession,
        gene=gene,
        organism=organism,
        model_version=confidence.model_version
        or (entry.model_version if entry else None),
        model_source=confidence.source,
        modelled_length=confidence.length,
        mean_plddt=round(mean_plddt(confidence), 2),
        band_fractions={
            band: round(fraction, 4)
            for band, fraction in band_fractions(confidence).items()
        },
        sequence_matches_uniprot=matches,
        low_confidence_spans=linkers,
        ordered_spans=ordered,
        feature_confidence=feature_confidence(record, confidence, feature_types),
        membrane_placement=membranes,
        disulfide_placement=disulfides,
        caveats=caveats,
    )


def _report_from_record(
    record: ProteinRecord,
    *,
    gene: str | None,
    organism: str | None,
    cache_dir: Path | None,
    feature_types: tuple[str, ...],
) -> StructuralEvidenceReport:
    """Build the report for a record whose model is already cached."""
    confidence = load_confidence(record.accession, cache_dir)
    geometry = load_geometry(record.accession, cache_dir)
    try:
        entry: AlphafoldEntry | None = load_prediction(record.accession, cache_dir)
    except AlphafoldUnavailable:
        entry = None
    return build_report(
        record,
        confidence,
        entry=entry,
        geometry=geometry,
        gene=gene,
        organism=organism,
        feature_types=feature_types,
    )


def report_for_gene(
    organism: str,
    gene: str,
    *,
    genes_root: Path = Path("genes"),
    cache_dir: Path | None = None,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> StructuralEvidenceReport:
    """Build the report for a gene folder from the cached UniProt record and model."""
    uniprot = gene_uniprot_file(organism, gene, genes_root)
    if not uniprot.is_file():
        raise FileNotFoundError(
            f"{uniprot} not found; run `just fetch-gene {organism} {gene}` first"
        )
    return _report_from_record(
        read_uniprot(uniprot),
        gene=gene,
        organism=organism,
        cache_dir=cache_dir,
        feature_types=feature_types,
    )


def report_for_accession(
    accession: str,
    *,
    cache_dir: Path | None = None,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> StructuralEvidenceReport:
    """Build the report for an accession with no folder under ``genes/``.

    Reads the UniProt record from the AFDB cache rather than from a gene folder,
    so a rule member can be reported on without a review being created for it.
    The report is identical in every other way, caveats included, and carries no
    ``gene`` or ``organism``: nothing here knows them.

    An older rule's member list can name an accession UniProt has since made
    secondary. The record is then cached under the name it was asked for while
    the model and prediction are keyed on the entry's primary accession, so say
    which accession to use rather than report the model as uncached.
    """
    record = read_uniprot(load_uniprot_path(accession, cache_dir))
    if record.accession != accession:
        raise AlphafoldUnavailable(
            f"the UniProt record cached for {accession} is entry "
            f"{record.accession}, so {accession} is a secondary accession; "
            f"AFDB keys on the primary one, so fetch and report on "
            f"{record.accession}"
        )
    return _report_from_record(
        record,
        gene=None,
        organism=None,
        cache_dir=cache_dir,
        feature_types=feature_types,
    )


def _span_dict(span: ConfidenceSpan) -> dict[str, Any]:
    """A span as plain YAML-friendly data."""
    return {
        "start": span.start,
        "end": span.end,
        "length": span.length,
        "band": span.band.value,
        "mean_plddt": round(span.mean_plddt, 2),
    }


def _feature_dict(row: FeatureConfidence) -> dict[str, Any]:
    """A placed feature as plain data.

    ``assessed_start``/``assessed_end`` appear only when the model covers part of
    the feature, where the pLDDT values describe the overlap and not the span.
    """
    return {
        "feature_type": row.feature_type,
        "start": row.start,
        "end": row.end,
        **(
            {
                "assessed_start": row.placement.assessed_start,
                "assessed_end": row.placement.assessed_end,
                "clipped": True,
            }
            if row.clipped
            else {}
        ),
        "verdict": row.verdict.value,
        "mean_plddt": row.mean_plddt,
        "min_plddt": row.min_plddt,
        **({"note": row.note} if row.note else {}),
        **({"evidence": row.evidence} if row.evidence else {}),
    }


def _membrane_dict(row: MembranePlacement) -> dict[str, Any]:
    """A placed membrane segment as plain data.

    The block fields are emitted only when a block holds the segment: a segment
    the model is unsure of, or does not reach, has none to report.
    """
    return {
        "feature_type": row.feature_type,
        "start": row.start,
        "end": row.end,
        "context": row.context.value,
        **(
            {
                "assessed_start": row.assessed_start,
                "assessed_end": row.assessed_end,
                "clipped": True,
            }
            if row.clipped
            else {}
        ),
        **(
            {
                "block_start": row.block_start,
                "block_end": row.block_end,
                "ordered_before": row.ordered_before,
                "ordered_after": row.ordered_after,
                "segments_in_block": row.segments_in_block,
                "linker_before": row.linker_before,
                "linker_after": row.linker_after,
            }
            if row.block_start is not None
            else {}
        ),
        "segments_in_entry": row.segments_in_entry,
        **({"mean_plddt": row.mean_plddt} if row.mean_plddt is not None else {}),
        "comment": row.comment,
        **({"note": row.note} if row.note else {}),
        **({"evidence": row.evidence} if row.evidence else {}),
    }


def _disulfide_dict(row: DisulfidePlacement) -> dict[str, Any]:
    """A placed disulfide pairing as plain data.

    Only the measurements the row actually carries are emitted: an interchain row
    has no pair distances, and a paired row no nearest-cysteine fields.
    """
    return {
        "first": row.first,
        **({"second": row.second} if row.second is not None else {"interchain": True}),
        "verdict": row.verdict.value,
        **({"sg_distance": row.sg_distance} if row.sg_distance is not None else {}),
        **({"ca_distance": row.ca_distance} if row.ca_distance is not None else {}),
        **({"min_plddt": row.min_plddt} if row.min_plddt is not None else {}),
        **(
            {
                "nearest_cysteine": row.nearest_cysteine,
                "nearest_sg_distance": row.nearest_sg_distance,
            }
            if row.nearest_cysteine is not None
            else {}
        ),
        **({"alternate": True} if row.alternate else {}),
        "comment": row.comment,
        **({"note": row.note} if row.note else {}),
        **({"evidence": row.evidence} if row.evidence else {}),
    }


def report_to_dict(report: StructuralEvidenceReport) -> dict[str, Any]:
    """The report as plain data, ready to dump as YAML beside a review."""
    data = asdict(report)
    data["low_confidence_spans"] = [
        _span_dict(span) for span in report.low_confidence_spans
    ]
    data["ordered_spans"] = [_span_dict(span) for span in report.ordered_spans]
    data["feature_confidence"] = [
        _feature_dict(row) for row in report.feature_confidence
    ]
    data["membrane_placement"] = [
        _membrane_dict(row) for row in report.membrane_placement
    ]
    data["disulfide_placement"] = [
        _disulfide_dict(row) for row in report.disulfide_placement
    ]
    return data
