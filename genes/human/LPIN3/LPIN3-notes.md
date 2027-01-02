# LPIN3 literature notes

## Search and provenance

The project deep-research provider was intentionally not run for this phase, as permitted. I searched PubMed directly for `LPIN3` and `lipin-3`, then fetched selected primary records with the project's `ai-gene-review fetch-pmid` command. Claims below are bounded to the organism, paralog, and assay named in the quoted source. UniProt statements are treated as database-record context, not as independent experimental proof.

## Direct catalytic evidence

- The foundational direct evidence is recombinant lipin-3 PAP1 activity: [source: PMID:17158099 "Consistent with this possibility, recombinant lipin-2 and lipin-3 possess PAP1 activity."] The same abstract states the shared biochemical conditions: [source: PMID:17158099 "Each of the three lipin family members showed Mg2+-dependent activity that was specific for phosphatidate under the conditions employed."] This supports LPIN3 as a magnesium-dependent phosphatidate phosphatase that produces diacylglycerol, while the phrase "under the conditions employed" limits claims of absolute substrate exclusivity.
- A later direct biochemical comparison found that lipin-3 differs from lipin-1 in phosphoregulation: [source: PMID:28982975 "In the present study, we show that phosphorylation does not affect the catalytic activity of lipin 3 or its ability to associate with PA in vitro"] and [source: PMID:28982975 "We show that the different PBDs of lipins 1 and 3 are responsible for the presence of phosphoregulation on the former but not the latter enzyme."] These are in-vitro mechanistic results and do not by themselves establish the dominant regulation of endogenous LPIN3 in a particular tissue.

## Human expression and cellular context

- The reviewed UniProt record reports: [source: file:human/LPIN3/LPIN3-uniprot.txt "Significant expression in intestine and other regions of the gastrointestinal tract."] UniProt attributes this to PMID:17158099, whose cached abstract only states that the lipins had distinct tissue-expression patterns; the exact human tissue assay is therefore not independently reconstructable from the abstract-only cache.
- In a human SGBS pre-adipocyte model, depletion of every family member, including LPIN3, altered early gene-expression programs: [source: PMID:27344312 "Depletion of every lipin family member in a human Simpson-Golabi-Behmel syndrome (SGBS) pre-adipocyte cell line, alters expression levels of adipogenic transcription factors and lipid biosynthesis genes in early stages of differentiation."] However, even combined depletion had mild mature TAG effects: [source: PMID:27344312 "Even combinatorial knockdown of lipins shows mild effects on triacylglycerol accumulation in mature adipocytes."] This supports redundancy/compensation rather than a unique LPIN3 adipocyte role.
- The UniProt record states only [source: file:human/LPIN3/LPIN3-uniprot.txt "Nucleus"] with sequence-analysis evidence. Nuclear localization is therefore plausible but not a direct native-human localization result in the literature set reviewed here. Reactome's ER placement is also model context: [source: Reactome:R-HSA-1483203 "At the endoplasmic reticulum (ER) membrane, phosphatidate phosphatase 1-3 (LPIN) dephosphorylates phosphatidic acid (PA) to form diacylglycerol (DAG) (Grimsey et al. 2008, Donkor et al. 2007)."] The cited Grimsey study directly examines lipin 1 and 2, not LPIN3: [source: PMID:18694939 "The two lipins display distinct intracellular localization in HeLa M cells, with a pool of lipin 2 exhibiting a tight membrane association."] Thus an ER catalytic context is reasonable, but stable endogenous LPIN3 ER localization is not directly established by that citation.

## Mouse physiology and species boundaries

- Mouse loss-of-function genetics establishes cooperation, not a human LPIN3-only phenotype: [source: PMID:24634820 "Using lipin single- and double-knockout models we identified a cooperative relationship between lipin-3 and lipin-1 that influences adipogenesis in vitro and adiposity in vivo."] The authors conclude [source: PMID:24634820 "Our findings establish that lipin-1 and lipin-3 cooperate in vivo to determine adipose tissue PAP activity and adiposity, and may have implications in understanding the protection of lipin-1-deficient humans from overt lipodystrophy."]
- Mouse intestine provides another combined-paralog boundary. It expresses lipin 2 and 3 rather than lipin 1 [source: PMID:30507612 "One exception is the small intestine, which is unique in expressing exclusively lipin 2 and lipin 3."], and combined deficiency altered phosphatidate, mTORC1, membrane phospholipids, and chylomicron production [source: PMID:30507612 "Lipin 2/3 deficiency caused phosphatidic acid accumulation and mammalian target of rapamycin complex 1 (mTORC1) activation, which were associated with enhanced protein levels of a key phospholipid biosynthetic enzyme (CTP:phosphocholine cytidylyltransferase α) and altered membrane phospholipid composition."] These experiments do not isolate Lpin3 and should not be transferred unqualified to human LPIN3.
- Regulation is also paralog- and species-specific. In rat and mouse hepatocytes, [source: PMID:18245816 "Lipin-2 and lipin-3 mRNA were not increased by dex/cAMP, indicating that increased PAP1 activity is attributable specifically to enhanced lipin-1 expression."] This argues against transferring lipin-1 glucocorticoid/cAMP regulation to LPIN3.

