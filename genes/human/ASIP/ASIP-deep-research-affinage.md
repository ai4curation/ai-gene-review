---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASIP
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P42127
self_evaluation_pairwise: tie
faith_pct: 88.88888888888889
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASIP (human)

## Current model (mechanistic narrative)

The retrieved corpus describes two distinct proteins sharing the symbol ASIP, and both are internally coherent within their respective findings. In its cell-polarity context, ASIP is the mammalian PAR-3 homologue: a multi-PDZ scaffold that directly binds atypical PKC isotypes (PKCζ/PKCλ) through an aPKC-binding sequence and colocalizes with aPKC at epithelial tight junctions and at neuroepithelial adherens junctions [PMID:9763423, PMID:12203721]. ASIP/PAR-3 is tethered to tight junctions through direct association with the junctional adhesion molecule JAM, whose extracellular domain is required for correct ASIP recruitment to nascent junctions [PMID:11447115]. Overexpression of ASIP/PAR-3 (but not an aPKC-binding-deficient mutant) promotes tight junction assembly, and phosphorylation of the conserved ASIP-Ser827 site at the apical tip of cell-cell contacts marks junction formation, linking ASIP to epithelial polarity and asymmetric inheritance during cell division [PMID:12045219, PMID:12203721]. Its N-terminal oligomerization (CR1) and PDZ domains drive apical membrane targeting [PMID:16493684]. This scaffold also operates in spermatogenesis, where ASIP/PAR-3 forms an RA175–PAR-3–JAM-C ternary complex required for spermatid adhesion structures [PMID:18055550], and an exon-17b–containing isoform exerts an aPKC-dependent anti-apoptotic, pro-proliferative function [PMID:16091846]. In a wholly separate context, ASIP is the secreted agouti signaling protein, a melanocortin receptor antagonist whose expression level dictates pigmentation: regulatory variants altering ASIP mRNA stability and expression (a 3'-UTR SNP and an intronic SVA retrotransposon insertion) shift pigment output and modulate human skin and hair color [PMID:16704456, PMID:39048794]. A tandem duplication placing ASIP under the ubiquitous ITCH promoter drives ectopic ASIP expression across all germ layers and causes a human early-onset obesity syndrome consistent with melanocortin antagonism [PMID:36536132]. ASIP is a direct proteolytic substrate of Corin [PMID:37162877], and avian ASIP secretion is limited by N-glycosylation-dependent ER retention and proteasomal degradation [PMID:41177259]. Additional roles in bovine oocyte developmental competence via melanocortin receptor signaling [PMID:38815807] and in mammary lipid metabolism [PMID:35681853] have been reported.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005576 extracellular region, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1500931 Cell-Cell communication, R-HSA-162582 Signal Transduction
- **partners:** PRKCZ, PRKCI, JAM, PARD6, IGSF4A, JAM-C, CORIN
- **complexes:** ASIP/PAR-3–aPKC–PAR-6 polarity complex, RA175–PAR-3–JAM-C ternary complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | ASIP (mammalian PAR-3 homologue) directly associates with atypical PKC isotypes (PKCζ and PKCλ) and colocalizes with PKCλ at the tight junction/cell junctional complex in epithelial MDCKII cells and rat intestinal epithelia; immunoelectron microscopy confirmed ASIP localizes to tight junctions. ASIP and C. elegans PAR-3 share three PDZ domains and both bind aPKCs, establishing an evolutionarily conserved aPKC–ASIP/PAR-3 complex at sites of epithelial polarity. | PMID:9763423 | The Journal of cell biology |
| 2001 | High | ASIP/PAR-3 directly associates with junctional adhesion molecule (JAM) in vitro (pulldown) and in vivo (Co-IP); no binding was observed with claudin-1, -4, or -5. Overexpression of truncated JAM lacking the extracellular domain disrupted ASIP/PAR-3 localization at intercellular junctions and delayed its recruitment to newly forming junctions, indicating JAM tethers the ASIP/PAR-3–aPKC complex to tight junctions. | PMID:11447115 | The EMBO journal |
| 2002 | High | Overexpression of ASIP/PAR-3, but not a deletion mutant lacking the aPKC-binding sequence, promotes tight junction formation in MDCK cells as measured by transepithelial electrical resistance and occludin insolubilization. The conserved aPKC-phosphorylation site ASIP-Ser827 is phosphorylated at the apical tip of cell–cell contacts during initial tight junction formation, and ASIP/PAR-3 concentrates at the apical edge of tight junctions (distinct from ZO-1 distribution along tight junctions). | PMID:12045219 | Journal of cell science |
| 2002 | Medium | In developing mouse neuroepithelium, ASIP localizes to adherens junctions (co-distributing with β-catenin and afadin) rather than tight junctions, and co-localizes there with mPAR-6 and aPKC. In dividing preneural cells at the ventricular surface, ASIP is restricted to the apical adherens junction regardless of division axis, so only the apical daughter cell inherits ASIP during perpendicular divisions. | PMID:12203721 | Developmental dynamics |
| 2000 | Medium | In Xenopus laevis, XASIP and XaPKC form a protein complex and colocalize at cell–cell contacts in epithelial cells. Upon hormonal (progesterone) stimulation of immature oocytes, XaPKC redistributes to the animal hemisphere 2–3 hours after germinal vesicle breakdown, and this redistribution requires aPKC kinase activity, establishing that meiotic maturation induces animal-vegetal asymmetric distribution of the aPKC–ASIP complex. | PMID:11060229 | Development (Cambridge, England) |
| 2006 | Medium | The N-terminal conserved oligomerization domain CR1 and the PDZ domains of ASIP/PAR-3 are required for its apical membrane localization in zebrafish neuroepithelial cells; the C-terminal portion also contributes to proper localization. Apical localization signals in ASIP/PAR-3 can override the basolateral localization signal of Numb in a Numb:PAR-3 fusion protein. | PMID:16493684 | Developmental dynamics |
| 2005 | Medium | The ASIP isoform containing exon 17b (hASIP-sa) promotes cell cycle progression (S-phase accumulation) and can block Fas/FasL-mediated apoptosis in BEL-7404 hepatoma cells, while the isoform lacking exon 17b (hASIP-sb) accelerates Fas/FasL-induced apoptosis (sub-G1 accumulation, PARP cleavage, caspase-8 degradation). Inhibition of aPKC enhances Fas/FasL-mediated apoptosis in hASIP-sa-overexpressing cells, indicating that the aPKC-binding exon 17b sequence mediates the anti-apoptotic function. | PMID:16091846 | Cellular and molecular life sciences |
| 2001 | Medium | Human ASIP (hASIP) is encoded by a single-copy gene on chromosome 10p11.2 with at least 26 exons. Multiple splice variants were identified including exon 17b-deleted isoforms that are expressed ubiquitously in normal tissues but are down-regulated in 52.6% (10/19) of hepatocellular carcinoma specimens compared with matched non-tumorous liver tissue. The aPKC phosphorylation site lies within exon 17b. | PMID:11642408 | Cell research |
| 2007 | Medium | PAR-3/ASIP is a binding partner of the cytoplasmic domain of RA175 (IGSF4a/SynCAM) in testis and forms a ternary complex with RA175 and JAM-C in elongating spermatids. In Ra175-deficient mice, PAR-3 is absent from the elongating spermatid (steps 9–12), JAM-C is absent or mislocalized, and the animals develop oligo-astheno-teratozoospermia, establishing that the RA175–PAR-3–JAM-C ternary complex is required for spermatid adhesion structures. | PMID:18055550 | The American journal of pathology |
| 2006 | Medium | A 3'-UTR SNP (g.8818A>G) in ASIP is functionally associated with decreased ASIP mRNA levels: quantitative real-time PCR in melanocytes showed the mean ASIP mRNA ratio of AA genotype to AG genotype was ~12-fold (p<0.05), indicating the G allele causes mRNA instability/degradation and thus reduced pheomelanin production. | PMID:16704456 | Pigment cell research |
| 2022 | High | A heterozygous tandem duplication at the ASIP locus places ASIP under control of the ubiquitously active ITCH E3 ubiquitin ligase promoter, driving ectopic ASIP expression in all germ layers (demonstrated in patient-derived iPSCs and hypothalamic-like neurons). This ectopic, ubiquitous ASIP expression causes a human obesity syndrome (early-onset extreme obesity, overgrowth, red hair, hyperinsulinemia) consistent with ASIP acting as a melanocortin receptor antagonist affecting energy expenditure and adipocyte differentiation. | PMID:36536132 | Nature metabolism |
| 2023 | Medium | ASIP is a direct proteolytic substrate of the Corin enzyme (an atrial natriuretic peptide-converting enzyme). This establishes the molecular basis for the previously observed genetic interaction between Corin loss-of-function and lighter coat pigmentation dependent on a functional Agouti/ASIP locus. | PMID:37162877 | bioRxiv (preprint) |
| 2025 | Medium | Chicken ASIP is N-glycosylated at Asn-42 in the N-terminal domain; this N-glycosylation and the N-terminal domain itself limit secretion efficiency by promoting ER retention and proteasomal degradation. A naturally occurring ASIP-b variant with an additional N-glycan at Asn-47 shows enhanced secretion. Domain-swapping experiments showed the N-terminal domain reduces secretion, and proteasome inhibition increased intracellular ASIP, while endoglycosidase H sensitivity indicated ER retention. | PMID:41177259 | Comparative biochemistry and physiology. Part B |
| 2024 | Medium | ASIP is highly expressed in bovine oocytes and declines with oocyte maturation. ASIP is also detected in granulosa, cumulus, and theca cells from antral follicles. siRNA knockdown of ASIP in zygotes reduced blastocyst development rate by 16%. Melanocortin receptors MC3R and MC4R and the co-receptor attractin are expressed in oocytes and follicular cells, suggesting ASIP may signal through these receptors in the ovary. Cortisol treatment during in vitro maturation significantly increased oocyte ASIP levels. | PMID:38815807 | Cells & development |
| 2022 | Medium | CRISPR/Cas9 knockout of ASIP in bovine mammary epithelial cells (bMECs) significantly increased intracellular triglyceride content and altered fatty acid composition (increased saturated and polyunsaturated fatty acids, decreased monounsaturated fatty acids). Transcriptome sequencing of ASIP-knockout bMECs showed differential expression of lipid metabolism genes (PPARγ, FASN, SCD reduced; FABP4, ELOVL6, ACSL1, HACD4 upregulated), indicating ASIP regulates lipid metabolism in mammary cells. | PMID:35681853 | Animals |
| 2024 | Medium | An SVA retrotransposon insertion polymorphism in an early intron of ASIP is associated with 2.2-fold increased ASIP expression in skin and with lighter skin pigmentation in European populations. A prior human-specific non-polymorphic SVA insertion 3.9 kb upstream appears to have caused ASIP hypofunction through nonproductive splicing; the polymorphic SVA insertion largely eliminates this effect, restoring ASIP expression. | PMID:39048794 | Nature genetics |

## Citations

- PMID:11060229
- PMID:11447115
- PMID:11642408
- PMID:12045219
- PMID:12203721
- PMID:16091846
- PMID:16493684
- PMID:16704456
- PMID:18055550
- PMID:35681853
- PMID:36536132
- PMID:37162877
- PMID:38815807
- PMID:39048794
- PMID:41177259
- PMID:9763423
