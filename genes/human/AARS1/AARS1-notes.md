# AARS1 review notes

## Research provenance

- `just deep-research-falcon human AARS1 --fallback perplexity-lite` was attempted on 2026-08-08. Falcon/Edison returned an HTTP 402 payment-required response, and the configured Perplexity fallback returned an HTTP 401 insufficient-quota response. No provider-authored report was produced.
- `just deep-research-openai human AARS1 --timeout 600` was also attempted. It failed before research began because the configured `o3-deep-research-2025-06-26` model was unavailable (HTTP 404). No partial report was retained or replaced with manually authored provider content.
- The review therefore uses the fetched UniProt and GOA records, live ontology checks, cached Reactome records, and cached primary publications. The claims below are anchored directly to those sources.

## Canonical aminoacylation function

AARS1 is the monomeric human cytosolic alanyl-tRNA synthetase. It recognizes the conserved G3:U70 acceptor-stem determinant and attaches alanine to tRNA(Ala). Recombinant human enzyme expressed in *Pichia* aminoacylated RNA duplexes derived from either bacterial or human tRNA(Ala) acceptor stems, and behaved as a monomer [source: PMID:7654687 "In particular, we show that both the E. coli enzyme and the human enzyme purified from Pichia aminoacylate 9-base pair RNA duplexes whose sequences are based on the acceptor stems of either E. coli or human alanine tRNAs."] [source: PMID:7654687 "This divergence correlates with the expressed human enzyme behaving as a monomer."]. Human disease variants have also been tested with purified recombinant AARS1, directly confirming loss of alanine-charging efficiency for specific recessive alleles [source: PMID:28493438 "The aminoacylation activities of both variants were then tested using 14C-labeled alanine with various concentrations of tRNA."] [source: PMID:28493438 "The results showed that the p.Tyr690Leufs*3 mutation caused a 86% decrease in catalytic efficiency (kcat/Km) (Fig. 1D)."]

## Post-transfer editing and translational fidelity

The editing domain hydrolyzes incorrectly charged tRNA(Ala), preventing serine and related near-cognate amino acids from entering proteins at alanine codons. Direct human assays used Ser-tRNA(Ala) and showed that an editing-domain truncation sharply reduced deacylation and increased serine misacylation [source: PMID:28493438 "An in vitro editing activity assay was carried out using [3H] Ser-tRNAAla as a substrate."] [source: PMID:28493438 "Compared with the wild-type, more than 3-fold higher accumulation of [3H] Ser-tRNAAla was observed in the p.Tyr690Leufs*3 mutant (Fig. 1F), confirming that misacylation resulted from the editing deficiency."]. An independent structural and biochemical study found that the human AlaRS editing system rejects more than 99% of activated azetidine-2-carboxylic acid, illustrating broader substrate-quality control [source: PMID:29273753 "Here we show that although Aze is activated by both human (Hs) AlaRS and Hs ProRS, it is rejected (>99%) by the AlaRS but not the ProRS editing system and therefore almost exclusively misincorporates into Pro positions of proteins."].

This editing is aminoacyl-tRNA quality control, not covalent modification of tRNA nucleotides and not pre-tRNA maturation. Accordingly, the source annotations to `tRNA modification` and `tRNA processing` should be redirected to translational-fidelity metabolism and alanyl-tRNA aminoacylation, respectively.

## Conditional protein lactyltransferase activity

At high intracellular lactate, AARS1 can use lactate and ATP to form lactoyl-AMP and transfer the lactyl group to protein lysines. Purified recombinant AARS1 directly lactylated histones and an H3 peptide in a lactate- and ATP-dependent reaction [source: PMID:38512451 "The results showed that AARS1 was able to directly lactylate histone H3 and H4 in a manner dependent on both lactate and ATP (Figure 1C and Supplemental Figure 1A; supplemental material available online with this article; https://doi.org/10.1172/JCI174587DS1)."] [source: PMID:38512451 "Subsequent mass spectrometry also confirmed that AARS1 was indeed able to directly lactylate the H3 peptide at K18 in the presence of lactate and ATP (Figure 1D)."]. This is a genuine second catalytic activity, but it is conditional and should not displace aminoacylation/editing as the constitutive core.

