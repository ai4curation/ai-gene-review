"""Tests for :mod:`ai_gene_review.validation.quote_truncation`.

A ``supporting_text`` that ends on a hyphen is usually a quote that was copied
out of a line-wrapped source and cut in the middle of a word. The quote still
passes ``validate-quotes``, because that check collapses whitespace before
matching, so nothing in the corpus notices that the claim lost the very term it
was adduced for (``formation of L-aspartate-`` for aspartate-semialdehyde
dehydrogenase, whose product is L-aspartate-4-semialdehyde).

These tests pin the three cases apart: a cut inside a word on one line, a cut at
a line wrap, and a quote that merely ends at a real hyphenated token boundary.
"""

from __future__ import annotations

import pytest

from ai_gene_review.validation.quote_truncation import (
    CutKind,
    _delimited_token,
    _FOLD,
    _fold,
    audit_files,
    find_truncation,
    scan_document,
)


def test_quote_not_ending_in_hyphen_is_not_a_cut() -> None:
    """A quote that ends on a word is not a truncation candidate."""
    assert find_truncation("formation of L-aspartate-4-semialdehyde", "x") is None


@pytest.mark.parametrize(
    "quote,source,continuation",
    [
        # cut inside a word, source all on one line
        (
            "formation of L-aspartate-",
            "Catalyzes the formation of L-aspartate-4-semialdehyde from L-aspartyl.",
            "4-semialdehyde",
        ),
        # cut inside a word at a line wrap
        (
            "formation of L-aspartate-",
            "Catalyzes the formation of L-aspartate-\n4-semialdehyde from L-aspartyl.",
            "4-semialdehyde",
        ),
        # the quote itself spans a wrap in the source
        (
            "gamma-elimination of phosphate from L-",
            "Catalyzes the gamma-elimination of\nphosphate from L-phosphohomoserine.",
            "phosphohomoserine",
        ),
    ],
)
def test_mid_word_cut_reports_the_completing_token(
    quote: str, source: str, continuation: str
) -> None:
    """The completion is the rest of the cut word, not the rest of the sentence."""
    cut = find_truncation(quote, source)
    assert cut is not None
    assert cut.continuation == continuation
    assert cut.kind is CutKind.MID_WORD


def test_hyphen_followed_by_space_is_a_token_boundary_not_a_mid_word_cut() -> None:
    """``both (R)-`` ends on a real token, so it is reported as a weaker kind.

    The quote is still incomplete as an argument -- the claim is about the
    ``(R)``/``(S)`` pair -- but it is not a word broken in half, and the two
    must not be conflated: only the mid-word case is certainly defective.
    """
    cut = find_truncation(
        "remove glutathione from both (R)-",
        "the only enzyme needed to remove glutathione from both (R)- and (S)-isomers",
    )
    assert cut is not None
    assert cut.kind is CutKind.TOKEN_BOUNDARY
    assert cut.continuation == "and"


def test_quote_absent_from_source_is_not_reported() -> None:
    """No completion can be proposed for a quote this source does not contain.

    Such a quote is ``validate-quotes``' business, not this check's; reporting it
    here would claim a truncation on evidence that does not exist.
    """
    assert (
        find_truncation("not in the source-", "an unrelated sentence entirely") is None
    )


def test_quote_running_to_the_end_of_the_source_has_no_completion() -> None:
    """A hyphen with nothing after it in the source cannot be completed."""
    assert (
        find_truncation("ends on a hyphen-", "a sentence that ends on a hyphen-")
        is None
    )


def test_whitespace_collapse_matches_the_quote_checker() -> None:
    """Matching ignores how the source wraps, as ``supporting_text`` does.

    Otherwise this check would disagree with ``validate-quotes`` about whether a
    quote is in its source at all.
    """
    cut = find_truncation(
        "responsible for mono-",
        "G9a and GLP are   responsible\n\tfor mono-methylation of H3K9.",
    )
    assert cut is not None
    assert cut.continuation == "methylation"


