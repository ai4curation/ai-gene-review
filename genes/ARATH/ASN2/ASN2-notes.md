# ASN2 evidence audit

PMID:9881155 complements a yeast asparagine auxotroph with ASN2/ASN3 and identifies the glutamine-binding architecture. This supports the conserved glutamine-hydrolyzing ASNS class, but is not a purified donor-selectivity measurement. Full text of PMID:22789031 publisher text was inspected at https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-3040.2012.02576.x : native knockout/knockdown, phloem-companion-cell immunolocalization and 15N remobilization support asparagine synthesis. Its recombinant Cys2Gly protein was an antibody antigen, not a native glutaminase kinetic assay. The proposed GABA-shunt compensation is a metabolite-based interpretation, not measured flux. Salt response in PMID:21478030 remains contextual. Full text of PMID:30664249 publisher text was inspected; target-specific SG supplement download returned 403, so ASN2 sequestration remains unresolved here, without asserting absence.

All original annotation payloads retained; only review objects were curated. Falcon and perplexity-lite fallback were attempted concurrently with publication caching and failed (403/401 provider errors); no provider report was fabricated. FEBA is not applicable to this plant panel.

All annotations were assessed as biological claims. Specific true functions were retained across evidence codes; broad terms were refined; unresolved compartment/affinity-screen claims were not converted into negative evidence. No NEW annotations were added solely to fill module coverage.

Supplementary-table provenance and exact target rows are in `../ASP2/ASP2-source-analysis/` (or the local ASP2-source-analysis directory for ASP2). PMID:28887381 is a mixed-fraction protein-correlation study, not automatic evidence of every annotated compartment. PMID:21533090 S3 peptide detection and S4 targeting classification were inspected; S5 merely lists prior GO assertions and was not used as independent evidence.


## PR #5568 follow-up, 2026-10-26

Repaired authored citation spacing and fused numeric prose while preserving original annotation payloads, every action, raw UniProt/GOA records and all existing supporting quotations. Source-cited passages in notes were protected from rewriting. Replaced the shared generic question/experiment with tests of this exact protein and its unresolved compartment assignments.

## PANTHER 19.0 IBA propagation audit, 2026-12-23

- Generated `ASN2-phylo.yaml` (`PTHR11772`, `ASN2` leaf `PTN000206508` in `PTHR11772:SF2`, 21 steps and 3 duplications below LUCA root `PTN000206334`, 20 steps below Archaea-Eukaryota node `PTN000206335`).
- `GO:0004066` (`asparagine synthase (glutamine-hydrolyzing) activity`, `ACCEPT`, `NO_FAILURE_CORE`): 6/6 seeds resolved across both branches of `PTN000206334` (`target_in_seed_clade: true`), nearest `SGD:S000006349` (55% identity over 519 aligned columns) and *E. coli* `asnB` `UniProtKB:P22106` (59% identity over 533 columns).
- `GO:0005829` (`cytosol`, `ACCEPT`, `NO_FAILURE_CORE`): 2/2 mammalian seeds (`UniProtKB:P08243`, `MGI:MGI:1350929`) cluster in Euarchontoglires (`PTN000206411`, 15 steps below `PTN000206335`, `target_in_seed_clade: false`), 42–43% identical to `ASN2` over 515–517 columns; cytosolic localization holds on *Arabidopsis* cytosolic proteomics (`PMID:25293756`), `ASN2-uniprot.txt` (`FT CHAIN 2..578` with no `TRANSIT` or `SIGNAL` feature), and the family review's note that human ASNS is cytosolic, yeast enzymes are not mitochondrial and are probably cytosolic, and no family member is known to be organellar (`PTHR11772-review.yaml`).
- `GO:0070981` (`L-asparagine biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`): 8/8 seeds resolved across both branches of `PTN000206334` (`target_in_seed_clade: true`), including paralog `AGI_LocusCode:AT3G47340` (*Arabidopsis* `ASN1`, 79% identity over 535 columns).