Lactate promotes KPNA4-dependent AARS1 nuclear import in gastric-cancer models [source: PMID:38512451 "Moreover, lactate promoted the interaction of AARS1 with KPNA4, while deletion of the NLS in AARS1 abolished such interaction (Supplemental Figure 1M), results suggesting that KPNA4 binds to the NLS motif of AARS1 to mediate its nuclear translocation."]. In the nucleus, AARS1 lactylates YAP1 and TEAD1 and increases their transcriptional output. Because the GO Hippo pathway is defined by kinase-cascade phosphorylation that retains or degrades YAP, activation and nuclear retention of YAP-TEAD represents **negative**, not positive, regulation of Hippo signaling. The paper itself describes the downstream output directly [source: PMID:38512451 "Specifically, AARS1 was found to sense intracellular lactate and translocate into the nucleus to lactylate and activate the YAP-TEAD complex; and AARS1 itself was identified as a Hippo target gene that forms a positive-feedback loop with YAP-TEAD to promote gastric cancer (GC) cell proliferation."]. A separate study supports AARS1-dependent TP53 lactylation and inhibition, but that tumor-context output remains non-core.

The breadth of AARS1's contribution to cellular lactylation is context dependent. In untreated proliferating HEK293T cells, depletion of AARS1 or AARS2 did not reduce basal global lysine lactylation [source: PMID:40835008 "To compare the relative contribution of AARS enzymes towards global basal levels of Kla in cells, we used siRNA to knockdown AARS1 and AARS2. However, the knockdown of either enzyme did not alter Kla levels (Fig. S6, B–E), suggesting the AARS pathway is also not required for global lysine lactylation."]. This scopes the activity to high-lactate and substrate-specific settings; it does not negate the direct enzymology.

## Disease-mechanism boundary

AARS1-associated disease cannot be reduced to a single simple loss-of-function mechanism. Recessive neurodevelopmental alleles can reduce protein abundance, aminoacylation, or editing. Dominant neuropathy alleles include both hypoactive and hyperactive charging variants: two tested alleles were loss of function, whereas p.Glu337Lys increased tRNA-charging velocity [source: PMID:30124830 "Yeast complementation assays demonstrated that two mutations (p.Ser627Leu and p.Arg326Trp) represent loss-of-function alleles, while the third (p.Glu337Lys) represents a hypermorphic allele."] [source: PMID:30124830 "Further, aminoacylation assays confirmed that the third mutation (p.Glu337Lys) increases tRNA charging velocity."]. These findings support the centrality of accurately regulated charging/editing but do not justify a disease-process GO annotation as a general molecular function.

## Annotation boundaries

- The membrane HDA observation comes from a proteome-wide fractionation study and is not a defining location for this soluble cytosolic enzyme.
- Extracellular-exosome detection is retained only as contextual/non-core evidence; it does not establish a secreted AARS1 function.
- Nuclear localization and YAP1/TEAD1/TP53 signaling are lactate- and disease-model-dependent outputs of the conditional lactyltransferase activity.
- AARS1 is monomeric; KPNA4, YAP1, TEAD1, TP53, and ANKRD16 relationships do not establish a constitutive stable AARS1 complex.
- The cGAS-inhibition experiments in PMID:39322678 specifically assign the functional cGAS substrate role to AARS2. They support shared AARS1/AARS2 lactyltransferase chemistry but should not be converted into an AARS1-specific cGAS regulatory function.

## 2026-09-25 ClinGen Mendelian re-review

All 50 seeded annotations were reassessed against the accessible primary evidence. Canonical alanyl-tRNA charging, cytosolic localization and Ser-tRNA(Ala) proofreading remain the principal functional units. Disease association motivates this review but is not itself a new GO function. No NEW annotation was added. This entry supersedes the earlier notes' unconditional monomeric description, their proposed negative-Hippo replacement, and their definitive treatment of the two high-throughput localization observations.

### Oligomeric state and Mendelian mechanisms

