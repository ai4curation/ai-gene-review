# HFM1 (human, UniProtKB:A2PYH4) review notes

## What the protein is

HFM1 is the human ortholog of budding-yeast Mer3, a superfamily 2 (Ski2-like, DExH-box) DNA
helicase and one of the ZMM proteins that channel meiotic recombination intermediates into
interference-sensitive (class I) crossovers.

- The gene was cloned as the human homologue of Mer3. The protein has the helicase motifs and a
  zinc finger, and the transcript is germline-enriched
  [source: PMID:17286053 "seven consecutive motifs conserved among the DEXH-box type of DNA/RNA helicases at the N-terminal and a single putative zinc finger motif at the C-terminal regions of the protein. Further, the HFM1 transcript is preferentially expressed in testis and ovary."].
  The authors called it a "putative" helicase; they did not assay it.
- UniProt gives the catalytic activity (EC 5.6.2.4, 3'-5' DNA helicase) by similarity to yeast
  Mer3 (P51979), not from an assay of the human protein.

## Enzymology is from yeast Mer3

No paper found (PubMed searches of 2026-12-05: "HFM1 helicase activity purified",
"(HFM1 OR Mer3) AND (unwinding OR purified) AND (human OR mouse)") measures ATPase or unwinding
activity of human or mouse HFM1. All direct enzymology is for S. cerevisiae Mer3:

- 3'-5' polarity and DNA-stimulated ATPase
  [source: PMID:11376001 "The MER3 helicase was found to unwind DNA in the 3' to 5' direction relative to single-stranded regions in the DNA substrates."]
  [source: PMID:11376001 "MER3 was found to have ATPase activity, which was stimulated either by single- or double-stranded DNA."].
- Helicase activity is needed in vivo
  [source: PMID:11971962 "These results demonstrate that Mer3 is a DNA helicase that functions in meiotic crossing over."].
- What the helicase does to recombination intermediates: it extends the heteroduplex of a nascent
  joint molecule, which stabilises it for second-end capture
  [source: PMID:15066281 "Mer3 helicase stabilizes nascent joint molecules via DNA heteroduplex extension to permit capture of the second processed end of a double-stranded DNA break, a step which is required for crossover recombinant product formation."].
- Mer3 also unwinds Holliday junctions in vitro
  [source: PMID:12039965 "Unwinding of the Holliday junction was more efficient than the unwinding of the blunt and 5'-overhang substrates"].
- A second, helicase-independent role: Mer3 protects Dmc1 D-loops from Sgs1
  [source: PMID:36942481 "Using in vitro reconstituted D-loop assays we show that Mer3 inhibits the anti-recombination activity of Sgs1 helicase, but only in the presence of Dmc1."],
  and with Mlh1-Mlh2 (MutLbeta) limits gene-conversion tract length (PMID:28051769).
- RPA binds Mer3 directly and raises its processivity; the same paper is the only direct
  biochemistry on the human protein: recombinant MBP-hHFM1 is pulled down with human RPA
  [source: PMID:41851108 "We demonstrate that this interaction is conserved between human HFM1 and RPA."].
  The authors state that RPA-dependent processivity of human HFM1 is untested
  [source: PMID:41851108 "testing whether human HFM1 requires RPA for enhanced processivity in vitro"].

## Mammalian in vivo function

- Mouse knockout: early recombination steps are normal, intermediate and late steps fail, most
  crossovers are lost, synapsis is incomplete
  [source: PMID:23555294 "Intermediate and late stages of recombination appear aberrant, as chromosomal localization of MSH4 is altered and formation of MLH1foci is drastically reduced."]
  [source: PMID:23555294 "Our results indicate that deletion of Hfm1 leads to the elimination of a major fraction but not all COs."]
  [source: PMID:23555294 "HFM1 is required to form normal numbers of COs and to complete synapsis."].
  Note the residual crossovers: HFM1 is not required for every crossover.
- The protein forms foci on meiotic chromosome axes in mouse spermatocytes, and patient-equivalent
  variants reduce them
  [source: PMID:35526155 "These Hfm1 variants led to various reductions of HFM1 foci on chromosome axes and resulted in varying degrees of synapsis and crossover formation defects in the mutant male mice."].

## Human disease

