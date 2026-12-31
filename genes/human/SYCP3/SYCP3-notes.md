# SYCP3 (human, UniProtKB:Q8IZU3) review notes

Journal for the de novo review of human SYCP3. Every statement carries its source;
quoted text is verbatim from the cached publication or from `SYCP3-uniprot.txt`.

## 2026-12-05 Sources read

- UniProt record `SYCP3-uniprot.txt` (236 aa; XLR/SYCP3 family; Pfam PF04803 Cor1;
  PANTHER PTHR19368:SF12).
- All eight publications cited by GOA (all abstract-only in the cache):
  PMID:14643120, PMID:15218256, PMID:22899867, PMID:27142324, PMID:28514442,
  PMID:32296183, PMID:33961781, PMID:9774970.
- Additional primary literature fetched for this review: PMID:24950965 (full text),
  PMID:28287952 (full text), PMID:9679134 (full text), PMID:22761579 (full text),
  PMID:16717126 (full text), PMID:30657449 (full text), PMID:22164254 (full text),
  PMID:10678170, PMID:12004129, PMID:15870106, PMID:31444302, PMID:19110213,
  PMID:21357605, PMID:22197129, PMID:16213863, PMID:22670862, PMID:21126912,
  PMID:23677416, PMID:25059562, PMID:27997882 (abstracts only).
- `SYCP3-phylo.yaml` (generated with `just phylo human SYCP3`); `just paint-losses`
  reports no IRD or IKR loss on the SYCP3 lineage.

## What the protein is

SYCP3 is the small coiled-coil building block of the axial/lateral element of the
synaptonemal complex (SC).

- Structure (human protein, crystal structure plus biophysics): [source: PMID:24950965 "Here we show that human SYCP3 forms a highly-elongated helical tetramer of 20 nm length. N-terminal sequences extending from each end of the rod-like structure bind double-stranded DNA, enabling SYCP3 to link distant sites along the sister chromatid."]
- Self-assembly: [source: PMID:24950965 "We further find that SYCP3 self-assembles into regular filamentous structures that resemble the known morphology of the SC lateral element."]
- The same property was first seen in cells for the rat protein: [source: PMID:9679134 "By synthesis of SCP3 in cultured somatic cells, it has been shown that SCP3 can self-assemble into thick fibers and that this process requires the COOH-terminal coiled coil domain of SCP3, as well as the NH2-terminal nonhelical domain."] and
  [source: PMID:9679134 "We propose that SCP3 fibers constitute the core of the lateral elements of the synaptonemal complex and function as a molecular framework to which other proteins attach"].
- DNA bridging was shown directly at the single-molecule level: [source: PMID:28287952 "In the model, the reported compaction of chromosomal DNA caused by SYCP3 would result from its ability to bridge distant sites on a DNA molecule with the DNA-binding domains located at each end of its strut-like structure."] and [source: PMID:28287952 "provides direct visual evidence for our proposed mechanism of SYCP3-mediated chromosome organisation."]
- UniProt records the mutagenesis behind these claims (FT MUTAGEN 52..57 "KRRKKR->AAAAAA:
  Impairs DNA binding"; 69..74 "EVQNML->AAAAAA: Abolishes fiber formation"; 231..236
  "Missing: Abolishes fiber formation"), all with evidence ECO:0000269|PubMed:24950965.

So two separable molecular activities are experimentally supported for the human
protein: (1) homotypic self-assembly into the lateral-element fibre (a structural role)
and (2) bridging of two DNA segments by the DNA-binding regions at the two ends of the
tetramer (GO:0106260 DNA-DNA tethering activity, a child of double-stranded DNA binding).

## Partner: SYCP2