def test_trailing_whitespace_and_quotes_do_not_hide_a_cut() -> None:
    """A quote stored with trailing space still ends on its hyphen."""
    cut = find_truncation(
        "both the light-  ", "responsible for both the light-induced step"
    )
    assert cut is not None
    assert cut.kind is CutKind.MID_WORD
    assert cut.continuation == "induced"


def test_scan_document_finds_a_cut_against_a_cached_publication(tmp_path) -> None:
    """End-to-end on real files: a YAML quote checked against a cached abstract.

    No mocks -- the scanner resolves the source the same way ``validate-quotes``
    does, so a test that stubbed resolution would not tell us it works.
    """
    (tmp_path / "publications").mkdir()
    (tmp_path / "publications" / "PMID_1825082.md").write_text(
        "# A paper\n\nStressed cells accumulate trehalose by a futile cycle involving\n"
        "overproduction, excretion, and degradation to glucose, which is re-\n"
        "utilized by the cell.\n"
    )
    doc = tmp_path / "x-ai-review.yaml"
    doc.write_text(
        "id: P0A000\n"
        "existing_annotations:\n"
        "  - term: {id: 'GO:0071474', label: cellular hyperosmotic response}\n"
        "    review:\n"
        "      supported_by:\n"
        "        - reference_id: PMID:1825082\n"
        "          supporting_text: 'degradation to glucose, which is re-'\n"
    )
    findings = scan_document(doc, project_root=tmp_path)
    assert len(findings) == 1
    assert findings[0].reference_id == "PMID:1825082"
    assert findings[0].truncation.continuation == "utilized"
    assert findings[0].truncation.kind is CutKind.MID_WORD


def test_scan_document_ignores_an_unresolvable_source(tmp_path) -> None:
    """A quote whose source is not cached is reported by neither check.

    Claiming a truncation here would assert something about text we never read.
    """
    (tmp_path / "publications").mkdir()
    doc = tmp_path / "y-ai-review.yaml"
    doc.write_text(
        "id: P0A000\n"
        "references:\n"
        "  - id: PMID:9999999\n"
        "    supporting_text: 'a quote ending in a hyphen-'\n"
    )
    assert scan_document(doc, project_root=tmp_path) == []


def test_uniprot_line_code_is_not_offered_as_the_completion(tmp_path) -> None:
    """A quote wrapped inside a ``CC`` block is completed by the record, not the margin.

    Regression: the first corpus run proposed ``formation of L-aspartate-CC``,
    because the continuation line of a UniProt flat file begins with the file's
    two-letter line code. The real product is L-aspartate-semialdehyde.
    """
    genes = tmp_path / "genes" / "ECOLI" / "asd"
    genes.mkdir(parents=True)
    (genes / "asd-uniprot.txt").write_text(
        "ID   ASD_ECOLI               Reviewed;         367 AA.\n"
        "CC   -!- FUNCTION: Catalyzes the NADPH-dependent formation of L-aspartate-\n"
        "CC       semialdehyde (L-ASA) by the reductive dephosphorylation.\n"
    )
    doc = tmp_path / "asd-ai-review.yaml"
    doc.write_text(
        "id: P0A9Q9\n"
        "references:\n"
        "  - id: file:ECOLI/asd/asd-uniprot.txt\n"
        "    supporting_text: 'NADPH-dependent formation of L-aspartate-'\n"
    )
    findings = scan_document(doc, project_root=tmp_path)
    assert len(findings) == 1
    assert findings[0].truncation.continuation == "semialdehyde"
    assert findings[0].truncation.completed.endswith("L-aspartate-semialdehyde")


