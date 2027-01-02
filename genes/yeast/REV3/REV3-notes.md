# REV3 (YPL167C, P14284) — curation notes

Budding yeast *REV3*, the catalytic subunit of DNA polymerase zeta (Pol ζ).
Reviewed for issue 3963 (yeast DNA repair / chromatin project), translesion-synthesis arm.

## Provenance of the material used

- `REV3-uniprot.txt`, `REV3-goa.tsv` — machine-fetched by `just fetch-gene yeast REV3` (2026-12-25).
- `REV3-deep-research-sgd.md` — SGD's hand-written gene description, fetched verbatim by
  `just mod-description-deep-research yeast REV3`. Uncited, no authoring date; assessed in
  `references[].reference_review` in the review file.
- `REV3-phylo.yaml` — `just phylo yeast REV3` against the pinned PANTHER 19.0 release.
- **No provider deep research is available.** `just deep-research yeast REV3 --provider perplexity`
  failed in this environment (`Provider 'perplexity' not available. Available: claude_code`), so the
  only external research file is the SGD description. These notes are my own reading of the cached
  publications and are deliberately *not* named as a deep-research file.
- Three publications were added to the cache for this review with `just fetch-pmid`:
  PMID:9383049, PMID:22119860, PMID:22532806. None of the pre-existing cached papers were edited.

## What the protein is

1504 residues, B-family (type-B) DNA polymerase, EC 2.7.7.7
[source: file:yeast/REV3/REV3-uniprot.txt "RecName: Full=DNA polymerase zeta catalytic subunit"]. The
C-terminal domain carries the two conserved cysteine-rich metal modules of the B-family catalytic
subunits: a CysA-type zinc finger at 1398–1417 and a CysB motif at 1446–1473
[source: file:yeast/REV3/REV3-uniprot.txt "The CysB motif binds 1 4Fe-4S cluster and is required for the formation of polymerase complexes."]. Named for the *reversionless* phenotype: *rev* mutants were
isolated as strains that fail to mutate after UV
"Mutants of yeast defective in mutation induced by ultraviolet light." (PMID:17248528) (title).

## Core activity: an extender polymerase, not an inserter

Pol ζ was defined as the Rev3–Rev7 complex with DNA polymerase activity that replicates past a
cis-syn TT cyclobutane dimer at ~10% efficiency, ~10-fold better than Pol α
[source: PMID:8658138 "The Rev3 and Rev7 proteins were shown to form a complex with DNA polymerase activity."].

Its mechanistic niche is **extension from a nucleotide another polymerase inserted opposite the
lesion**, not the insertion step
[source: file:yeast/REV3/REV3-uniprot.txt "Highly inefficient in incorporating nucleotides opposite the AP site, but efficiently extends from nucleotides, particularly an A, inserted opposite the lesion"].
The cleanest demonstration is the (6-4) TT photoproduct, where Pol η inserts G opposite the 3′ T but
cannot extend, and Pol ζ both extends from that G and inserts the correct A opposite the 5′ T
[source: PMID:11313481 "DNA Polzeta, essential for UV induced mutagenesis, efficiently extends from the G residue inserted opposite the 3' T of the (6-4) TT lesion by Poleta, and Polzeta inserts the correct nucleotide A opposite the 5' T of the lesion."]. Conversely Pol ζ is *not* required for cis-syn TT
dimer bypass in vivo [source: file:yeast/REV3/REV3-uniprot.txt "Not required for the bypass of T-T cyclobutane dimers (PubMed:10931348)."] — the in vitro bypass of PMID:8658138 is not the in vivo route for that
lesion.

Both the error-prone and the error-free faces of this are experimentally grounded in yeast, which is
why GOA carries both children of translesion synthesis and why both are accepted here:

- **Error-prone**: abasic-site bypass depends on *REV3/REV7/REV1*
  [source: PMID:9765213 "The apn1Delta apn2Delta strain displays a highly elevated level of MMS-induced mutagenesis, which is dependent on the REV3, REV7, and REV1 genes."]; 1,N6-ethenoadenine TLS drops
  to 15% of wild type in *rev3Δ*
  [source: PMID:20388628 "translesion synthesis was reduced to 14 and 15% of the wild-type level in rev1 and rev3 mutant cells, respectively"].
- **Error-free**: thymine glycol, a frequent oxidative lesion, is bypassed predominantly accurately
  and Pol ζ is required for it
  [source: PMID:12514101 "we present genetic and biochemical evidence for the requirement of yeast Polzeta for predominantly error-free replication past thymine glycol (Tg), a DNA lesion formed frequently by free radical attack."].

## The complex is four subunits, and GO's definition is two

GOA's `GO:0016035` zeta DNA polymerase complex rows include IDAs from PMID:22711820 and PMID:23066099,
both of which show the complex is **Rev3–Rev7–Pol31–Pol32**
[source: PMID:22711820 "Here we show that yeast Polζ is a four-subunit enzyme containing Rev3, Rev7, Pol31, and Pol32; in this complex, association with Pol31/Pol32 is mediated via binding of the Rev3 C terminus to Pol31."], [source: PMID:23066099 "Herein, we show that Saccharomyces cerevisiae Pol ζ binds to the Pol31 and Pol32 subunits of Pol δ, forming a four-subunit Pol ζ(4) complex (Rev3-Rev7-Pol31-Pol32)."].

GO's text definition still reads "A heterodimeric DNA polymerase complex ... in which the subunits are
Rev3p and Rev7p" (QuickGO/OLS, checked 2026-12-25). That is the pre-2012 view, and it is contradicted
by the two papers GOA itself cites for the term on this gene. Recorded as a
`NODE_TEXT_DEFINITION_CHANGE` in `proposed_ontology_changes` rather than as a new term request: the
two-subunit Pol ζ(2) is a real in vitro assembly, so the fix is to describe the in vivo complex and
mention Pol ζ(2) as the minimal catalytic core, not to split the class.

