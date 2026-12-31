# Top3beta review notes

## Literature journal
- DNA cleavage/relaxation by purified fly enzyme: [source: PMID:12023976 "a purified preparation of topo IIIbeta is able to convert a hypernegatively supercoiled substrate into primarily nicked, but also linear, DNA"]; active site [source: PMID:12023976 "they are not observed with a Y332F active site mutant"].
- RNA topoisomerase: [source: PMID:27582462 "Top3β is capable of converting two such single-stranded RNA circles into a double-stranded RNA circle, and this strand-annealing activity is enhanced by TDRD3."]
- Heterochromatin: [source: PMID:30470739 "Notably, Top3β mutants defective in either RNA binding or catalytic activity are deficient in promoting HP1 recruitment and silencing of transposable elements."]
- Neuronal mRNA expression: [source: PMID:23912945 "Immunostaining revealed that ptk2/FAK expression was reduced in NMJs of dTop3β and dFmr1 mutant flies"]

## Curation decisions
- Core: RNA topoisomerase in siRNA-mediated heterochromatin formation; type IA DNA topoisomerase; Top3beta-TDRD3 complex.
- DNA repair / recombination (IBA) and positive regulation of translation (IMP) kept as non-core.
- Deep research (falcon) failed initially (rate limit); retried in background.

## Falcon deep research (added after the initial review)
- The background deep-research retry succeeded (`Top3beta-deep-research-falcon.md`). It agrees with the curated core functions: a dual DNA/RNA type IA topoisomerase [source: file:DROME/Top3beta/Top3beta-deep-research-falcon.md "Fly Top3β is a **dual DNA/RNA type-IA topoisomerase**."], with roles in selected long mRNAs and RNA-guided silencing [source: file:DROME/Top3beta/Top3beta-deep-research-falcon.md "Its best-supported cellular roles are regulation of selected long mRNAs and participation in RNA-guided transposon silencing"].
- New fly evidence not yet in GOA: a germline piRNA-pathway role (Lee et al. 2025, Cell Reports) and covalent-capture RNA targets plus mRNA localization defects in embryos (Teimuri and Suter 2025, PLOS ONE). The report itself flags that the piRNA mechanism is inferred [source: file:DROME/Top3beta/Top3beta-deep-research-falcon.md "The proposal that it resolves entangled transposon RNA during processing remains a mechanistic inference."]. These papers are not cached here, so no NEW annotation was proposed; they are candidates for future curation.
- No annotation decision was changed; DNA repair/recombination IBA rows stay non-core, consistent with the report's emphasis on RNA-centred roles.
