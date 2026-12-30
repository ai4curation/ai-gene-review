# CASP5 (human caspase-5, P51878) — curation notes

Curated for issue #3954 (NLRP3 inflammasome project cohort). No provider deep-research file could be
generated in this environment (`just deep-research human CASP5 --provider perplexity` failed with
`Provider 'perplexity' not available`), so these are hand-written notes with inline provenance, as
`CLAUDE.md` directs. They are **not** a `-deep-research-<provider>.md` file.

## 1. What the gene is

CASP5 is one of the three human inflammatory caspases encoded in the *CASP1/CASP4/CASP5* cluster on
chromosome 11. It was cloned twice in 1995–1996 as ICE(rel)-III / ICH-3
[source: PMID:7797592 "Two novel members of this new family of ICE/CED-3-related proteases, designated ICErel-II and ICErel-III, were cloned from human monocytic cells."] and as protease TY
[source: PMID:8617266 "The present study describes the identification and molecular cloning of a new member of the interleukin-1 beta-converting enzyme (ICE) family denoted transcript Y (TY)."].

CASP4 and CASP5 arose by a primate-specific duplication of the gene that is *Casp11* in mouse
[source: PMID:38785927 "Caspase-4 and caspase-5 have evolved via the duplication of a single ancestral gene in a subclade of primates, including humans."], and CASP4 is the closer functional ortholog of
Casp11 [source: PMID:42020739 "CASP4 (not CASP5) is the functional ortholog of murine caspase-11, mediating noncanonical inflammasome activation upon cytosolic LPS detection during Gram-negative bacterial infection"].

Domain architecture (UniProt P51878): N-terminal CARD (residues 56–148), then the p20 (137–327) and
p10 (347–434) halves of the peptidase-C14A catalytic domain, with the catalytic dyad at His267 and
Cys315. `C315A` abolishes protease activity
[source: file:human/CASP5/CASP5-uniprot.txt "C->A: Abolishes protease activity."].

## 2. Core arm: cytosolic LPS receptor of the non-canonical inflammasome

The defining molecular function is direct recognition of cytosolic LPS by the CARD:

- [source: PMID:25119034 "Human caspase-4 and the mouse homologue caspase-11 (hereafter referred to as caspase-4/11) and also human caspase-5, directly bound to LPS and lipid A with high specificity and affinity."]
- [source: PMID:25119034 "LPS binding was mediated by the CARD domain of the caspase."]
- [source: PMID:38785927 "Intracellular LPS binds to the caspase activation and recruitment domain (CARD) of caspase-5, leading to the formation of a non-canonical inflammasome."]

A 2026 preprint shows CASP5 assembles supramolecular organizing centres in macrophages, and that
CASP4 and CASP5 are tuned to partly non-overlapping LPS chemotypes:

- [source: PMID:42999155 "We demonstrate that CASP4 and CASP5 also form catalytically dependent SMOCs in response to bacterial LPS in macrophages."]
- [source: PMID:42999155 "Furthermore, we find that CASP4 and CASP5 differentially respond to distinct LPS structural variants that fail to activate CASP11"]

Note this is a bioRxiv preprint (2026-10-13) and is treated as supporting rather than establishing
evidence here.

Downstream of activation CASP5 autoprocesses and cleaves after Asp:

- [source: file:human/CASP5/CASP5-uniprot.txt "Reaction=Strict requirement for Asp at the P1 position."]
- [source: PMID:8617266 "we demonstrate that TY has protease activity on its own precursor and that this activity is dependent on the presence of a cysteine residue at position 245."] — the residue number
  is that of the 1996 clone, not of the current 434-residue UniProt sequence, so it is quoted without
  mapping it.
- In monocytes it is CASP5, not CASP4, that is visibly processed on LPS exposure
  [source: PMID:26508369 "Although caspase-4 remains uncleaved, caspase-5 undergoes rapid processing upon LPS treatment."]

Established substrates:

