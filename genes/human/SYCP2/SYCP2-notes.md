# SYCP2 (human, UniProtKB:Q9BX26) review notes

Journal for the de novo review of human SYCP2. Quoted text is verbatim from the cached
publication or from `SYCP2-uniprot.txt`.

## 2026-12-05 Sources read

- UniProt record `SYCP2-uniprot.txt` (1530 aa; SYCP2 family; Pfam PF18581 SYCP2_ARLD and
  PF18584 SYCP2_SLD; PANTHER PTHR15607:SF12). Every functional statement in the record is
  "By similarity" to mouse Q9CUU3 or rat O70608 except the disease note.
- The two publications cited by GOA: PMID:10341103 (the human SCP2 cDNA paper; PubMed has
  no abstract for it, so the cached file holds only the title) and PMID:27142324 (review,
  abstract-only).
- Additional literature fetched: PMID:16717126 (full text), PMID:30657449 (full text),
  PMID:28150150 (full text), PMID:32092049 (full text), PMID:22761579 (full text);
  PMID:31444302, PMID:19034475, PMID:9933407, PMID:15870106, PMID:31866047, PMID:37337432
  (abstracts only).
- `SYCP2-phylo.yaml` (`just phylo human SYCP2`); `just paint-losses` reports no loss on
  the SYCP2 lineage.

## What the protein is

SYCP2 is the large (about 170 kDa) component of the axial/lateral element of the
synaptonemal complex. It partners with SYCP3 through a short C-terminal coiled coil and
carries a long N-terminal region with an ordered domain followed by a HORMAD-binding
closure motif.

- Lateral element location (rat): [source: PMID:9933407 "SCP2 and SCP3 are major protein components of the lateral elements (LEs) of synaptonemal complexes (SCs) of the rat"].
- SYCP3 binding and axis assembly (mouse): [source: PMID:16717126 "We find that SYCP2 forms heterodimers with SYCP3 both in vitro and in vivo. An evolutionarily conserved coiled coil domain in SYCP2 is required for binding to SYCP3."]; [source: PMID:16717126 "Sycp2 mutant spermatocytes exhibit failure in the formation of AEs and chromosomal synapsis."];
  [source: PMID:16717126 "demonstrating that SYCP2 is a primary determinant of AEs/LEs and, thus, is required for the incorporation of SYCP3 into SCs."]
- Filament core (mouse proteins in vitro): [source: PMID:30657449 "We next find that axis core proteins form homotetrameric (Red1) or heterotetrameric (SYCP2:SYCP3 and ASY3:ASY4) coiled-coil assemblies that further oligomerize into micron-length filaments."]
- HORMAD recruitment: [source: PMID:30657449 "We identify HORMAD-binding closure motifs in both mammalian SYCP2 and plant ASY3, supporting these proteins’ identification as Red1 homologs and strongly suggesting a role in meiotic HORMAD recruitment to meiotic chromosomes."] The motif was mapped in the mouse protein (residues 395-414) and binds
  HORMAD2; binding to HORMAD1 was not demonstrated: [source: PMID:30657449 "Finally, despite the overall similarity between HORMAD1 and HORMAD2, we have so far been unable to demonstrate an interaction between SYCP2 and HORMAD1."]
- Architecture in situ: [source: PMID:31444302 "Our data show that SYCP3 and the SYCP2 C terminus, which are known to form filaments in vitro, form a compact core around which cohesin complexes, HORMADs, and the N terminus of SYCP2 are arrayed."]
- Link to the transverse filament: [source: PMID:19034475 "Using the yeast two-hybrid system, we were able to demonstrate that the C-terminus of SYCP1 directly interacts with SYCP2."]
  and [source: PMID:19034475 "We propose that SYCP2 acts as a linker between SYCP1 and SYCP3 and therefore would be the missing connecting link between LEs and TFs essential for proper chromosome synapsis."]
- Centromeres: [source: PMID:15870106 "it has been shown that SYCP3 and SYCP2 associate with the centromere regions of male, but not female, metaphase-I chromosomes"]; the N-terminal
  region of mouse SYCP2 binds centromere proteins CENP-J and CENP-F in yeast two-hybrid
  and co-immunoprecipitation from COS-7 cells [source: PMID:28150150 "Taken together, our data suggest that the mSYCP2 NTR interacts with the centromere during meiosis I."]
