# atoh1a (Danio rerio) review notes

Accession: UniProtKB:B0R059 (TrEMBL, unreviewed, 292 aa; secondary A0A8M1P6Y3). ZFIN:ZDB-GENE-990415-17.
Synonyms in the record: ath1, atoh1, Atoh1.1, ZATH-1, zath1, Zath1a.

## Source files

- `atoh1a-uniprot.txt`: UniProt text from the EBI Proteins API (rest.uniprot.org is blocked here).
- `atoh1a-goa.tsv`: GOA rows from the repo's fetch_goa_data against QuickGO (30 rows).
- The stub YAML was seeded with every GOA row; the PMIDs in those files were cached beforehand.
- New papers cached for this review with `ai-gene-review fetch-pmid`: 18583612, 20388506, 20876657,
  21801718, 22031898 (cached, not cited), 22378871, 29548943, 32012186, 38276966, 40446213.
- Literature was found with Europe PMC searches (`(atoh1a OR "atonal homolog 1a") AND zebrafish`, the same
  with zath1/ath1 for 1998-2017, `"atoh1a mutant"`, `atoh1a AND fh282`). Europe PMC returned a 500 error
  for the full text of PMC13087419 (Bertola et al. 2026), so that paper is abstract-only.
- The PANTHER tree could not be read (`just phylo` cannot run here), so the IBA verdicts do not rest on
  the node placement.

## Protein

- bHLH domain 118-170 (PROSITE PS50888), with disordered regions around it; InterPro IPR032661 ATOH1_bHLH;
  PANTHER PTHR19290:SF82 (TRANSCRIPTION FACTOR ATOH1).
- The fh282 allele is R126W in the basic region [source: PMID:22378871 "The atoh1a_fh282 mutant strain carries a missense mutation, aa126 arginine to tryptophan"]. In B0R059, residues 121-130 are MAANARERRR, so 126 is R.
  Kidwell et al. describe it as [source: PMID:29548943 "a missense mutation within the bHLH DNA domain that causes the loss of sensory hair cells in the zebrafish lateral line"].

## Inner ear

- atoh1a and atoh1b are jointly needed for hair cells and have proneural function [source: PMID:17166920 "Two zebrafish homologs, atoh1a and atoh1b, are together necessary for hair cell development."] [source: PMID:17166920 "Interactions with the Notch pathway confirm that atoh1 genes have early proneural function."] [source: PMID:17166920 "Fgf3 and Fgf8 are upstream activators of atoh1 genes during both phases"]. Abstract only.
- Double knockdown removes hair cells [source: PMID:20025865 "co-injection of atoh1a-MO, atoh1b-MO and p53-MO (2.5, 7.5 and 7.5 ng, respectively) resulted in complete absence of hair cells through at least 48 hpf in more than 90% of morphants."]. Misexpression makes ectopic hair cells [source: PMID:20025865 "Activation of hs:atoh1a at 24 hpf resulted in production of excess and ectopic hair cells throughout the ventromedial wall of the otic vesicle by 33–34 hpf"]. Sox2 does not block this [source: PMID:20025865 "Co-activation of hs:atoh1a and hs:sox2 also led to formation of ectopic hair cells"].
- Competence is limited [source: PMID:21801718 "At no stage was atoh1a sufficient to induce sensory development in dorsal or lateral non-sensory regions of the otic vesicle."] and is widened by Fgf/Sox2 [source: PMID:21801718 "Thus, expression of fgf3, fgf8 or sox2 strongly enhances competence to respond to Atoh1."]. Early targets
  [source: PMID:21801718 "Some of the earliest targets of atoh1a/b in the zebrafish otic placode and vesicle are Notch pathway genes deltaA and deltaD"].
- Knockdown reduces hair cells but not neurons [source: PMID:17035528 "In the developing zebrafish inner ear, loss-of-function of atoh1a leads to fewer hair cells (21.6 ± 2.1; n = 20; p < 0.005), but the number of neurons remains unaffected"].
- Otic neurogenesis (morpholino only, which conflicts with the result above) [source: PMID:25568117 "In embryos injected with atoh1a MOs, otic neurod expression and SAG area showed significant decreases"]. The ChIP-seq
  used overexpressed Myc-tagged protein [source: PMID:25568117 "A total of 2112 (Sox9a group) and 4580 (Atoh1a group) peaks were mapped to 1217 and 3106 candidate genes"]. No motif analysis was reported, so chromatin binding
  is kept as non-core.

## Lateral line

- Expression is restricted during hair cell fate selection [source: PMID:11287207 "We describe progressive restriction of proneural and neurogenic gene expression in the migrating PLLP that appears to correlate with selection of hair cell fate in maturing neuromasts."]. Abstract only, and expression only. The ZFIN
  IMP row to GO:0042668 cites this paper; with no loss of function in the abstract and a lateral line
  tissue under an auditory term, the row is UNDECIDED and the basis is raised as a question.
