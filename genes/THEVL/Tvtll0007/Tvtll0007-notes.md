# Tvtll0007 cellulose comparative audit notes

## Shared source and scope audit (2026-11-05)

Applied annotation-reviewer and core-function-synthesizer guidance. The normal `fetch-gene` command seeded these reviews before curation. Symbol-only attempts failed with UniProt HTTP 429/timeouts; the normal retry used the independently resolved `--uniprot-id`. Pristine documents, every original non-review annotation field and raw SHA256 hashes are saved in `.cache/module-audit-logs/cellulose-20261105/cyanobacteria-baseline.json`. Raw files have not been refreshed after successful seeding.

Default Falcon was attempted through the standard gene recipe for each target and failed with HTTP 403 authentication error. Genuine logs are in `.cache/module-audit-logs/cellulose-20261105/`. These are manual notes; no provider report was fabricated.

The 2011 primary paper is PMID:21498404, DOI:10.1093/pcp/pcr047. A normal fetch supplies an abstract-only publication cache. The publisher abstract and indexed primary-paper text were examined; direct HTML/PDF downloads returned 403. The paper explicitly deposits Tvtll0007 as AB571479, encoding BAJ61012.1, which is the current E5RST0 protein. [source: PMID:21498404 "three candidate genes for cellulose synthase (Tvtll0007, Tvtlr1795 and Tvtlr1930-33) were cloned from T. vulcanus."]

The 2018 primary paper is PMID:29688612, DOI:10.1111/mmi.13977. The full publisher article was readable at https://onlinelibrary.wiley.com/doi/full/10.1111/mmi.13977 via web browsing, although the normal publication fetch remains abstract-only and direct publisher HTML/PDF and supplement retrieval returned 403. Quotes in review support blocks therefore use the genuinely cached abstract or independent source records; uncached full-text findings below are paraphrased with the publisher URL. No full text was manually manufactured in the publications cache.

The 2018 authors explicitly identify RKN as NIES-2134 and use BP-1 locus names for RKN orthologs (Figure 4 caption). Their native perturbations concern RKN. The one purified recombinant enzyme described is diguanylate cyclase Tlr1210 (cloned from T. elongatus genomic DNA), not XcsB, XcsC or TolC. They establish native necessity and overexpression phenotypes for the cellulose-associated genes and propose an XcsA-XcsB-TolC arrangement from architecture and homology models. Direct assembly and cellulose passage through TolC are not established; XcsC's GH10 endoglucanase chemistry is explicitly a proposal. Neither the term HlyD-like nor a knockout phenotype establishes a particular exported substrate. [source: PMID:29688612 "we propose that the cyanobacterial extracellular cellulose production is due to a novel variant of the bacterial tripartite secretion system."]

Exact strain distinction is consequential: the indexed 2011 discussion reports deficient induced cellulose/aggregation in BP-1 and an A654T synthase difference relative to RKN, while leaving causality unresolved versus other signaling/regulatory differences. This is not a loss-of-function conclusion about the accessory proteins. BP-1 homologs are comparative references, not demonstrated positive copies of the native RKN machinery.

Identity search: UniProt RKN query resolved E5RST0/Tvtll0007, E5RST1/Tvtlr1795 and E5RST2/Tvtlr1930-33 under Thermostichus vulcanus RKN, taxon1048443. Queries under the historical name Thermosynechococcus vulcanus missed these because the genus is now Thermostichus. The NIES-2134 genome is AP018202.2, now Thermostichus vulcanus NIES-2134, taxon2005468 (NCBI and KEGG tvn); current UniProt queries for that exact taxon returned no proteome entries. A different strain, Rupite, has A0ABT0 accessions that must not be substituted. No exact RKN XcsB/XcsC UniProt identity or cloned sequence was verified, so the BP-1 reference proteins are explicitly retained as homologs rather than silently renamed as RKN.

Primary identity endpoints: https://rest.uniprot.org/uniprotkb/E5RST0; https://rest.uniprot.org/uniprotkb/Q8DKF6; https://rest.uniprot.org/uniprotkb/Q8DHP3; https://www.ncbi.nlm.nih.gov/nuccore/AP018202; https://www.kegg.jp/kegg-bin/show_organism?org=tvn. The 2011 primary accession declaration is indexed at https://academic.oup.com/pcp/article-pdf/52/6/957/17910502/pcr047.pdf.

No matching accession was found in gocams/index.tsv. No generic binding, biofilm, stress-response or cell-aggregation BP was newly proposed. No PANTHER identifier was invented or a plausible family label substituted for its official name.

## Target assessment

E5RST0 is the authentic RKN clone: AB571479 → BAJ61012.1 → E5RST0, 736 aa, taxon1048443. Q8DMV4/tll0007 is the separate BP-1 reference and is not used as the assay protein. The top-level taxon stays exactly as the deterministic seed records it.

Four original rows were reviewed. Plasma membrane and PilZ-associated cyclic-di-GMP binding are accepted as architecture-backed inferences, not direct localization/binding assays. Generic membrane is refined to plasma membrane. Hexosyltransferase is refined to GO:0016760 cellulose synthase (UDP-forming) activity, combining native cellulose output and gene-disruption specificity with GT2/PTHR43867:SF2 catalytic classification. The donor-specific biochemical reaction is inferred from the family; the paper does not report purified E5RST0 donor-specificity kinetics.

One NEW IMP row proposes GO:0030244 cellulose biosynthetic process. Participation is catalytic polymerization, not simply necessity for aggregation or use as a substrate. The parental process describes cellulose formation. QuickGO comparator check on 2026-11-05 found E. coli BcsA P37653 with GO:0030244 IBA and its GO:0090540 descendant by IMP; Pseudomonas BcsA Q88JL4 had no matching BP rows. This supports the annotation convention for synthase catalysts without treating an absence as evidence of oversight. No existing/proposed BP ancestor or descendant is duplicated.

QuickGO verified GO:0016760 and GO:0030244 definitions and active status. The similarly numbered GO:0004107 is chorismate synthase and was not used. Official PANTHER name for PTHR43867:SF2 was read from panther.obo and agrees with the frozen sequence's family cross-reference.

## PR2143 round17: bacterial process specificity

The RKN genetic and product evidence supports bacterial cellulose formation. Refine the authored process/core and correct the previous biofilm-specific description: GO:0090540 supplies bacterial context. Preserve RKN induction conditions and its distinction from BP1 comparator proteins.

QuickGO definitions checked on 2026-11-06 establish GO:0090540 as an is_a subtype of GO:0030244 with bacterial context. The parent and child share the cellulose chemistry criteria. Native output, intact-cell synthesis, crystallinity and fibrils are independent evidence questions, not extra requirements introduced by the bacterial subtype.

Original source/provider bytes and machine payloads are preserved. Supporting sources and target-specific limits are recorded in the reviewed annotation; no new annotation row is introduced in this follow-up.