- **GSDMD** → pyroptosis [source: PMID:26375003 "Caspase-1 and caspase-4/5/11 specifically cleaved the linker between the amino-terminal gasdermin-N and carboxy-terminal gasdermin-C domains in GSDMD, which was required and sufficient for pyroptosis."]; the resulting N-terminal fragment forms pores
  indistinguishably whichever inflammatory caspase cut it [source: PMID:29898893 "This assembly and pore formation process is independent on whether GSDMD has been cleaved by caspase-1, caspase-4, or caspase-5."]
- **pro-IL-18** → mature IL-18 [source: PMID:37993714 "This binary recognition is also used by caspase-5 as well as caspase-1 to process pro-IL-18."]; [source: PMID:37993714 "Cleavage by caspase-1, -4 or -5 induces substantial conformational changes of IL-18 to generate two critical receptor-binding sites."]
  Reactome models this as `CASP5 cleaves IL18 at D36` (R-HSA-9947978).
- **pro-IL-1β / IL-1 release** in human monocytes [source: PMID:26508369 "Here we report that caspase-4 and caspase-5 mediate IL-1α and IL-1β release from human monocytes after LPS stimulation."];
  [source: PMID:26508369 "We also identify an additional caspase-5 cleavage product in LPS-stimulated monocytes, which correlates with IL-1 secretion."] Reactome models `CASP5 cleaves IL1B at D27`
  (R-HSA-9960522). Note the 1995/1996 cloning papers both failed to see pro-IL-1β processing
  [source: PMID:7797592 "Pro-interleukin-1 beta processing activity could not be detected in cells transfected with ICErel-II or ICErel-III"], so the IL-1β arm is best read as regulation of IL-1β
  production (partly via NLRP3/CASP1) rather than as the dominant direct activity.
- **CASP3/CASP7** [source: PMID:42044191 "intracellular LPS and the gram-negative bacterial pathogen Salmonella activate CASP4/5 in macrophages to directly cleave and activate CASP3 and CASP7."];
  [source: PMID:42044191 "CASP1, CASP4, CASP5 and to a lesser extent, CASP11, processed CASP3C163A and CASP7C186A but failed to process the D175A and D198A mutants"]

Bacterial defence: CASP5 loss is dispensable for the response to transfected LPS but matters during
infection, and acts non-redundantly with CASP4:

- [source: PMID:26173988 "Although deletion of caspase-5 did not confer protection against transfected LPS, cell death and IL-1β production were reduced after infection with Salmonella."]
- [source: PMID:26173988 "Furthermore, double deletion of caspase-4 and caspase-5 had a synergistic effect in the context of Salmonella infection."]
- [source: PMID:26173988 "We also show that both caspase-4 and caspase-5 are functionally important for appropriate responses to intracellular Gram-negative bacteria."]
- The platform for IL-1β maturation downstream of CASP4/5 is NLRP3 [source: PMID:26173988 "Our results identify the NLRP3 inflammasome as the specific platform for IL-1β maturation, downstream of cytoplasmic LPS detection by caspase-4/5."] — this is why CASP5 belongs to the NLRP3 inflammasome
  project cohort even though it is not a component of that complex.

## 3. Expression: what makes CASP5 different from CASP4

CASP4 is constitutive and ubiquitous; CASP5 is inducible and tissue-restricted.

- [source: PMID:38785927 "The expression level of the CASP5 gene is very low in the basal state, but strongly increases in the presence of LPS."]
- [source: PMID:38785927 "Healthy human volunteers who intravenously received a low dose of LPS showed peak expression levels of more than 10-fold compared to basal levels"]
- [source: PMID:16893518 "transcription of caspase-5 was upregulated by lipopolysaccharide (LPS) in a caspase-11-like manner in human PBMC in vivo."]
- [source: PMID:42020739 "Collectively, these results reveal CASP5 expression restricted specifically to the human intestinal epithelium, in contrast to the broader tissue distribution of CASP4."]