## Oligomerization, coactivation, and paralog boundaries

- Lipin-1 was shown to hetero-oligomerize with lipin-2/3: [source: PMID:20735359 "In the present study, using various approaches, we revealed that lipin 1 formed stable homo-oligomers with itself and hetero-oligomers with lipin 2/3."] This supports an LPIN1-LPIN3 physical association in the tested systems, not necessarily a stable endogenous human LPIN3 complex in every tissue. The paper's phrase "three mammalian lipin isoforms" refers to family members lipin 1/2/3, not the two alternative splice products of human LPIN3.
- Direct family coactivation experiments reviewed here tested lipin-1 and lipin-2: [source: PMID:19717560 "We also determined that lipin-2 has transcriptional coactivator activity for peroxisome proliferator-activated receptor-response elements similar to lipin-1 and that this activity is not affected by mutating the conserved serine."] LPIN3 contains a conserved LXXIL motif in UniProt, but a motif and paralog transfer are not direct evidence of LPIN3 transcriptional coactivator activity.

## Alternative products and unresolved questions

- UniProt lists two human splice isoforms, Q9BQK8-1 and Q9BQK8-2; isoform 2 carries the sequence change VSP_036885 (a one-residue insertion near residue 186). This is transcript/sequence evidence only. I found no primary functional comparison establishing different catalytic activity, localization, regulation, or tissue roles for these two LPIN3 products.
- Important gaps are direct endogenous human LPIN3 localization, quantitative tissue-specific PAP contribution, whether LPIN3 itself coactivates nuclear receptors, endogenous complex stoichiometry, and functional distinctions between Q9BQK8-1 and Q9BQK8-2.

## 2026-09-20 full-gene IBA re-review

Restored nuclear localization, coactivation and PolII activation; retained fatty-acid catabolism as non-core. Insulin response remains unresolved after examining condition- and species-specific results.

The nuclear annotation is judged by biological location, without treating machine-provided relationship wording as a defect. Conserved LXXIL and ancestral coactivation placement are retained as inference, not relabeled direct evidence. Acute phosphorylation and condition-specific mRNA effects address different parts of insulin biology.

- PMID:17158099: Direct recombinant lipin-3 PAP1 activity with magnesium and phosphatidate specificity under tested conditions.
- PMID:28982975: Full primary paper uses mouse lipin-3: no acute insulin/Torin-dependent phosphorylation, distinct polybasic-domain regulation, not a test excluding all human LPIN3 insulin roles.
- PMID:18245816: Full primary result: insulin alone did not affect mouse Lpin3 mRNA, but suppressed dex-induced transcript increase. Expression responsiveness alone does not establish participation of the product in an insulin-response process.
- PMID:19717560: Coactivation experiments concern lipin-1/2; missing LPIN3 assay is not a demonstrated evolutionary loss.
- PMID:27344312; PMID:24634820; PMID:30507612: Human adipocyte and mouse single/double-knockout evidence supports PAP/glycerolipid functions with compensation and species/paralog limits.

PAINT: {'family': 'PTHR12181', 'nodes': ['PTN000256564', 'PTN000256565', 'PTN000953144'], 'finding': 'Current PAP, nuclear/TAG/FA-catabolism and coactivation/insulin/PolII IBDs persist; no target-specific coactivation loss established.'}

All 12 rows were assessed, including experimental, electronic, negated and old proposed entries. Source annotation fields and row counts remain unchanged. Remaining questions are recorded in `projects/IBA_REVIEW/rereview-2026-09-20/receptor-and-lipid-claims.yaml`; coordinated reports will be assessed critically when available.

## OpenScientist transcription/metabolism follow-up (2026-10-05)

The focused LPIN3 report was incorporated as a caution on the IBA-only regulatory branch rather than as proof of complete loss. It correctly emphasized that transcription coactivation, RNA polymerase II regulation, fatty-acid catabolism and insulin response have no direct LPIN3 assay. GO:0003713 and GO:0045944 were moved from `ACCEPT` to `KEEP_AS_NON_CORE`, and GO:0009062/GO:0032869 retained their non-core or unresolved handling with the report attached. PMID:19753306 was fetched and cited for the direct Liu/Gerace observation that lipin-3 sumoylation was not detected, but that result was not treated as definitive loss of coactivation because it is not itself an LPIN3 coactivation assay.