The early monomer observation describes a purified recombinant preparation [source: PMID:7654687 "This divergence correlates with the expressed human enzyme behaving as a monomer."]. The purified result is retained, but it does not establish that AARS1 is exclusively monomeric in every cellular context. The accessible 2023 abstract reports interaction-dependent inhibition in yeast (PMID:37010095); its general homodimer premise is not a direct AARS1 oligomer measurement. The full-text 2025 study supplies the stronger experimental anchor: co-expression of K81T or E99G human AARS1 with wild-type human AARS1 significantly reduced yeast growth, interpreted by the authors in a homodimer context (PMID:40491354, Results, Figures 5–6). This heterologous dominant-negative evidence limits generalization of the purified monomer result but does not directly establish the predominant endogenous human-cell oligomeric state. The finding-review dispute concerns that generalization, not the original preparation-specific observation.

The 2025 primary study, available in full, tested 16 recessive-disease missense variants and shows that recessive loss of function and dominant-negative behavior are not mutually exclusive [source: PMID:40491354 "Interestingly, K81T and E99G AARS1 demonstrated both loss-of-function and dominant-negative effects, indicating that certain AARS1 variants can cause both dominant and recessive disease phenotypes."]. This supports including interference with wild-type enzyme alongside instability, impaired charging/editing, and hypermorphic charging. The model does not establish neuropathy penetrance in every carrier: the authors warn that yeast can miss defects and cannot reliably predict genotype-phenotype relationships. Recessive trichothiodystrophy remains supported by the patient-fibroblast study [source: PMID:33909043 "These variants result in the instability of the respective gene products alanyl- and methionyl-tRNA synthetase."]

### Lactylation and pathway boundaries

New 2026 structural/biochemical evidence supports the lactate-binding and conditional lactyltransferase mechanism [source: PMID:42744818 "we show that XY353 and its derivative XY353-1 inhibit AARS1 by competing with lactate via the C184-F175-W176 relay"]. The full paper couples purified-protein binding and PPi assays to cellular YAP lactylation. XY353-1 showed a bounded pharmacological selectivity window: alanine-substrate activity was not significantly affected at 5–20 μM, with 33.5% inhibition at 40 μM; U2OS lactylation and protein-synthesis IC50 values were 12.9 and 34.7 μM, respectively. A separate dose assay found protein synthesis unaffected at 10 μM but inhibited at 20 and 40 μM. These concentration- and assay-dependent results do not establish complete enzyme-intrinsic separation of the two functions. The basal HEK293T knockdown counterexample (PMID:40835008) remains in the review: it limits physiological scope rather than refuting the purified-enzyme chemistry.

QuickGO definitions were checked live for GO:0035329, GO:0035331, GO:0035332, GO:0006400, GO:0008033, GO:0140018, GO:0106074, GO:0141207 and GO:0018205. The Hippo process is specifically the MST/LATS kinase cascade that phosphorylates and retains/degrades YAP. AARS1's direct lactylation and activation of nuclear YAP/TEAD establishes the downstream output [source: PMID:38512451 "AARS1 translocated into the nucleus, where it directly catalyzed lactylation of YAP at K90 and TEAD1 at K108, thereby activating downstream target gene expression to promote tumor cell proliferation."]. This does not establish positive or negative regulation of the kinase cascade itself. The earlier negative-Hippo replacement was therefore withdrawn; the positive-Hippo row is MARK_AS_OVER_ANNOTATED while lactyltransferase activity and conditional nuclear localization remain accepted.

A distinct August 2026 report describes lactate charging onto tRNA [source: PMID:42607683 "alanyl-tRNA synthetase 1 (AARS1) charges tRNAs with lactate instead of amino acids."]. Its PubMed/Europe PMC identity and abstract were verified, but publisher full text was inaccessible. This is recorded as an emerging substrate-class finding and a research question, without inventing a GO identifier or adding an unreviewed NEW process. It should not be conflated with peptide lysine lactylation or the established removal of serine from mischarged tRNA.

### Propagation and evidence-access audit