UniProt's TISSUE SPECIFICITY line still reflects the 1995 Northern blots
[source: file:human/CASP5/CASP5-uniprot.txt "Expressed in barely detectable amounts in most tissues except"]
and is at odds both with HPA ("Group enriched (intestine, lymphoid tissue)", `DR HPA` line) and with
the 2026 single-cell and organoid data above. Recorded as an `OUTDATED_STATEMENT` source defect
rather than as a correction we can make ourselves.

## 4. New arm (2026): CASP5C cleaves APC and amplifies Wnt in gut epithelium

A 2026 *Nature* paper reports a non-immune, isoform-specific function that is the first positive
function assigned to CASP5 outside inflammation:

- [source: PMID:42020739 "Here we show that CASP5 is restricted to the human intestinal epithelium and manifests as three isoforms-CASP5A, CASP5B and CASP5C-among which CASP5C uniquely promotes Wnt signalling"]
- The isoforms map onto the UniProt entry: [source: PMID:42020739 "CASP5b lacks CASP5a amino acids 5–62 and has a shorter CARD by 7 amino acids (56–62), while CASP5c lacks the entire CARD"] — i.e. CASP5a =
  P51878-1, CASP5b = P51878-2, CASP5c = P51878-3 (the isoform whose VSP_038990 replaces residues
  1–145 with `MAA`, deleting the CARD).
- Mechanism: [source: PMID:42020739 "Lacking the inhibitory caspase activation and recruitment domain (CARD) of CASP5A and CASP5B, CASP5C cleaves the central scaffold protein APC at Asp556 in the Armadillo repeat domain, destabilizing the β-catenin destruction complex and thereby enhancing Wnt signalling."]
- Partner: [source: PMID:42020739 "Dishevelled interacts with the CASP5 catalytic domain through its DEP (dishevelled, EGL-10 and pleckstrin) domain."]
- Phenotype: [source: PMID:42020739 "Endogenous and ectopic CASP5C drive growth of colonic and small intestinal organoids"]
- The same paper reports that CASP5 is *not* required for non-canonical inflammasome responses in
  intestinal epithelium [source: PMID:42020739 "noncanonical inflammasome activation and intracellular clearance of Salmonella Typhimurium and Shigella flexneri were mediated by CASP4 but not CASP5 in primary intestinal epithelial cells (IEC) from cultured human colonic organoids"].

How this sits with §2: the two are not in direct conflict, because the cell types differ. The
LPS-sensing arm is documented in monocytes/macrophages (Viganò 2015, Baker 2015, the 2026 SMOC
preprint); the dispensability result is in non-phagocytic intestinal epithelial cells, which the same
paper shows lack TLR4, NLRP3 and IL-1β. The honest reading is that CASP5 has a conditional,
cell-type-restricted inflammasome role and a separate CARD-less isoform with a homeostatic Wnt role,
and that the relative weight of the two is unsettled.

## 5. Regulation

- SERPINB1 is an endogenous brake [source: PMID:30692621 "Here we report that serpin family B member 1 (SERPINB1) limited the activity of those caspases by suppressing their caspase-recruitment domain (CARD) oligomerization and enzymatic activation."], and the CASP5 GOA record's only IPI row is this
  interaction (UniProtKB:P30740 = SERPINB1).
- Pyrin/MEFV binds inflammasome components and dampens IL-1β processing
  [source: PMID:17431422 "Here we show that the Pyrin SPRY domain not only interacts with NALP3, but also with caspase-1 and its substrate pro-interleukin(IL)-1beta."]; UniProt records the MEFV interaction
  for CASP5 itself from this paper, which the abstract alone does not show, so it is taken on the
  curator's authority rather than re-asserted here.
- Microsatellite instability: *CASP5* carries a coding mononucleotide repeat that is a frequent
  frameshift target in MSI tumours "Frameshift mutations at mononucleotide repeats in caspase-5 and other target genes in endometrial and gastrointestinal cancer of the microsatellite mutator phenotype" (PMID:10383166). Relevant to disease genetics, not to normal gene function; no GO annotation
  follows.

