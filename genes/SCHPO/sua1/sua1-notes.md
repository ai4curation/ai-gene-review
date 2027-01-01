# sua1 (SPBC27.08c, UniProt P78937) notes

Naming: PomBase `sua1` (synonyms asp1, met3) is the ortholog of S. cerevisiae MET3
(ATP sulfurylase). UniProt entry name MET3_SCHPO. Do not confuse with pombe numbering of
other met genes.

## Evidence journal

- Activity: ATP sulfurylase, sulfate + ATP -> APS + PPi (EC 2.7.7.4, RHEA:18133)
  [source: file:SCHPO/sua1/sua1-uniprot.txt "FUNCTION: Catalyzes the first intracellular reaction of sulfate"]
  (HAMAP rule MF_03106; homohexamer, dimer of trimers by rule).
- Genetics: selenate-resistant mutants of one complementation group are low in sulfate
  uptake and ATP sulfurylase activity and cannot use sulfate
  [source: PMID:14723223 "They were low in sulphate uptake activity and in ATP sulphurylase activity."].
- Cloning by complementation restored sulfate assimilation and ATP sulfurylase levels
  [source: PMID:18388974 "The open reading frame encoding the ATP sulphurylase enzyme was found to be responsible for the restoration of sulphate assimilation."]; sua1 also complements
  S. cerevisiae met3 [source: PMID:18388974 "The cloned sua1 gene also complemented the met3 (ATP sulphurylase deficient) mutation in Saccharomyces cerevisiae."].
- Localization: cytosol in the ORFeome YFP screen (PMID:16823372, HDA), cytoplasm by HAMAP.
- PomBase GO-CAM gomodel:66a3e0bb00001342 activity 66a3e0bb00001368: sua1 enables
  GO:0004781, occurs in cytosol, part_of GO:0000103 sulfate assimilation.
- Module: aps_dependent_assimilatory_sulfate_reduction, step 1 (homo-oligomeric Sat/Met3
  variant). S. cerevisiae ortholog MET3 core function = GO:0004781 in cytoplasm, part of
  sulfate assimilation; this review is consistent with it.

## Observations
- GO:0070814 hydrogen sulfide biosynthetic process (UniPathway UPA00140) is an upstream
  framing; kept non-core, as for MET3.
- The GOA IMP rows for GO:0004781 rest on mutant enzyme-activity measurements
  (PMID:14723223) and complementation (PMID:18388974); no purified-enzyme kinetics for the
  pombe protein are known to me.


## 2026-10-26 complete fungal-member reassessment

Reassessed all 10 existing rows, core functions, biological summary and references under the current review and annotation-reviewer guidance. Original term, evidence, reference, qualifier and supporting-entity payloads are preserved; no annotation row was added in this session. Correct claims are assessed holistically across evidence codes. Generic protein-binding removals implement the uninformative-binding policy and do not deny the measured association or transfer a partner's activity.

PMID:18388974 native complementation and yeast met3 complementation support ATP sulfurylase activity. PMID:14723223 establishes cysteine auxotrophy and rescue by sulfite, thiosulfate, cysteine or glutathione but not methionine, reflecting the different sulfur-amino-acid physiology from budding yeast. The description does not transfer the budding-yeast reverse-transsulfurylation phenotype indiscriminately. Native oligomer stoichiometry is unresolved; the kinase-like domain is an ortholog-based architectural inference and does not confer the separate met14 reaction. Broad sulfur-compound metabolism is refined to sulfate assimilation while preserving upstream participation in the multistep sulfide biosynthetic process.

Research provenance: the existing real research reports and curated primary/publication caches were read. The requested normal Falcon run with perplexity-lite fallback was attempted in parallel with publication caching; Falcon returned HTTP 403 and the fallback returned HTTP 401 insufficient quota. No provider report was fabricated. `just fetch-gene-pmids SCHPO sua1` completed successfully. Manual primary-source assessment and source-access limits are documented above and in the review; abstract-only evidence was not used to overturn experimental assertions as wrong-gene errors. Run logs are under `.cache/module-audit-logs/fungal-SCHPO-sua1-*.log`.