def test_line_code_margin_is_stripped_when_the_quote_carries_its_own(tmp_path) -> None:
    """A quote that copied the ``CC`` margin into itself is still completed by the record.

    Regression: such a quote matches *only* the raw rendering -- the de-prefixed one
    no longer contains the ``CC   `` it opens with -- so ``scan_document``'s
    most-processed-first loop cannot reach a rendering whose next token is the
    record's own text, and the continuation taken was the left margin of the
    wrapped line. Reported on PR #7130 against three corpus rows.
    """
    genes = tmp_path / "genes" / "ECOLI" / "fruK"
    genes.mkdir(parents=True)
    (genes / "fruK-uniprot.txt").write_text(
        "ID   FRUK_ECOLI              Reviewed;         312 AA.\n"
        "CC   -!- FUNCTION: Catalyzes the ATP-dependent phosphorylation of fructose-l-\n"
        "CC       phosphate to fructose 1,6-bisphosphate.\n"
    )
    doc = tmp_path / "fruK-ai-review.yaml"
    doc.write_text(
        "id: P0AEW9\n"
        "references:\n"
        "  - id: file:ECOLI/fruK/fruK-uniprot.txt\n"
        "    supporting_text: 'CC   -!- FUNCTION: Catalyzes the ATP-dependent"
        " phosphorylation of fructose-l-'\n"
    )
    findings = scan_document(doc, project_root=tmp_path)
    assert len(findings) == 1
    assert findings[0].truncation.continuation == "phosphate"
    assert findings[0].truncation.kind is CutKind.MID_WORD


def test_folding_matches_a_quote_written_with_an_en_dash(tmp_path) -> None:
    """A quote re-typed with a unicode dash still finds its source."""
    (tmp_path / "publications").mkdir()
    (tmp_path / "publications" / "PMID_1.md").write_text(
        "the light-induced step was measured"
    )
    doc = tmp_path / "z-ai-review.yaml"
    doc.write_text(
        "id: P0\nreferences:\n  - id: PMID:1\n    supporting_text: 'the light‐'\n"
    )
    findings = scan_document(doc, project_root=tmp_path)
    assert len(findings) == 1
    assert findings[0].truncation.continuation == "induced"


@pytest.mark.parametrize("conjunction", ["and", "or", "nor"])
def test_suspended_hyphen_is_a_token_boundary_however_the_source_wraps(
    conjunction: str,
) -> None:
    """``in a CTP- and Mg2+-dependent manner`` holds a real hyphen, not a broken word.

    A suspended hyphen is correct English, so the quote ends on a whole token
    whatever the source does at that point. Without this, the class depended on
    where the source file happened to wrap: the TAM41 and ALG11 quotes are the
    same construction and were classified differently for that reason alone.
    """
    wrapped = (
        f"converted NBD-PA to CDP-DAG in a CTP-\n  {conjunction} Mg2+-dependent manner"
    )
    cut = find_truncation("to CDP-DAG in a CTP-", wrapped)
    assert cut is not None
    assert cut.kind is CutKind.TOKEN_BOUNDARY
    assert cut.continuation == conjunction


def test_a_wrapped_word_beginning_with_an_is_still_mid_word() -> None:
    """The conjunction rule keys on the whole token, not a prefix of it.

    ``andro-`` must not read as ``and``.
    """
    cut = find_truncation(
        "levels of andro-", "levels of andro-\nstenedione were measured"
    )
    assert cut is not None
    assert cut.kind is CutKind.MID_WORD
    assert cut.continuation == "stenedione"


def test_a_wrapped_word_completed_by_and_is_not_a_suspended_hyphen() -> None:
    """``comm-`` + ``and`` is the word "command", not a suspended hyphen.

    The conjunction alone is not evidence of suspension. A real suspended hyphen
    coordinates two hyphen-attributive terms -- ``CTP- and Mg2+-dependent`` -- so the
    token after the conjunction carries a hyphen of its own. Without that, a line wrap
    that happens to split before "and" was being read as correct punctuation.
    """
    cut = find_truncation("issued the comm-", "issued the comm-\nand to the server")
    assert cut is not None
    assert cut.kind is CutKind.MID_WORD
    assert cut.continuation == "and"


