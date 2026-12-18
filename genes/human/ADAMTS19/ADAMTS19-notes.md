# ADAMTS19 evidence and annotation review

## 2026-12-09 — initial review

ADAMTS19 (HGNC:17111; UniProt Q8TE59) encodes an ADAMTS-family protein with an inferred extracellular zinc-dependent metalloendopeptidase function. The strongest target-specific evidence concerns heart valve matrix integrity and maturation; the physiological cleavage substrate remains unresolved. This is distinct from the established substrate repertoires of other ADAMTS proteins.

### Primary evidence and its limits

- [PMID:31844321, Loss of ADAMTS19 causes progressive non-syndromic heart valve disease](https://pubmed.ncbi.nlm.nih.gov/31844321/): native full text, Results and Figs. 1–6, was read. Four affected individuals in two consanguineous families carried biallelic loss-of-function alleles; the small linkage analysis alone was not significant. Mouse knockout produced progressive aortic dysfunction in 29/77 animals at three months, with disordered valve matrix and “smaller collagen type I fibers” (Results, Fig. 4). These are organizational phenotypes, not a collagen-cleavage assay. No dysfunction was found in the other mouse valves examined. The original human Supplementary Table S1 nevertheless records mild mitral dysplasia in family 1 II-2 and grade I mitral regurgitation in II-5 (supplement p. 22). The annotation reviewer inspected that publisher supplement in memory; it is not included in the native publication cache. Thus the human mitral observation is retained without projecting the mouse aortic phenotype onto all valves.
- [PMID:32323311, ADAMTS19-associated heart valve defects: Novel genetic variants consolidating a recognizable cardiac phenotype](https://pubmed.ncbi.nlm.nih.gov/32323311/): the native cache is abstract-only. The original [institutional publisher PDF](https://repub.eur.nl/pub/127545/Repub_127545.pdf) was additionally read, including Methods/Results and Table 1 (pp. 2–6). Six patients from three families carried three additional loss-of-function variants. Family 1's brother had a congenital ventricular septal defect that closed spontaneously and trivial tricuspid insufficiency. Family 3's index patient had thickened atrioventricular valves with mild mitral and tricuspid insufficiency. These support bounded non-core developmental annotations; they do not establish a distinct septal enzyme mechanism. Canonical quotations in the YAML use only exact text actually present in the native cache. Detailed PDF findings remain explicitly located prose.
- The Wnt-responsive expression in human valve interstitial cells and altered Klf2 in knockout mouse endothelium in PMID:31844321 support a proposed mesenchymal-to-endothelial feedback model. They do not show that ADAMTS19 is a Wnt ligand, transcription factor, or KLF2-cleaving enzyme. Reporter and RNA localization in interstitial cells are not direct extracellular protein localization.

The native UniProt record annotates secretion/extracellular matrix localization and zinc binding by similarity (ECO:0000250). These inferences are consistent with the family and retained IBA assertions but are not presented as ADAMTS19 purified-enzyme or localization assays. No collagenase, fibronectinase, versicanase, aggrecanase, procollagen-processing or von Willebrand factor activity is asserted. No NEW process annotation is proposed from necessity or disease phenotypes.

### Annotation decisions

All 17 native annotation contexts retain their original term, evidence code, reference, donor list and flags. Broad extracellular protease/proteolysis/matrix assertions are accepted at their stated inferential evidence level. The generic metallopeptidase term is refined to the already supported metalloendopeptidase term. Valve/septal morphogenesis and collagen organization remain non-core observations; collagen fibril organization does not imply collagen is a proteolytic substrate. The enzyme-centered core has no named substrate and does not turn developmental outcomes into separate molecular activities.

### Phylogenetic evidence

The native `ADAMTS19-phylo.yaml` uses the existing immutable PANTHER 19.0 PTHR13723 tree-only database and the retained PAINT slice. Target Q8TE59 is leaf PTN002492472, subfamily PTHR13723:SF197. All four IBA rows inherit from PTN000347317; the path to the target spans 17 edges and three duplications. This is a curator's ancestral placement, not a pairwise donor-count vote. Source-version differences and an unresolved zebrafish identifier are left visible. The cache has zero alignment columns, so no sequence identity, coverage, catalytic-residue conservation, or MSA-based loss claim is made. The generated file is not hand-edited.

### Research provenance and follow-up

Native fetch created the UniProt record, GOA and initial review before curation. Falcon deep research failed with HTTP 403; the Perplexity-lite fallback failed with an insufficient-quota response. Manual primary-source research is documented here; no provider-named deep-research file was fabricated. Optional cancer, retinal, ovarian and broader clinical literature was screened as leads but is not needed to substantiate the retained core and is not promoted to new annotations.

Follow-up priorities are to identify physiological substrates using active-site controls and direct cleavage-site measurements, distinguish catalytic from noncatalytic matrix effects in valve cells, and test which molecular event links interstitial-cell ADAMTS19 to endothelial mechanosensing. No isoform-specific mechanism is inferred from a record with no seeded alternative-products section.

This gene remains in progress until its content PR has passed the required review and checks and is verified merged. The CLINGEN_MENDELIAN project checkbox is handled separately after delivery. Validation and independent QA results are recorded in the PR.

## 2026-12-09 — hosted review follow-up

The IPR024079 metallopeptidase row is TOO_GENERAL, with no replacement request. The accepted metalloendopeptidase/proteolysis rows and the core now quote the target M12B domain, annotated active site and catalytic zinc ligands, together with the corresponding PAINT node summaries. The UniProt features are sequence/similarity annotations and the tree is alignment-free; neither is target-specific enzymology or evidence for a named substrate. Counts are 7 ACCEPT, 9 KEEP_AS_NON_CORE and 1 TOO_GENERAL, with no MODIFY, NEW or REMOVE. [Native UniProt Q8TE59; native PANTHER 19.0 target-path report.]

For the existing ECM-organization IBA, the native report also identifies mouse Adamts19 (MGI:2442875/P59509) as a one-to-one-ortholog seed at the Euarchontoglires node PTN000347605, tree distance 0.077. This strengthens the matrix role specifically; catalytic inheritance still rests on the appropriate ancestral placement and sequence-domain evidence, without using donor counts as a confidence score.