All 24 propagation blocks now identify their proximate sources and provide a source-specific assessment. The four IBA blocks use the actual PTN ancestral nodes supplied in the seed; the target's presence among descendant experimental sources is not circular. Electronic rule identifiers are retained but their full rule conditions are marked UNRESOLVED where not independently audited. Paired Ensembl identifiers are also marked UNRESOLVED rather than asserting an independent record verification.

Live QuickGO queries recover the mouse Q8BGQ7 tRNA-modification source rows (PMIDs 16906134, 25422440 and 29769718). Their biological evidence concerns proofreading of mischarged aminoacyl-tRNA [source: PMID:16906134 "a missense mutation in the editing domain of the alanyl-tRNA synthetase gene that compromises the proofreading activity of this enzyme during aminoacylation of tRNAs"] [source: PMID:29769718 "A mutation in the editing domain of alanyl tRNA synthetase (AlaRS) in Aars sti mutant mice results in an increase in the production of serine-mischarged tRNAAla"]. GO:0006400 specifically concerns covalent alteration of tRNA nucleotides, so the source term choice is the problem, not the human-mouse transfer. The replacement remains GO:0106074, already represented elsewhere in the review. Rat P50475 tRNA/alanine-binding source rows were also verified in QuickGO; generic amino-acid binding is now accepted as true substrate recognition rather than called over-annotation merely for being broad.

The membrane HDA paper's abstract and the exosome paper's abstract do not expose AARS1-specific peptide/table evidence. Publisher full-text access failed; the exosome supplementary tables were listed but their download requests returned HTTP 403. Both experimental tuples now remain UNDECIDED. Solubility or absence of transmembrane helices does not exclude peripheral association, and the lack of access does not justify overriding the original curators. Neither localization is placed in the core functions.

### Research execution and validation

On 2026-09-25, `just deep-research-falcon human AARS1 --fallback perplexity-lite` ran concurrently with `just fetch-gene-pmids human AARS1`. Publication caching completed. The wrapper reported a Falcon timeout after 600 seconds; the automatic Perplexity-lite fallback returned HTTP 401 `insufficient_quota`. However, inspection of the actual filesystem showed that the Falcon child completed after 614.65 seconds and wrote a genuine provider-authored report plus one artifact. These files are retained unchanged. This mixed outcome is recorded rather than interpreting the wrapper failure as proof that no report exists. The re-review was completed from cached primary publications, additional deterministic PMID fetches, live PubMed/Europe PMC records, publisher retrieval attempts, and QuickGO definitions/source tracing. `just validate human AARS1` passes with one advisory warning: no annotation uses the late deep-research file as direct supporting evidence. This is intentional because the independently checked primary sources support the decisions. All 50 machine-seeded term/evidence/reference/flag tuples remain unchanged; all 24 propagation blocks now identify their sources. History validation passes.

The late Falcon report was read and used as a research aid. It agrees on canonical charging, conditional lactylation, and the AARS1/AARS2 cGAS boundary, but it does not displace primary evidence. Its predominantly monomeric framing and stronger human Gly-tRNA(Ala) editing language are not adopted; additional neomorphic-interaction assertions require their own primary verification. The report is explicitly marked UNVERIFIED as an evidence source.


## 2026-09-25 PR review follow-up

Independent review on PR #3129 correctly identified a missed inhibitor-selectivity experiment and an overly broad self-association statement. The current YAML and the matching notes above now report the actual XY353-1 concentration window and re-anchor mutant/wild-type co-expression evidence to full-text PMID:40491354. The purified monomer result and heterologous-cell limits are both explicit. The source comments for cytoplasm InterPro signatures now distinguish unresolved domain-to-location inference from the supported SL-0086 location mapping; alanine-ligation EC/Rhea comments no longer carry an unrelated lactylation caveat.

The optional action suggestions were considered. Exosome remains UNDECIDED because the target-specific proteomics row is inaccessible, without disputing the original curator; its peripheral status if verified is stated separately. Amino-acid binding remains ACCEPT as substrate recognition within the canonical core catalytic function, consistently with other true mechanistic parent terms. The Hippo row remains MARK_AS_OVER_ANNOTATED because it overextends a real YAP/TEAD effect to kinase-cascade regulation; its reason now points to the direct lactylation process proposal. No new GOA assertions or source tuples were changed.