def test_suspended_hyphen_still_recognised_when_the_coordinate_is_hyphenated() -> None:
    """The real construction keeps its classification."""
    for source, follower in [
        ("in a CTP-\n  and Mg2+-dependent manner", "and"),
        ("to Man3-\n  and Man4GlcNAc2-PP-Dol", "and"),
    ]:
        quote = source.split("\n")[0].strip()
        cut = find_truncation(quote, source)
        assert cut is not None, quote
        assert cut.kind is CutKind.TOKEN_BOUNDARY, quote
        assert cut.continuation == follower


def test_a_trailing_minus_sign_is_a_charge_not_a_cut() -> None:
    """A quote ending in U+2212 is complete: the sign is chemistry, not a wrap.

    ``_fold`` normalises dashes so a quote re-typed with one still matches its source,
    which also makes a trailing charge sign look like a line-wrap hyphen. A wrap
    hyphen in a flat file or a cached paper is always ASCII; U+2212 MINUS SIGN and
    U+207B SUPERSCRIPT MINUS are math symbols (category ``Sm``) carrying a charge or a
    genotype, where the dash punctuation U+2010 and friends are category ``Pd``.

    These are the real corpus cases, and in each the text that follows is apparatus
    rather than the rest of a name: a citation, a measurement, a reference marker.
    """
    for quote, source in [
        (
            "permeable to HCO3\u2212",
            "shown to be permeable to HCO3\u2212 (Qu and Hartzell, 2008)",
        ),
        (
            "higher level of O 2 \u2212",
            "generated a slightly higher level of O 2 \u2212 (0.50 nmol/min)",
        ),
        (
            "Psen1\u2212/\u2212;Psen2\u2212/\u2212",
            "activity, Rbpj\u2212/\u2212 and Psen1\u2212/\u2212;Psen2\u2212/\u2212 [39]",
        ),
    ]:
        assert find_truncation(quote, source) is None, quote


def test_a_pdf_extracted_minus_over_an_ascii_source_is_still_a_cut() -> None:
    """The charge rule must key on the source, not on the quote.

    The justification for the rule is that a wrap hyphen in a flat file or a cached
    paper is always ASCII -- a claim about the *source*. The quote is the one string
    in play that an agent typed or copied, and PDF text extraction is a known producer
    of U+2212 where the page has a hyphen. Such a quote matches its ASCII source
    fine, because ``_fold`` maps both to ``-``, so it is a real mid-word cut; keying
    the rule on the quote would drop it silently, which is the failure class this
    module exists to find.
    """
    cut = find_truncation(
        "the ATP-dependent trans\u2212", "the ATP-dependent trans-membrane step"
    )
    assert cut is not None
    assert cut.continuation == "membrane"
    assert cut.kind is CutKind.MID_WORD


def test_a_retyped_unicode_hyphen_is_still_a_cut() -> None:
    """The charge rule must not swallow the dash-punctuation case.

    U+2010 HYPHEN is what a re-typed wrap hyphen looks like, and that quote is
    genuinely truncated -- so only the math minuses are excluded.
    """
    cut = find_truncation("the light\u2010", "the light-induced step was measured")
    assert cut is not None
    assert cut.continuation == "induced"


def test_a_continuation_opening_with_a_paren_is_reported() -> None:
    """A cut whose remainder starts with punctuation is still a cut.

    ``_TOKEN`` requires a word character first, so ``N(1)-`` followed by
    ``(5-phospho-D-ribosyl)glycinamide`` used to return ``None`` and the finding was
    dropped entirely -- silently, and for the cases that matter most: the lost text is
    the sugar moiety that gives the metabolite its identity. This is the real ADE57
    PATHWAY line.
    """
    source = (
        "CC   -!- PATHWAY: Purine metabolism; IMP biosynthesis via de novo pathway; N(1)-\n"
        "CC       (5-phospho-D-ribosyl)glycinamide from 5-phospho-alpha-D-ribose 1-"
    )
    cut = find_truncation("de novo pathway; N(1)-", source)
    assert cut is not None
    assert cut.continuation == "(5-phospho-D-ribosyl)glycinamide"
    assert cut.kind is CutKind.MID_WORD