- Zebrafish: [source: PMID:32092049 "Sycp2 is required for assembly of the synaptonemal complex and early meiotic events in zebrafish spermatocytes."]

## Is SYCP2 a DNA-binding protein?

GOA carries DNA binding (NAS, PMID:10341103). That paper has no abstract and was not
read. What the accessible literature says is that DNA binding is predicted from sequence
motifs, not shown: [source: PMID:28150150 "SYCP2 has 1,500 amino acids and contains multiple potential DNA binding motifs."], and UniProt phrases it as "May be involved in the
organization of chromatin by temporarily binding to DNA scaffold attachment regions"
(by similarity). No direct DNA-binding assay of SYCP2 was found. Row left `UNDECIDED`;
recorded as a knowledge gap.

## Human disease: which inheritance?

- [source: PMID:31866047 "Exome sequencing of infertile males revealed three heterozygous SYCP2 frameshift variants in additional subjects with cryptozoospermia and azoospermia."]
  The index case had a balanced translocation with SYCP2 overexpression from the
  derivative chromosome, and the mechanism was modelled in budding yeast
  [source: PMID:31866047 "Modeling the dysregulation in budding yeast resulted in disrupted structural integrity of the synaptonemal complex"].
- A later homozygous case argues for recessive inheritance: [source: PMID:37337432 "this variant was inherited from heterozygous parental carriers by natural reproduction."] and
  [source: PMID:37337432 "Thus, this study revealed that SYCP2 associated with NOA segregates in an autosomal recessive inheritance pattern, rather than an autosomal dominant pattern."] with [source: PMID:37337432 "spermatogenesis was arrested at the zygotene stage in the proband with NOA."]
- Mouse: heterozygotes for the coiled-coil deletion allele are fertile
  [source: PMID:16717126 "both heterozygous (Sycp2 +/−) males and females are fertile, suggesting the absence of dominant-negative effects by SYCP2t."]; homozygous males are sterile and
  females subfertile [source: PMID:16717126 "males are sterile because of a block in meiosis, whereas females are subfertile with sharply reduced litter size."]
- For the dismech cross-check: the commonly stated "heterozygous loss of function causes
  male infertility" is the weaker reading. The mouse heterozygote and the fertile human
  carrier parents both point to a recessive loss-of-function mechanism; the heterozygous
  frameshift cases remain unexplained (dominant-negative truncated protein, a second
  undetected allele, or coincidence).

## Annotation decisions

- **GO:0000779 condensed chromosome, centromeric region (IBA).** The PAINT node
  PTN002496325 is the duplication that separates SYCP2 from SYCP2L, and both seeds are
  SYCP2L (human and mouse): the tree shows SYCP2 outside the seed clade. The claim is
  nevertheless independently true of SYCP2 (PMID:15870106, PMID:22761579,
  PMID:28150150), so the row is kept as a non-core location rather than challenged.
- **GO:0007129 (NAS)** -> `MODIFY` to GO:0051878 lateral element assembly, as for SYCP3.
- **Recombination rows** as for SYCP3: GO:0007131 non-core, GO:0035825 -> GO:0007131.
- **GO:0003677 DNA binding (NAS)**: `UNDECIDED` (see above).
- **Molecular function.** As for SYCP3, the structural role has no GO term, so it is
  given as `proposed_molecular_function: structural constituent of synaptonemal complex`.
  A second core function records the adaptor role (GO:0030674 protein-macromolecule
  adaptor activity): SYCP2 connects SYCP3, the HORMAD2 HORMA domain and the SYCP1
  C terminus. All direct evidence for it is from the mouse and rat proteins, so it is
  proposed as a `NEW` row with ISS evidence from the mouse ortholog (PMID:16717126), not
  as an experimental annotation of the human protein.

## Deep research

Provider deep research (`just deep-research-openscientist human SYCP2`) was started by
the coordinator at 04:09 UTC on 2026-12-05. At 05:07 UTC, 58 minutes later and about
15 minutes after everything else for this gene was finished, the run was still in
progress and no `SYCP2-deep-research-openscientist.md` had been written (its log had not
advanced past start-up). **This review was therefore made without provider deep
research.** It rests on the UniProt record, the GOA-cited publications, the additional
publications listed under "Sources read", the PANTHER tree extract and ontology and
annotation look-ups. If the report arrives later it should be read against this review
and any disagreement recorded here and in the reference's `reference_review`; the
report itself must not be edited.