## 2026-09-27 post-merge source12 provider-citation closure

Fresh API preflight found main `96c7e74615eb393c220e10f372f7396a0598a3a0`, no open AARS1 or AARS title overlap, and no `cmungall/clingen-aars1-source12` branch. All six top-level gene files and the nested genuine Falcon artifact match current-main blobs. The five cache paths below were absent on that exact main. Baseline files and live receipts are retained under `tmp/AARS1-source12-followup/` and `tmp/AARS1-source12-*-preflight.json`.

The coordinator imported exact normal source12 outputs after run/artifact/identity verification (`tmp/source12-canonical-import-receipt.json`). These five DOI-only provider citations were missing in the earlier explicit-PMID census. Their actual records have now been read; no cache or generated report was edited. All 50 existing annotation objects, actions/source fields, both alternative products, original reference objects, description and three cores remain unchanged. Five source assessments are added. DRAFT replaces COMPLETE because the intentional unused-provider advisory is incompatible with the schema's warning-free COMPLETE definition; this is separate from source closure and PR readiness.

| PMID and DOI | Actual access | Bounded assessment |
| --- | --- | --- |
| [34446925](https://pubmed.ncbi.nlm.nih.gov/34446925/), `10.1038/s41436-021-01286-8` | Abstract only | Eleven individuals with biallelic variants; the later-onset subgroup begins after the first year of life, rather than establishing adult onset. Reduced fibroblast AlaRS activity was measured in five affected individuals. Full body was not read for this closure. |
| [40156251](https://pubmed.ncbi.nlm.nih.gov/40156251/), `10.1002/iub.70017` | Full review, PMC11953622 | The AARS1/yeast-ALA1 section explains model/allele limits. Its physiological-monomer generalization is not adopted over the existing preparation-specific monomer and heterologous interference evidence. This is not a new direct human activity assay. |
| [41008630](https://pubmed.ncbi.nlm.nih.gov/41008630/), `10.3390/biom15091323` | Full review, PMC12467997 | Secondary synthesis of both AARS1 and AARS2. Tumor/high-lactate global-lactylation language does not supersede the untreated-HEK293T counterexample or transfer AARS2-specific substrates/localization to AARS1. |
| [41639505](https://pubmed.ncbi.nlm.nih.gov/41639505/), `10.1007/s12672-026-04549-5` | Full review, PMC12961078 | Identifier is verified, but Figure 1 and the body expand ALSP differently. The detailed disease/ER-stress narrative is not adopted as independently verified mechanism. This concern is attached to the review, without denying original charging/lactylation assays. |
| [41952148](https://pubmed.ncbi.nlm.nih.gov/41952148/), `10.1186/s12935-026-04288-1` | Full primary text, PMC13214215 | Pan-cancer associations are distinct from renal-cancer-cell perturbations and lactylation assays. Wild-type versus five-alanine rescue is positive evidence, but the examined study does not independently measure retained aminoacylation by that mutant. Rescue cell-line names differ between Methods, Results prose and Figure 12 caption, so the assessment retains a bounded renal-cancer-cell description. |

The last paper's non-rescue result is not discarded: it supports a construct-dependent functional difference. It does not by itself establish complete separation of lactyltransferase and canonical tRNA-charging functions. The original direct lactylation experiments, basal-state counterexample and bounded inhibitor selectivity remain the mechanistic basis of the existing review. No new tumor-process assertion is manufactured from expression correlations, enrichment analyses or proliferation phenotypes.

The recursive audit includes the YAML, these notes, the genuine Falcon report and its nested artifact, normalizing escaped and URL-encoded DOIs and matching actual cached PMID/DOI metadata. The quoted `10.1172/JCI174587DS1` is a supplementary-link context within PMID:38512451, not a separate paper assigned an invented PMID; complete supplementary recovery is not claimed. All five added titles retain exact machine metadata. Final census, validation, unchanged-source/quotation checks, history and rendering are captured in the manifest. No fresh fetch was needed for records already recovered normally.

The recursive audit also found an older uncached citation, [PMID:2040280](https://pubmed.ncbi.nlm.nih.gov/2040280/), in five unchanged rat-donor propagation comments. Its primary PubMed identity and abstract were verified by indexed primary access on 2026-09-27: the 1991 Dignam study compares bacterial, insect and rat-liver alanyl-tRNA synthetases using aminoacylation, pyrophosphate exchange and limited proteolysis. The abstract supports this source context but does not expose every binding assay underlying the donor annotations; no full body was recovered or read in this follow-up. One normal `fetch-pmid 2040280` attempt ended with exit 1, cached 0/1 and DNS failure (`/tmp/AARS1-donor2040280-fetch.log`). The source remains a required cache gate. This closure therefore supplies the five recovered provider records, not complete closure of every citation: the recursive census contains 29 PMIDs and two cached Reactome records, with PMID:2040280 still missing. DRAFT and a draft publication recommendation are retained. The existing donor judgments and all annotation actions remain unchanged.


## 2026-09-27 source17 legacy donor closure and review follow-up

The exact open PR #3301 head `67b7d2872fc611269fd60ff5f64500f82a647fce`
was verified before editing, including every canonical gene/provider file and
published history. Formal review 5330279421 and comment 5855778122 approved
the prior source assessments and offered three non-blocking suggestions.

The coordinator imported the exact normally fetched [PMID:2040280] record from
source17, run 36315912888, head `a50f934ce43976a6dc79ec6b21bd1e0ce8b99042`.
Its immutable cache SHA-256 is
`02c5eecf8e1a9baf5fa58ada15580c986d63529c3cc6331c24bc7eed6da8c4a7`;
the import receipt is `tmp/source17-canonical-import-receipt.json`.
The [primary PubMed record](https://pubmed.ncbi.nlm.nih.gov/2040280/) and recovered
abstract were read separately. Bacterial, silkworm and rat-liver enzymes were
compared; this is not a human AARS1 experiment. The abstract reports loss of
charging after proteolysis with retained pyrophosphate exchange and joint
alanine/ATP protection. Detailed donor binding assays remain outside the
available abstract. No full body was recovered or read. A structured reference
now records this scope without changing any of the five donor comments or
their independent human support.

This entry supersedes the preceding missing-cache status. The earlier gate
was the campaign's recursive citation requirement, not a warning emitted by
the gene validator for a PMID appearing only in prose comments. The newly
structured reference is now subject to ordinary reference validation. The
recursive authored/provider census, including the genuine nested Falcon
artifact and decoded DOI/PMCID links, contains 29 PMIDs and two Reactome
records, all cached. The JCI supplementary DOI suffix remains a documented
supplementary link rather than a new article identifier.

The relevance of [PMID:41639505] changes from LOW to MEDIUM because it is an
AARS1-focused secondary review. Its DISPUTED correctness and specific
ALSP-nomenclature/mechanism caveats remain unchanged; relevance is not a
quality score. The suggestion to cite Falcon as core evidence was considered.
It remains a research aid, while independently checked primary studies support
the biological assertions; no provider quotation is added solely to remove
the advisory. YAML remains DRAFT under the warning-free COMPLETE convention,
while the recovered source closes the citation gate for normal PR review.

All 50 annotation objects/actions, three core functions, two alternative
products, description, existing primary-reference identities, immutable
machine/provider bytes and published histories are preserved. This follow-up
changes only the one relevance rating, adds the donor reference assessment,
appends these notes and a scaffolded session record, and refreshes rendering.
Targeted validation, history and render outcomes and exact hashes are recorded
in the follow-up manifest. No cache, Git or remote state was edited.


## 2026-10-29 — ontology migration required by PR #5616

Migrated the authored core process from GO:0006419 to GO:0006418, and reconciled affected annotation decisions and proposed replacements. Original GOA identifiers, labels, evidence and row counts remain unchanged. The underlying reaction and supported molecular function are retained. Term status and migration metadata are documented in modules/bacterial_aminoacyl_trna_charging-analysis/ontology-review.md and the pinned GO source stanzas.