- [source: PMID:16717126 "We find that SYCP2 forms heterodimers with SYCP3 both in vitro and in vivo. An evolutionarily conserved coiled coil domain in SYCP2 is required for binding to SYCP3."]
- [source: PMID:16717126 "Strikingly, the mutant SYCP2 protein localizes to axial chromosomal cores in both spermatocytes and fetal oocytes, but SYCP3 does not, demonstrating that SYCP2 is a primary determinant of AEs/LEs and, thus, is required for the incorporation of SYCP3 into SCs."]
- [source: PMID:30657449 "We next find that axis core proteins form homotetrameric (Red1) or heterotetrameric (SYCP2:SYCP3 and ASY3:ASY4) coiled-coil assemblies that further oligomerize into micron-length filaments."]
- In situ: [source: PMID:31444302 "Our data show that SYCP3 and the SYCP2 C terminus, which are known to form filaments in vitro, form a compact core around which cohesin complexes, HORMADs, and the N terminus of SYCP2 are arrayed."]

## Loss of function in mouse

- Males: [source: PMID:10678170 "The SCP3-deficient male mice failed to form axial/lateral elements and SCs, and the chromosomes in the mutant spermatocytes did not synapse."]
  and [source: PMID:10678170 "homozygous mutant males were sterile due to massive apoptotic cell death during meiotic prophase."] The arrest is in meiotic prophase, before any
  spermatid is formed.
