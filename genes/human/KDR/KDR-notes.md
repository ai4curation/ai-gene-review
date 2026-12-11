# KDR review notes

## Search scope

No provider deep-research file exists for this gene, so the literature work was done directly:

- Read the UniProt record (P35968) FUNCTION, SUBCELLULAR LOCATION and FT lines, and the PANTHER/PAINT tree extract (`KDR-phylo.yaml`).
- Read the cached abstracts (and full text where cached) of every PMID in the GOA file, fetching missing ones with `just fetch-pmid` (PMID:9837777, 12820653, 20080685 among them).
- Extra sources: PMID:31604823 (Dutton et al. 2019, found by a PubMed search for gremlin and VEGFR2 activation), PMID:25985275 (the SEMA3E/plexin D1 paper behind the mouse coreceptor IGI).
- QuickGO: checked the mouse Kdr (P35918) annotations behind the Ensembl projections (GO:0015026 and GO:0071526/GO:0043524 from PMID:25985275 IGI with PLXND1; GO:0019955 from PMID:20660291 IPI with gremlin; GO:0030513 from PMID:20406889, not cached; developmental terms from PMID:7596435 Flk-1 knockout), and the ancestry of GO:0036324 and GO:0035924.
- InterPro API: IPR009136 is the VEGFR2-specific family, so the ARBA/InterPro GO:0048010 row is refined to GO:0036324.
- Compared with the merged NRP1, NRP2, FLT1 and FLT4 reviews for consistency.

## Key findings

- KDR is the signal-transducing VEGF receptor: high-affinity VEGF binding [PMID:1417831 "allows for saturable 125I-VEGF binding with high affinity (KD = 75 pM)"], autophosphorylation [PMID:10037737], Tyr-1175-dependent endothelial proliferation [PMID:11387210]. All seven GO:0005021 rows are accepted. Consistent with the NRP1/NRP2 reviews: KDR is the transducer, NRP1 the co-receptor; KDR-NRP1 protein-binding rows are removed under the protein-binding policy, as on the NRP1 side.
- Gremlin as a VEGFR2 agonist is contested: [PMID:20660291 "we demonstrate that gremlin binds VEGF receptor-2 (VEGFR2)"] versus [PMID:31604823 "we did not observe GREM1 activation of VEGFR2 in any of the cell lines reported by the above-mentioned studies"]. The projected cytokine binding row is marked as an over-annotation and the gremlin-paper identical-protein-binding row left undecided.
- The projected coreceptor activity (and two neuronal process rows) rest on a mouse IGI with PLXND1 from a Kallmann syndrome paper whose abstract does not mention KDR; full text not available, so UNDECIDED.
- Experimental GO:0048010 rows isolate KDR (mutants, knockdown, miRNA targeting of VEGFR2), so they are refined to GO:0036324, as the FLT1 review did with GO:0036323.
- VEGF-A/VEGF-C protein-binding rows are refined to VEGF binding (GO:0038085); identical-protein-binding rows describing ligand-induced dimerization are refined to protein homodimerization activity.
- IBA rows: KDR is a self-seed or the seeds are one-to-one orthologs for all rows; endothelial cell differentiation IBA rests on the mouse ortholog alone; no PAINT losses; none challenged.
