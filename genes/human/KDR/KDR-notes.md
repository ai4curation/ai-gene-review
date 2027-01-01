# KDR review notes

## Search scope

No provider deep-research file exists for this gene, so the literature work was done directly:

- Read the UniProt record (P35968) FUNCTION, SUBCELLULAR LOCATION and FT lines, and the PANTHER/PAINT tree extract (`KDR-phylo.yaml`).
- Read the cached abstracts (and full text where cached) of every PMID in the GOA file, fetching missing ones with `just fetch-pmid` (PMID:9837777, 12820653, 20080685 among them).
- Extra sources: PMID:31604823 (Dutton et al. 2019, found by a PubMed search for gremlin and VEGFR2 activation), PMID:25985275 (the SEMA3E/plexin D1 paper behind the mouse coreceptor IGI).
- QuickGO: checked the mouse Kdr (P35918) annotations behind the Ensembl projections (GO:0015026 and GO:0071526/GO:0043524 from PMID:25985275 IGI with PLXND1; GO:0019955 from PMID:20660291 IPI with gremlin; GO:0030513 from PMID:20406889, a DFLAT IDA, cached abstract read; developmental terms from PMID:7596435 Flk-1 knockout), and the ancestry of GO:0036324 and GO:0035924.
- InterPro API: IPR009136 is the VEGFR2-specific family, so the ARBA/InterPro GO:0048010 row is refined to GO:0036324.
- Compared with the merged NRP1, NRP2, FLT1 and FLT4 reviews for consistency.

## Key findings

- KDR is the signal-transducing VEGF receptor: high-affinity VEGF binding [source: PMID:1417831 "allows for saturable 125I-VEGF binding with high affinity (KD = 75 pM)"], autophosphorylation [PMID:10037737], Tyr-1175-dependent endothelial proliferation [PMID:11387210]. All seven GO:0005021 rows are accepted. Consistent with the NRP1/NRP2 reviews: KDR is the transducer, NRP1 the co-receptor; KDR-NRP1 protein-binding rows are removed under the protein-binding policy, as on the NRP1 side.
- Gremlin as a VEGFR2 agonist is contested: [source: PMID:20660291 "we demonstrate that gremlin binds VEGF receptor-2 (VEGFR2)"] versus [source: PMID:31604823 "we did not observe GREM1 activation of VEGFR2 in any of the cell lines reported by the above-mentioned studies"]. The projected cytokine binding row is marked as an over-annotation and the gremlin-paper identical-protein-binding row left undecided.
- The projected coreceptor activity (and two neuronal process rows) rest on a mouse IGI with PLXND1 from a Kallmann syndrome paper whose abstract does not mention KDR; full text not available, so UNDECIDED.
- Experimental GO:0048010 rows isolate KDR (mutants, knockdown, miRNA targeting of VEGFR2), so they are refined to GO:0036324, as the FLT1 review did with GO:0036323.
- VEGF-A/VEGF-C protein-binding rows are refined to VEGF binding (GO:0038085); identical-protein-binding rows describing ligand-induced dimerization are refined to protein homodimerization activity.
- IBA rows: KDR is a self-seed or the seeds are one-to-one orthologs for all rows; endothelial cell differentiation IBA rests on the mouse ortholog alone; no PAINT losses; none challenged.

## Follow-up (review round 1)

- Ontology check of the two VEGF pathway axes, in QuickGO (`/ontology/go/terms/<id>/ancestors?relations=is_a,part_of`, and `/descendants`): GO:0036324 (VEGFR-2 signalling) has GO:0048010 (VEGF receptor signalling) as an ancestor, but not GO:0038084 (VEGF signalling). GO:0038084 sits under GO:0071363 cellular response to growth factor stimulus and GO:0035924 cellular response to VEGF stimulus; GO:0048010 does not. Neither is an ancestor of the other. The descendants of GO:0038084 are the VEGF-activated PDGF receptor pathways (GO:0038086, GO:0038087, GO:0038088, GO:0038090, GO:0038091), the VEGF-activated neuropilin pathway GO:0038190, and two regulation terms (GO:0038089 migration, GO:0038033 endothelial chemotaxis); there is no VEGF-activated VEGFR-2 signalling term. So GO:0038084 is the ligand axis and GO:0048010/GO:0036324 the receptor axis. The four GO:0038084 rows are ACCEPTed because the term is as precise as its axis allows, while the GO:0048010 rows are refined to GO:0036324; each GO:0038084 reason now says so, and the IDA/IMP rows quote their own papers.
- GO:0030513 positive regulation of BMP signalling: PMID:20406889 is cached (abstract). It shows the reverse relationship [source: PMID:20406889 "BMP-9, as well as BMP-4 and BMP-6, also induced the proliferation of in-vitro-cultured mouse embryonic-stem-cell-derived endothelial cells (MESECs) by inducing the expression of vascular endothelial growth factor receptor 2 and Tie2"]: BMP signalling acts upstream of Kdr expression. The projected row stays MARK_AS_OVER_ANNOTATED, now resting on the paper itself.
- GO:0019838 growth factor binding IPI from PMID:10022831: the cached abstract has no binding measurement; it shows VEGF-A165-induced VEGFR-2 phosphorylation. The MODIFY to GO:0038085 rests on the row's partner being VEGF-A; the reason now says what the abstract does and does not show.