- Females are subfertile, not sterile: [source: PMID:12004129 "We found that SCP3 is required for chiasmata formation and for the structural integrity of meiotic chromosomes, suggesting that altered chromosomal structure triggers nondisjunction."]
- Cohesin cores: [source: PMID:15870106 "We conclude that SYCP3 has a temporally restricted role in maintaining, but not establishing, cohesin-core organization during prophase I."]
- Centromeres after SC disassembly: [source: PMID:22761579 "After removal of SYCP1 from centromeres, SYCP3 then accumulates at paired centromeres where it may promote bi-orientation of homologous centromeres."]
- Sycp1 Sycp3 double-null spermatocytes: [source: PMID:22164254 "Neither SCs nor its individual structural entities (LEs, TFs or CEs) were observed in the mutant cells"]. The same
  paper is the source of MGI's `sperm DNA condensation` IGI row on mouse Sycp3; what it
  describes is chromatin of meiotic prophase spermatocytes ("chromatin in the mutant
  cells appeared less condensed"), not the compaction of spermatid chromatin that
  GO:0035092 defines.

## Human disease link: contested

- Original report (spermatogenic failure 4, MIM 270960): [source: PMID:14643120 "We identified in two patients a 1 bp deletion (643delA) that results in a premature stop codon and truncation of the C-terminal, coiled-coil-forming region of the SYCP3 protein. The mutant protein showed greatly reduced interaction with the wild-type protein in vitro and interfered with SYCP3 fibre formation in cultured cells."] The authors propose a
  dominant-negative mechanism in heterozygotes. 19 patients were screened.
- Not replicated: [source: PMID:16213863 "In contrast to the previously reported high frequency of mutations, only polymorphisms were found in the present study."] (58 patients with
  maturation arrest); [source: PMID:22670862 "No mutations were detected in the 9 exons of SYCP3."] (75 Turkish men with non-obstructive azoospermia); and in 40 further patients
  with maturation arrest the coding changes found were as frequent in normozoospermic
  men [source: PMID:21126912 "it was assumed that these changes are single nucleotide polymorphisms"].
- Recurrent pregnancy loss (UniProt "Pregnancy loss, recurrent, 4"): reported in
  [source: PMID:19110213 "Two out of 26 women with recurrent pregnancy loss of unknown cause were found to carry independent heterozygous nucleotide alterations in this gene, neither of which was present among a group of 150 fertile women."], then challenged:
  [source: PMID:21357605 "The 657T>C mutation of SYCP3 may not be associated with recurrent miscarriage caused by aneuploidy."] (the variant was also found in a fertile control);
  [source: PMID:22197129 "suggesting that mutations in SYCP3 do not contribute significantly to risk for recurrent miscarriage through maternal meiotic nondisjunction."];
  [source: PMID:23677416 "No pathogenic mutations in the SYCP3 coding exons and the immediately flanking intronic sequences were found."]. One case-control study reports the opposite
  for the same 657T>C variant [source: PMID:25059562 "the T657C polymorphism of the SYCP3 gene is possibly associated with recurrent pregnancy loss of unknown cause in human."].
- Conclusion for this review: the mouse knockout and the structural work establish what
  the protein does; the human gene-disease link (heterozygous C-terminal truncations
  acting dominant-negatively) rests on two patients in one cohort plus two women in a
  second, with several negative replication cohorts. It is recorded here and as a
  `suggested_questions` entry, not as an annotation. A dominant effect in humans requires
  the truncated protein to poison the fibre; the in-cell fibre assay supports that, but
  none of the abstracts read reports patient spermatocyte cytology or a model of the
  human allele.

## Annotation decisions (rows that needed thought)

- **GO:0035092 sperm DNA condensation, IMP, PMID:14643120.** The cached record is
  abstract-only. The abstract describes azoospermia with maturation arrest and a fibre
  formation assay; nothing in it concerns chromatin compaction in spermatids, and the
  patients make no sperm. The mouse row to the same term (IGI, PMID:22164254) describes
  spermatocyte chromatin, so the term looks misapplied on both. But the Lancet full text
  was not read, so the row is `UNDECIDED`, not removed, and the concern is recorded as a
  `source_defects` query (`requested_change: CHECK`, confidence SUSPECTED).
- **GO:0007286 spermatid development, IBA.** PAINT node PTN001064565 is the family root
  (Eumetazoa) of PTHR19368 XLR/SCP3/FAM9. The three seeds are mouse Sycp3, mouse Slxl1
  (Q9D515, a multicopy spermatid-expressed XLR-family gene; 35% identity over 37 aligned
  columns with SYCP3) and human SYCP3 itself. The two SYCP3-lineage seeds are the
  `sperm DNA condensation` rows discussed above. Sycp3-null spermatocytes die in meiotic
  prophase, so SYCP3 never acts in a spermatid. `MARK_AS_OVER_ANNOTATED`, quoting the
  phylo summary including the sentences that stand against the verdict (SYCP3 is itself a
  seed and sits inside the seed clade).
- **GO:0005515 protein binding (5 IPI rows).** High-throughput interactome rows (BLK,
  CDC37, C14orf119, NXF1). `REMOVE` under the protein-binding policy: uninformative, and
  the cited screens give no function. The informative binding activities of SYCP3
  (self-assembly, SYCP2 binding, DNA bridging) are captured in `core_functions`.
- **GO:0007129 homologous chromosome pairing at meiosis (NAS, review).** GO places
  synaptonemal complex assembly (GO:0007130) and lateral element assembly (GO:0051878)
  under this term. `MODIFY` to GO:0051878, the step SYCP3 itself performs.
- **Recombination rows (GO:0007131, GO:0035825; NAS, review).** SYCP3 is an axis
  scaffold, not part of the recombination machinery; chiasmata are reduced, not absent,
  in Sycp3-null oocytes. GO:0007131 `KEEP_AS_NON_CORE`; GO:0035825 `MODIFY` to
  GO:0007131.
- **New molecular function rows.** GO has no "structural constituent of synaptonemal
  complex" term (children of GO:0005198 checked in QuickGO on 2026-12-05: cytoskeleton,
  chromatin, nuclear pore, nuclear lamina, ribosome, synapse and others, none for the
  SC). The structural role is therefore recorded as `proposed_molecular_function` with a
  `proposed_new_terms` entry. The DNA-bridging activity does have a term, GO:0106260
  DNA-DNA tethering activity, proposed as a `NEW` row from the human single-molecule
  data (PMID:28287952) and DNA-binding mutagenesis (PMID:24950965).

## Deep research

Provider deep research (`just deep-research-openscientist human SYCP3`) was started by
the coordinator at 04:09 UTC on 2026-12-05. At 05:07 UTC, 58 minutes later and about
15 minutes after everything else for this gene was finished, the run was still in
progress and no `SYCP3-deep-research-openscientist.md` had been written (its log had not
advanced past start-up). **This review was therefore made without provider deep
research.** It rests on the UniProt record, the GOA-cited publications, the additional
publications listed under "Sources read", the PANTHER tree extract and ontology and
annotation look-ups. If the report arrives later it should be read against this review
and any disagreement recorded here and in the reference's `reference_review`; the
report itself must not be edited.