## 6. Annotation problems found in the GOA record

1. **`GO:0071260` cellular response to mechanical stimulus (IEP, PMID:19593445)** — the cited paper is
   "Expression of the Bcl-2 protein BAD promotes prostate cancer growth", which concerns neither CASP5
   nor mechanical stimulus. The same PMID carries this term on ~30 rows across this repository's gene
   set, so the fault is a reference-level batch error rather than a slip on CASP5. No intended
   replacement could be established, so the row is `UNDECIDED` and the reference is marked `MISCITED`,
   following the precedent already set in `genes/human/BCL10`.
2. **`GO:0021762` substantia nigra development (HEP, PMID:22926577)** — the paper is an adult-tissue
   expression survey [source: PMID:22926577 "Using a quantitative proteomic approach, we investigated protein expressions in the substantia nigra of Alzheimer's disease, Huntington's disease, and Multiple sclerosis."]. Detection of a protein in adult substantia nigra is not evidence of a role in that
   structure's development, and CASP5's expression is intestinal/myeloid. Removed.
3. **`GO:0043525` positive regulation of neuron apoptotic process (IBA)** — the PAINT IBD sits at
   `PTN000047947`, the pan-caspase node, and its donor set
   [source: file:interpro/panther/PTHR47901/PTHR47901-paint.tsv "PTN000047947 GO:0043525 P IBD false MGI:MGI:1277950|RGD:2275|RGD:620945|RGD:69274|RGD:70967|WB:WBGene00000417"]
   is entirely apoptotic executioner caspases plus *C. elegans* ced-3. No inflammatory caspase evidence
   seeds it, and CASP5 is not expressed in neurons. Removed as over-propagation.
4. **`GO:0004197` IDA on PMID:16920334** — the Cop/CARD-only-protein paper's abstract reports
   interactions with caspase-1 and caspase-4 only [source: PMID:16920334 "in addition to the known interaction of Cop and caspase-1, we demonstrated a novel interaction of Cop with caspase-4."]. The term itself
   is certainly right for CASP5, so the row is accepted; the possibility that the row belongs on CASP4
   is recorded only as a `SUSPECTED` / `CHECK` query, since the full text was not read.
5. **UniProt `CC FUNCTION`** on P51878 says the exosite that governs GSDMD/IL-18 recognition is "on
   CASP4" [source: file:human/CASP5/CASP5-uniprot.txt "but depends on an exosite interface on CASP4"]. In the
   CASP5 entry this reads as CASP5's substrate choice depending on a surface of a different protein;
   PMID:37993714 shows CASP5 uses the same binary mechanism itself. Recorded as a
   `WRONG_STATEMENT` / `CHECK` defect.

## 7. Where the IBA rows come from

From `interpro/panther/PTHR47901/PTHR47901-paint.tsv`:

- `PTN000047947` (pan-caspase): GO:0005737, GO:0004197, GO:0006915, GO:0043525.
- `PTN002573059` (CASP1/4/5 clade, `taxon:117571`): GO:0072558, GO:0050729, GO:0070269.
- `PTN008306143`: GO:0005829.

Two of these are seeded by CASP5's own experimental annotations —
[source: file:interpro/panther/PTHR47901/PTHR47901-paint.tsv "PTN002573059 GO:0072558 C IBD false UniProtKB:P51878|ZFIN:ZDB-GENE-000616-3|ZFIN:ZDB-GENE-020812-1"]
and the GO:0005829 row — which is the expected marker of experimental grounding on the target, not
circularity (`projects/IBA_REVIEW.md`).

## 8. Open questions

- Which cell types actually use CASP5 as an LPS receptor in vivo, given that it is dispensable in
  intestinal epithelium yet is the processed caspase in LPS-treated monocytes?
- Does the CARD-less CASP5C isoform retain any LPS-independent proteolytic regulation, and is APC its
  only physiological substrate?
- Which LPS chemotypes discriminate CASP4 from CASP5? The preprint result needs a peer-reviewed
  version before it can carry annotations.
