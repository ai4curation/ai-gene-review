# TUA3 notes

- The GOA file is header-only, so there are no existing GOA annotations to review or convert into NEW rows.
- UniProt identifies TUA3 as an alpha-tubulin chain and describes tubulin as the major constituent of microtubules composed of alpha/beta heterodimers [file:MISSI/TUA3/TUA3-uniprot.txt "Tubulin is the major constituent of microtubules"] [file:MISSI/TUA3/TUA3-uniprot.txt "SUBUNIT: Dimer of alpha and beta chains"].
- Core curation uses structural constituent of cytoskeleton, microtubule-based process, and microtubule location [file:MISSI/TUA3/TUA3-uniprot.txt "GO; GO:0005200; F:structural constituent of cytoskeleton"] [file:MISSI/TUA3/TUA3-uniprot.txt "GO; GO:0007017; P:microtubule-based process"] [file:MISSI/TUA3/TUA3-uniprot.txt "GO; GO:0005874; C:microtubule"].
- I included GTP binding/GTPase support in the review description and supporting evidence [file:MISSI/TUA3/TUA3-uniprot.txt "GO; GO:0005525; F:GTP binding"] [file:MISSI/TUA3/TUA3-uniprot.txt "GTPase activity of alpha-tubulin"]. I did not make generic hydrolase activity or metal ion binding core functions; the main curated role is the structural microtubule subunit.

## 2026-12-22 re-review

- **Why GOA is empty.** The empty GOA file is correct. UniProt has deleted Q70Z31 (UniProt REST: `inactiveReasonType: DELETED`, `deletedReason: Not part of a reference proteome`), and QuickGO returns 0 rows for Q70Z31, Q70ZL7, Q70Z31, Q70Z32 and Q70Z33. As a positive control the same query returns 6 rows for Q70ZL8 and 765 rows for taxon 62337. The six electronic GO lines in the committed UniProt file (entry of 28-JAN-2026) date from before the deletion.
- No `NEW` rows are proposed: there is no live UniProt entry for GOA to attach them to. The function is recorded in `core_functions`.
- **Not four paralogs.** The four TUA records come from different plants and taxa (AJ437640 here is Miscanthus transmorrisonensis (filed under M. sinensis) from Taiwan). The paper behind them reports one group homologous to the maize tua5 locus with "a likely allelic relationship between the Miscanthus clusters" [PMID:21659104]. The earlier review asked how these "paralogs" are specialised; that question had no basis and was replaced.
- The paper cited in the UniProt record as "Molecular cloning and evolutionary analysis of Miscanthus alpha-tubulin genes" is PMID:21659104, published under a different title (same journal, volume and pages).
- **Alpha versus beta GTPase.** UniProt's text credits alpha-tubulin with the GTPase activity. The GTP that is hydrolysed sits on beta-tubulin; alpha-tubulin contributes the catalytic glutamate (E254 in human, conserved here) across the interface between heterodimers [PMID:34996871]. The review therefore uses `contributes_to` GTPase activity.
- The earlier core function quoted the record's own `DR GO` lines in these notes and the InterPro line in the review; the GO lines restate annotations and are no longer relied on.
- No deep-research report exists for this gene. A PubMed search for Miscanthus tubulin (author Chiang TY) returned only PMID:21659104, and Europe PMC title searches found no functional study.
- **Splice error in the source record.** The 438-residue entry lacks 12 residues because the submitted CDS of AJ437640 ends the last intron 36 nt too late. See `TUA3-bioinformatics/RESULTS.md`; recorded as a `gene_model_issues` entry.