## Metal centres

The CysB [4Fe-4S] cluster is the subunit-recruitment switch, and it is **not annotated in GOA at all**
— the only metal-binding row is a zinc one. Rev3 itself was assayed:
[source: PMID:22119860 "we examined 55Fe binding to HA-tagged Rev3-CTD (amino acids 1374-1504). In this case, a significant amount of 55Fe (0.9 ± 0.3 pmol/g) was detected, which dropped to background values upon Nfs1 and Nbp35 depletion"], and independently
[source: PMID:23066099 "A [4Fe-4S] cluster in Rev3 is essential for the formation of Pol ζ(4) and damage-induced mutagenesis."]. UniProt records the cofactor with experimental evidence
[source: file:yeast/REV3/REV3-uniprot.txt "Binds 1 [4Fe-4S] cluster. {ECO:0000269|PubMed:22119860}"].
Proposed as the review's one `NEW` row (`GO:0051539`).

The zinc row (`GO:0008270`) comes from a proteome-wide computational survey
[source: PMID:30358795 "The yeast zinc proteome of 582 known or potential zinc-binding proteins was identified using a bioinformatics analysis that combined global domain searches with local motif searches."], which is why it is RCA. The claim is nevertheless sound — UniProt places four Zn ligands
in the CysA finger by similarity to Pol3 — but it is a structural/assembly role, hence non-core.

## Double-strand break repair: the synthesis step, not the pathway

The IBA for `GO:0000724` is the one row this review re-points. Reading the tree first
(`REV3-phylo.yaml`): the IBD sits at `PTN000035411`, the family root at Eukaryota, and the single seed
is `FB:FBgn0002891` — verified as *Drosophila* PolZ1/mus205, `DPOZ_DROME` Q9GSR1, the fly Pol ζ
catalytic subunit, a one-to-one ortholog of REV3 by the tree. So the propagation itself is sound; the
question is only the granularity. The fly gene's own experimental annotation is the **child** term
`GO:0043150` "DNA synthesis involved in double-strand break repair via homologous recombination" (IMP,
PMID:22532806, checked in QuickGO 2026-12-25)
[source: PMID:22532806 "we found that homologous recombination is impaired in Drosophila lacking DNA polymerase zeta and, to a lesser extent, polymerase eta."].

Yeast's own evidence points the same way and is unusually explicit about the distinction CLAUDE.md's
participation test asks for: Rev3 does the error-prone *synthesis* during DSB repair but is
dispensable for the recombination itself
[source: PMID:9383049 "in strains deleted for rev3 this DSB-associated reversion of a nonsense mutation was greatly decreased"], [source: PMID:9383049 "However, rev3 strains showed no decrease in HO-stimulated recombination, implying that another DNA polymerase also functioned in recombinational repair of a DSB."]. Hence `MODIFY` → `GO:0043150`, with both the row's own (phylogenetic) evidence and
species-specific evidence supporting the deeper term, and the broader term over-stating the role.

## Localisation

Nuclear localisation of Rev3 is, oddly, **not** directly demonstrated in budding yeast: UniProt's
nucleus assertion is `ECO:0000250|UniProtKB:Q9P6L6`, i.e. by similarity to the *S. pombe* protein, and
the GOA nucleus rows are IBA/IEA/ISS/NAS with no IDA. The protein is extremely scarce — PMID:22119860
could not detect 55Fe on full-length Rev3 "apparently due to its low abundance" — which plausibly
explains the gap. The functional evidence (UV- and MMS-induced mutagenesis of nuclear reporter genes,
HO-break-associated reversion) leaves no real doubt that it acts on nuclear DNA, so the rows are
accepted; the missing direct localisation is noted rather than used against them.

Mitochondrial localisation rests on a single 2006 report
[source: PMID:16452144 "both polymerase zeta and Rev1p were found to be localized in the mitochondria"], which
also reports mtDNA point mutagenesis depending on Pol ζ. Rev3 has no annotated mitochondrial targeting
sequence in the UniProt record. Kept as non-core (per `projects/ORGANELLES.md`: direct evidence from an
assay that cannot resolve the sub-compartment, and a location peripheral to the core function), with
the single-report status and the import question recorded as a knowledge gap.

## Evidence-code observation

The `GO:0042276` row on PMID:17248528 (Lemontt 1971) is coded IDA. That paper is a UV-mutability
screen that isolated the *rev* mutants; the evidence it provides is mutant phenotype, and the paper
predates the cloning of *REV3* by eighteen years. Recorded as a `WRONG_EVIDENCE_CODE` source defect
with `PROBABLE` confidence and `requested_change: CHECK` — the claim is correct and the row is
accepted, only the code looks wrong. Reported as a query rather than asserted, since the full text is
not cached.

## Not proposed

- **`GO:0006261` DNA-templated DNA replication / replicative roles.** Pol ζ is not a replicative
  polymerase in yeast; *rev3Δ* is viable with no growth defect. Nothing proposed.
- **A process term for break-induced replication.** `GO:0000727` exists, and Pol ζ-dependent
  mutagenesis in BIR is reported in the literature, but no cached publication in this review's
  reference set assays BIR for *REV3* directly, so no `NEW` row is proposed on it. Left as a
  suggested question.
- **`GO:0003684` damaged DNA binding.** Pol ζ extends from primer termini opposite lesions, but the
  existing DNA-binding row rests on a generic B-family signature and no cached assay here shows
  preferential binding to a damaged template. Not proposed.