- Recessive primary ovarian insufficiency (POF9, MIM 615724): compound heterozygous variants in
  sisters and an unrelated sporadic case (PMID:24597873; a letter, no abstract cached, so only
  its title is used here); a further truncating variant (PMID:34707299
  "We also identified novel variants in MCM8, NUP107, STAG3 and HFM1").
- Non-obstructive azoospermia with metaphase I arrest
  [source: PMID:35526155 "Biallelic variants in HFM1 cause human male infertility owing to non-obstructive azoospermia (NOA) with impaired crossover formation and meiotic metaphase I (MMI) arrest."].
- Recurrent androgenetic hydatidiform moles in women with biallelic variants (PMID:39545410
  "We identified biallelic deleterious variants in 6 genes, FOXL2, MAJIN, KASH5, SYCP2, MEIOB, and HFM1").

All of this establishes that HFM1 is necessary for gametogenesis. The process it performs a step
of is crossover recombination; synapsis failure, oocyte loss and infertility are consequences.

## Claims of non-nuclear functions (one group, mouse oocytes)

- Oocyte-specific knockout from the primordial follicle stage (after the recombination stage)
  gives spindle and polar-body defects, and the protein is reported at spindle poles with the
  Golgi marker GM130
  [source: PMID:32606310 "in addition to its cytoplasmic distribution, Hfm1 accumulated at the spindle poles, colocalized with the Golgi marker protein, GM130."].
- The same group reports control of FUS ubiquitination (PMID:38822414) and of transport through
  germ-cell intercellular bridges (PMID:39725823).
- A 2026 case study proposes a role in zygotic genome activation (PMID:41423819).

None of these identifies a biochemical activity of HFM1 outside the nucleus. They are consistent
with the Human Protein Atlas immunofluorescence call behind the Golgi apparatus annotation
(HPA "Supported" reliability, main locations Golgi apparatus and vesicles, antibodies HPA035036
and HPA035557; looked up 2026-12-05). I keep the Golgi row as non-core and treat the rest as
open questions.

## PANTHER tree (HFM1-phylo.yaml)

- PANTHER 19.0 places HFM1 in PTHR47961:SF17. The mouse seed (MGI:3036246, Hfm1) for
  GO:0000712 is an ortholog joined at a Euarchontoglires speciation node. The yeast seed for
  DNA helicase activity (Mer3, SGD:S000003220) joins HFM1 at the Opisthokont speciation node.
- The GO:0000712 IBD sits at PTN002772343 (Eukaryota, 85 leaves, 7 subfamilies, including the
  ASCC3 and DExH RNA-helicase subfamilies). That is a wide node for a meiotic crossover term,
  but for HFM1 itself the function is not in doubt, so this review does not dispute the row;
  it only changes the term (see below).

## Term choice for the process

GO:0000712 "resolution of meiotic recombination intermediates" is defined as "The cleavage and
rejoining of intermediates, such as Holliday junctions, formed during meiotic recombination"
(QuickGO, 2026-12-05). Mer3/HFM1 does not cleave or rejoin; it acts earlier, on the D-loop.
The mouse experimental annotation that seeds the IBA is itself
`acts_upstream_of_or_within` GO:0000712 (MGI, IMP, PMID:23555294). The parent
GO:0007131 "reciprocal meiotic recombination" is what the evidence supports, and it is the term
the other ZMM proteins carry (MSH4 by IBA; SHOC1 by IEA; QuickGO query by term id, human,
2026-12-05, 190 hits, so the query returns positives).

## Ontology observation (not acted on)

QuickGO and OLS both give the definition of GO:0043138 "3'-5' DNA helicase activity" as
"Unwinding a DNA helix in the direction 5' to 3', driven by ATP hydrolysis." The label and the
definition disagree on polarity. Mer3 translocates 3'-5' on the strand it is loaded on, which is
what the label says.

## Provider deep research

This review was made without provider deep research. The coordinator started an OpenScientist run
for HFM1 at 04:09 UTC on 2026-12-05; it was still running, with no
`HFM1-deep-research-openscientist.md` in this folder, at 05:06 UTC, well after the review was
finished and the agreed wait had passed. The review rests on the cached publications, the UniProt
record, QuickGO and OLS lookups, the Human Protein Atlas entry and the PANTHER tree extract. If the
report arrives later it should be read against this review; nothing here was taken from it.
