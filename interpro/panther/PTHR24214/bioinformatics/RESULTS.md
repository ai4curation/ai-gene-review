# PDZ and LIM protein family evidence

Run the following commands from the repository root with the project environment active. The tree queries use the pinned PANTHER 19.0 SQLite database in `.cache/panther_release/`. The web queries read UniProt, the Human Protein Atlas and IntAct. The tables record the results retrieved on 2026-12-27.

```bash
dir=interpro/panther/PTHR24214/bioinformatics
python "$dir/clades.py" > /tmp/pdlim-clades.tsv
python "$dir/membership.py" > /tmp/pdlim-membership.tsv
python "$dir/localization.py" > /tmp/pdlim-localization.tsv
python "$dir/interactions.py" > /tmp/pdlim-interactions.tsv
```

## Family membership and PAINT nodes

Seven reviewed human proteins have a current PTHR24214 cross-reference. Each has both a PDZ domain (Pfam PF00595) and a LIM domain (PF00412). The release tree also contains PRICKLE4/Q2TBC4 in SF34. Its current record assigns PTHR24211:SF35 and reports a PET domain (PF06297) and LIM domains. This discrepancy matters when applying binding activities that require a PDZ domain.

The Eumetazoa and Bilateria nodes in the PAINT file span 188 and 187 release leaves, respectively. PTN002383542 is a duplication with 162 descendants. Release 19 places two nodes from the same assertion file in PTHR24216. PTN000655348 contains human O43294, O60711 and P49023. PTN007780141 contains human O43294. Their descendant sets are in `clades.tsv`.

## Localization

HPA004749 reports cytosolic PDLIM3 in LHCN-M2, Rh30 and U2OS cells. For PDLIM7, antibodies HPA018794 and HPA048815 both report actin filaments and focal adhesion sites in U-251MG and U2OS. Only HPA048815 reports nucleoplasm in those lines. The antibody assay validation field is reproduced as supplied for each cell observation. The UniProt rows in the same table are vocabulary mappings, distinct from the antibody measurements. [PDLIM3](https://www.proteinatlas.org/ENSG00000154553-PDLIM3/subcellular) · [PDLIM7](https://www.proteinatlas.org/ENSG00000196923-PDLIM7/subcellular)

## Interaction evidence

For each imported IPI annotation, `interactions.py` requires its PMID, target and WITH/FROM partner to match the IntAct experiment. It preserves a named isoform, unnegated interaction accession, detection method, tested fragments and host and participant taxa. Several experiments can support one GOA row. All 31 PDLIM7 HuRI partners have a validated two-hybrid record. A missing match denotes the scope of this IntAct lookup. Other experiments must be checked in the cited paper or its primary dataset. [IntAct](https://www.ebi.ac.uk/intact/) · [HuRI](https://pubmed.ncbi.nlm.nih.gov/32296183/)

Run `python interpro/panther/PTHR24214/bioinformatics/pdlim7_datasets.py` to regenerate the BioPlex, junction microscopy and Reactome records. BioPlex 2.0 reports a PDLIM7–BAG3 edge in 293T, and BioPlex 3.0 reports it in both 293T and HCT116. The published 2.0 edge list has no PDLIM7–TSG101 pair. In the E-cadherin study, Table S1 identifies PDLIM7 in the proximity assay. Table S3 separately records the junction and actin-filament pattern of the GFP fusion in MKN28 cells and the fraction scored at junctions. Reactome lists a cytosolic PDLIM7 entity in the set of six alternative RET interactors. [BioPlex downloads](https://bioplex.hms.harvard.edu/downloadInteractions.php) · [Biostudies supplementary tables](https://www.ebi.ac.uk/biostudies/studies/S-EPMC4972397) · [Reactome set](https://reactome.org/content/detail/R-HSA-8855913)

Run `python interpro/panther/PTHR24214/bioinformatics/prickle.py` to check the release-19 SF34 branch against current UniProt cross-references. PTN000655152 has seven leaves, all assigned to SF34 in release 19. Six current records carry PTHR24211:SF35, PF06297 (PET) and PF00412 (LIM). The cat record M3WY10 has neither PANTHER nor Pfam cross-references. This identifies a branch placement discrepancy affecting transfer of activities that depend on the PDZ domain.