- Requirement for hair cells [source: PMID:16678150 "Gene knockdown experiments demonstrate that loss of function of either gene, but not of the related proneural gene neurogenin1 (ngn1), abrogate the appearance of hair cell markers."] [source: PMID:16678150 "Overexpression of ath1 can induce nrd"]. Here ath1 = atoh1a (synonym in UniProt).
- In the primordium [source: PMID:20876657 "it drives expression of fgf10 and of the Notch ligand deltaD, while it inhibits expression of fgfr1"] [source: PMID:20876657 "As a source of Fgf10, the central cell activates the FGF pathway in neighboring cells, ensuring that they form stable epithelial rosettes."]. Upstream Fgf [source: PMID:18583612 "fgf3/10 signals localized to the leading zone are required for rosette formation, atoh1a expression, and primordium migration."].
- Mutant: [source: PMID:22378871 "a loss-of-function in Atoh1a that prevents the development of hair cells in neuromasts"]; [source: PMID:38276966 "The transcription factor atoh1a is required for HC fate specification in zebrafish lateral line neuromasts"].
- [source: PMID:21084119 "Under the control of a master gene of hair cells, Atoh1a, Atp2b1a functions during progenitor cell proliferation and hair cell differentiation."]
- PMID:18599504 (Lecaudey 2008): the abstract does not mention atoh1a, so the ZFIN morpholino row is deferred
  to the curator.

## Hindbrain and cerebellum

- [source: PMID:32012186 "We unveiled that atoh1a is necessary and sufficient for specification of LRL cells by activating atoh1b"] [source: PMID:32012186 "We showed that atoh1a may behave as the cell fate selector gene, whereas atoh1b functions as a neuronal differentiation gene"].
- [source: PMID:29548943 "Using genetic mutants we find that of the three zebrafish atoh1 paralogs, atoh1c and atoh1a are required for the full complement of granule neurons."] [source: PMID:29548943 "We found that in atoh1afh282; atoh1cfh367 double mutant embryos there was a near-complete loss of cbln12 expression"]. But atoh1a alone has no effect
  [source: PMID:29548943 "Loss of neither atoh1a or atoh1b had any detectable effect on cbln12 expression"], and ZFIN,
  which curated this paper, gave GO:0021707 only to atoh1c (IMP). A NEW atoh1a IGI row was dropped; see
  suggested_questions.
- Expression in the URL [source: PMID:20388506 "three atoh1 genes, atoh1a, atoh1b, and atoh1c, are expressed in overlapping but distinct expression domains in the upper rhombic lip (URL)"].
- Disease modelling [source: PMID:41592563 "In vivo modeling using zebrafish showed that C-terminal truncations of atoh1a are sufficient to disrupt hindbrain neurogenesis and lateral-line hair cell specification."].
  Abstract only.

## Other

- Merkel cells: expression marker only [source: PMID:40446213 "we establish that dendritic Merkel cells (dMCs) express atonal homolog 1a (atoh1a)"]. No function was tested, so no annotation.

## Paralog checks

- atoh1b (ZFIN ZDB-GENE-041201-1, which is in the IBA seed lists) and atoh1c are distinct genes. Every paper
  cited names atoh1a, zath1 or ath1 explicitly. Kani 2010 and Kidwell 2018 separate all three paralogs.

## Could not verify

- Full texts of 11287207, 16678150, 17166920, 18599504, 21084119, 20876657 and 41592563 (abstracts only).
- The ZFIN genotype and morpholino ids (ZDB-GENO-980202-1107, ZDB-GENO-140225-2/-3, ZDB-MRPHLNO-*,
  ZDB-CRISPR-260708-*), which were not resolved because zfin.org is blocked here.
- PANTHER node placement for the IBA rows, especially GO:0061564 axon development (kept as non-core, aligned
  with neurog1).

## Second review (2026-12-13)

Changes after an independent reviewer's findings:
- GO:0042668 (IMP, PMID:11287207): ACCEPT changed to UNDECIDED (expression-only abstract, lateral line tissue);
  removed from core_functions. The suggested question is kept.
- GO:0042491 (IGI/IMP, PMID:17166920): ACCEPT changed to MODIFY to GO:0060113 inner ear receptor cell
  differentiation. GO:0042491 is_a GO:0060113 and GO splits auditory from vestibular (GO:0060114); hair cell
  loss does not show auditory identity. core_functions now uses GO:0060113. The module node atoh1a_determinant
  still lists GO:0042491 and GO:0042668 and needs the same change (not edited here).
- GO:0048839 (IMP, PMID:17035528): KEEP_AS_NON_CORE changed to MODIFY to GO:0060113 (full text: fewer anterior
  macular hair cells, neurons normal). The PMID:25568117 row (otic neurogenesis readout) and the PMID:41592563
  row (abstract only) stay KEEP_AS_NON_CORE, with reasons saying why no refinement is supported.
- NEW GO:0021707 (IGI, PMID:29548943) removed: atoh1a loss alone had no effect, and ZFIN gave the term only
  to atoh1c. QuickGO: zebrafish GO:0021707 rows exist (atoh1c IMP; hgfa IGI with a met morpholino, so ZFIN
  does make IGI rows from combined loss); mouse Atoh1 (P48985) and human ATOH1 (Q92858) carry no granule cell
  term. Added as a suggested question; description and core function 3 reworded to say redundancy.
- GO:0061564 axon development (IBA): UNDECIDED changed to KEEP_AS_NON_CORE, aligned with neurog1 (same node
  PTN000446010); propagation_review removed.