def test_a_bracketed_continuation_containing_a_space_is_reported_whole() -> None:
    """The completion runs to the closing bracket, not to the next space.

    ``Fe(III)-`` completes to ``[cytochrome c]``, a protein-bound cofactor whose
    brackets enclose a space. Stopping at whitespace would offer ``[cytochrome`` and
    read as free ferric iron, which is the error the cut makes in the first place.
    """
    source = (
        "CC       Reaction=2 Fe(II)-[cytochrome c] + H2O2 + 2 H(+) = 2 Fe(III)-\n"
        "CC         [cytochrome c] + 2 H2O; Xref=Rhea:RHEA:16653"
    )
    cut = find_truncation("= 2 Fe(III)-", source)
    assert cut is not None
    assert cut.continuation == "[cytochrome c]"
    assert cut.kind is CutKind.MID_WORD


def test_a_space_before_a_punctuation_continuation_is_still_a_token_boundary() -> None:
    """The gap decides the kind; punctuation handling must not change that."""
    cut = find_truncation("both (R)-", "from both (R)- (S)-isomers of the substrate")
    assert cut is not None
    assert cut.kind is CutKind.TOKEN_BOUNDARY
    assert cut.continuation == "(S)-isomers"


def test_a_delimited_token_never_crosses_a_line() -> None:
    """A locally-unmatched opener must not balance against a closer further down.

    Scanning the whole remainder for the matching closer makes the unbalanced-opener
    fallback almost unreachable: in a flat file or a paper there is nearly always a
    closer somewhere below, so the completion became that entire span -- newlines and
    the ``CC`` margin included, which is the very defect the margin fix closed, by
    another route. ``rest.lstrip()`` has already consumed the wrap and the margin was
    stripped only at position 0, so a span that crosses a line embeds a margin.
    """
    swallowed = "(unclosed and then more text\nCC   later there is a closer) and more"
    token = _delimited_token(swallowed)
    assert token == "(unclosed"
    assert "\n" not in token
    assert "CC" not in token


def test_a_completion_never_ends_on_a_hyphen() -> None:
    """The fallback must not hand back another hyphen-terminal string.

    ``_TOKEN`` is built so a completion never ends on a hyphen (that is what makes a
    completed quote complete), but the unbalanced-opener fallback took a whitespace
    token verbatim -- so a bracketed name whose first token is itself wrap-cut gave
    back ``(5-phospho-`` and the completed quote was still hyphen-terminal: a repair
    that repairs nothing.
    """
    assert _delimited_token("(5-phospho- and more text") is None
    cut = find_truncation(
        "the product L-aspartate-", "the product L-aspartate-\n  (5-phospho- and more"
    )
    assert cut is None


def test_every_fold_entry_maps_one_character_to_one() -> None:
    """The table's 1-to-1 convention is what makes ``translate`` length-preserving.

    This is the likelier of the two ways the offsets can break: ``_FOLD`` is edited in
    this repository, where CPython's lowercase data is not, so an entry such as
    ``"Ĳ": "IJ"`` is a more plausible regression than a Unicode change. The convention
    was asserted in a comment and enforced by nothing.
    """
    assert all(len(value) == 1 for value in _FOLD.values()), {
        key: value for key, value in _FOLD.items() if len(value) != 1
    }


