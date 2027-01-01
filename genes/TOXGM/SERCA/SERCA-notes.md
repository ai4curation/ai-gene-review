# SERCA notes

## 2026-12-12 initial review

- `just fetch-gene TOXGM A0A125YIC2 --alias SERCA` seeded 9 GOA rows, all electronic: InterPro, UniProtKB-EC/Rhea, UniProtKB-SubCell, ARBA and inter-ontology inference. There were no IBA rows, so no PAINT tree or PAINT-loss review was needed.
- `just fetch-gene-pmids TOXGM SERCA` found no PMID references in the seeded GO_REF-only review. I manually cached PMID:40329047 from the UniProt record with `just fetch-pmid PMID:40329047`; the PMC full text is now available.
- `just deep-research-falcon TOXGM SERCA --fallback perplexity-lite` failed because the installed `deep-research-client` exposed only `claude_code`, so both `falcon` and the `perplexity-lite` fallback were unavailable. I left provider research files absent rather than hand-writing one.

## Functional synthesis

The reviewed Swiss-Prot record and Cruz-Miron et al. 2025 converge on the same core function: TgSERCA is a multi-pass P-type ATPase in the endoplasmic reticulum membrane that pumps calcium into the ER store. The paper tagged the endogenous locus with mAID-3HA, localized the fusion protein to the perinuclear ER by Der1-GFP colocalization, and showed that auxin treatment rapidly removes the protein. Conditional depletion caused a GCaMP6s phenotype after A23187 discharge: cytosolic calcium remained high, indicating failure to refill calcium into the ER [source: PMID:40329047 "Quantification of GCaMP6s revealed elevated calcium in the ionophore-treated SERCA-depleted parasites (Fig. 3d), indicating impaired refill of calcium into the ER."].

The lytic-cycle defects in SERCA-depleted parasites are severe: no plaque formation, poor endodyogeny, reduced invasion, reduced natural egress, loss of gliding motility and impaired MIC2/MIC4 secretion. I did not add GO annotations for invasion, motility, egress, replication or microneme secretion because the paper supports those as downstream calcium-signaling phenotypes rather than processes directly executed by the ER pump. The direct process row to add is `GO:0032469` endoplasmic reticulum calcium ion homeostasis.

## Existing GOA row decisions

- `GO:0005388` P-type calcium transporter activity and `GO:0070588` calcium ion transmembrane transport are kept as core statements. The Toxoplasma paper has direct calcium-refill evidence, while the exact Ca(2+)/ATP reaction is Swiss-Prot homology curation from a characterized animal SERCA.
- `GO:0005524` ATP binding and `GO:0016887` ATP hydrolysis activity are retained as non-core subactivities because they are steps of the ATP-dependent calcium pump cycle rather than independent molecular functions.
- `GO:0005789` endoplasmic reticulum membrane is accepted because endogenous TgSERCA-mAID-3HA colocalized with Der1-GFP.
- `GO:0000166` nucleotide binding is too general beside ATP binding and P-type calcium transport.
- `GO:0005737` cytoplasm, `GO:0012505` endomembrane system and `GO:0016020` membrane are too general beside the accepted ER membrane row.

## Open questions

Cruz-Miron et al. did not purify TgSERCA and assay ATP-dependent calcium uptake in a defined membrane. The key follow-up is to reconstitute TgSERCA into liposomes matching parental and PtdThr-null/PtdSer-enriched ER lipid mixtures to test whether phosphatidylthreonine directly improves pump turnover, coupling or calcium capture.