def test_a_source_mentioning_istanbul_still_reports_its_cuts() -> None:
    """The fold handles the one expanding character rather than abstaining on the file.

    ``str.lower()`` expands U+0130 LATIN CAPITAL LETTER I WITH DOT ABOVE to two code
    points, which would shift every offset after it and leave the charge rule deciding
    on a neighbouring character. The first fix abstained for the whole document, so one
    Turkish surname in a reference list silently cost every finding in that file.
    ``_FOLD`` now maps the character instead -- before ``.lower()`` runs -- so the cut
    is reported, which is the behaviour worth having.
    """
    source = "\u0130stanbul measured the light-induced step"
    cut = find_truncation("measured the light-", source)
    assert cut is not None
    assert cut.continuation == "induced"
    # The length-guard backstop is not what carries this: the fold really is equal.
    assert len(_fold(source)) == len(source)


def test_the_fallback_guard_tells_a_charge_sign_from_a_wrap_hyphen() -> None:
    """The guard must not repeat the conflation this module exists to separate.

    Refusing a hyphen-terminal fallback is right, but the test was written against
    ``_fold``, which maps U+2212 to a hyphen -- so a fallback ending in a *charge*
    sign was refused as though a wrap had cut it. A charge sign is not a wrap hyphen;
    that is the distinction the charge rule itself turns on, and it was lost one level
    down.
    """
    assert _delimited_token("(HCO3\u2212 and more text") == "(HCO3\u2212"
    # A real wrap hyphen is still refused.
    assert _delimited_token("(5-phospho- and more text") is None


def test_a_bare_opener_is_not_a_completion() -> None:
    """``(`` on its own names nothing, so it is not worth offering."""
    assert _delimited_token("( and more text") is None
    assert _delimited_token("[ cytochrome") is None


def test_an_evidence_tag_is_not_a_chemical_name() -> None:
    """``{`` opens a UniProt evidence tag, never a metabolite.

    Offering ``{ECO:0000255|HAMAP-Rule:MF_00001}`` as a completion would dress an
    annotation artefact as the chemistry the cut removed.
    """
    assert _delimited_token("{ECO:0000255|HAMAP-Rule:MF_00001} rest") is None


def test_an_unclosed_delimiter_does_not_swallow_the_rest_of_the_record() -> None:
    """An unbalanced bracket falls back to the whitespace-delimited token.

    Flat files are not guaranteed well-formed, and a completion that ran to the end of
    the file would be worse than none.
    """
    cut = find_truncation(
        "the labelled compound-",
        "the labelled compound-\n  (unclosed and then more text",
    )
    assert cut is not None
    assert cut.continuation == "(unclosed"


def test_audit_scope_includes_gene_reviews(tmp_path) -> None:
    """Gene reviews are in this audit's scope even though they are not in quote_check's.

    ``quote_check`` leaves ``*-ai-review.yaml`` out because ``validator.py`` already
    checks that their quotes *match* their sources. Nothing checks whether one was
    *cut*, so that rationale does not transfer and inheriting the narrower scope hid
    the largest slice of ``supporting_text`` in the repository.
    """
    gene = tmp_path / "genes" / "yeast" / "ACO1"
    gene.mkdir(parents=True)
    (gene / "ACO1-ai-review.yaml").write_text("id: P19414\n")
    (tmp_path / "modules").mkdir()
    (tmp_path / "modules" / "m.yaml").write_text("id: m\n")
    found = audit_files(tmp_path)
    assert gene / "ACO1-ai-review.yaml" in found
    assert tmp_path / "modules" / "m.yaml" in found


def test_scan_document_reports_nothing_for_unparseable_yaml(tmp_path) -> None:
    """A malformed file is skipped, not allowed to abort a corpus run.

    ``quote_check`` counts unparseable files and carries on; an audit that dies on the
    first one would report a partial count as if it were complete.
    """
    doc = tmp_path / "broken-ai-review.yaml"
    doc.write_text("id: x\n  bad: [unclosed\n")
    assert scan_document(doc, project_root=tmp_path) == []
