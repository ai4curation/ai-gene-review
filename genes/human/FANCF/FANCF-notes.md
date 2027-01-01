# FANCF (Q9NPI8) review notes

Human Fanconi anemia group F protein. 374 aa, chromosome 11p14.3. HGNC:3587.

## Core biology

FANCF is a subunit of the Fanconi anemia (FA) nuclear **core complex** (FANCA, FANCB,
FANCC, FANCE, FANCF, FANCG, FANCL, FANCM + associated FAAP proteins). The core complex is
a multisubunit ubiquitin ligase (FANCL is the RING E3, UBE2T the E2) whose essential job is
**monoubiquitination of the FANCD2-FANCI (ID2) complex** in response to DNA damage
(especially interstrand cross-links, ICLs) and replication stress. Monoubiquitinated ID2 is
loaded onto chromatin and coordinates the downstream ICL-repair steps (nucleolytic
unhooking, translesion synthesis, homologous recombination).

FANCF itself has no catalytic activity and no recognizable sequence motif; its function is
**structural — a flexible molecular adaptor/scaffold** that bridges the FANCA:FANCG and
FANCC:FANCE subcomplexes and is required for assembly/stability of the intact core complex
and hence for FANCD2 monoubiquitination.

- de Winter 2000 [source: PMID:11063725 "FANCF was found predominantly in the nucleus, where it complexes with FANCA, FANCC and FANCG"] — nuclear localization + core-complex membership; interactions lost in FA cell lines (each subunit required for complex).
- Kowal 2007 (crystal structure of C-terminal domain 156-357) [source: PMID:17082180 "The human FANCF protein reportedly functions as a molecular adaptor within the FA nuclear complex, bridging between the subcomplexes A:G and C:E"] and [source: PMID:17082180 "Two C-terminal loops of FANCF are essential for monoubiquitination of FANCD2 and normal cellular resistance to the DNA cross-linking agent mitomycin C"] and [source: PMID:17082180 "FANCF mutants bearing amino acid substitutions in this C-terminal surface fail to interact with other components of the FA complex, indicating that this surface is critical for the proper assembly of the FA core complex"]. FANCF C-terminal fold resembles the Cand1 HEAT-repeat regulator of a cullin-RING ligase. MUTAGEN residues (L209R, F251R, Y287A/L289A/F339A/V341A/L344A) reduce FANCD2 monoubiquitination (UniProt features, ECO:0000269|PubMed:17082180).
- Gordon & Buchwald 2003 [source: PMID:12649160 "FANCG was shown to interact with both the amino-terminus of FANCA and the carboxyl-terminal region of FANCF"] and [source: PMID:12649160 "FANCG was able to mediate interaction between FANCA and FANCF"] — Y2H/Y3H mapping of FANCF/FANCG contact.

## FA core complex membership (subunit evidence, UniProt)
- FANCA, FANCC, FANCG complex: PMID:11063725.
- FANCA/FANCC/FANCE/FANCG/FANCL: PMID:12724401.
- +FANCB: PMID:15502827. +FANCM: PMID:16116422.
- ComplexPortal CPX-6263 "Fanconi anemia ubiquitin ligase complex".
- Cryo-EM structures of the human FA core complex 7KZP/7KZQ/... include FANCF chain F (1-374).

## Downstream pathway / process
- Knipscheer 2009 [source: PMID:19965384 "FANCI-FANCD2 is required for replication-coupled ICL repair in S phase"] — establishes the FA pathway drives replication-dependent ICL repair (NAS basis for FANCF ICL-repair BP annotation via ComplexPortal).
- FANCM-MHF (histone-fold MHF1/MHF2) DNA-remodeling complex recruits/anchors the core complex to stalled forks and promotes FANCD2 monoubiquitination [source: PMID:20347428 "FANCM-MHF associates with the Fanconi anemia (FA) core complex, promotes FANCD2 monoubiquitination in response to DNA damage"]. This is the IDA basis (PMID:20347428) for FANCF part_of FA nuclear complex.
- FAAP20 is an integral core-complex protein required for DNA-damage-induced chromatin loading of FANCA and functional integrity of the pathway [source: PMID:22343915 "FAAP20 is an integral component of the FA nuclear core complex"] [source: PMID:22343915 "the FAAP20-UBZ domain ... is required for DNA-damage-induced chromatin loading of FANCA and the functional integrity of the FA pathway"] — supports chromatin localization of the core complex (FANCF chromatin IDA, ComplexPortal).

## Localization
- Nucleus/nucleoplasm predominant (PMID:11063725; HPA immunofluorescence GO_REF:0000052). Chromatin upon DNA damage (ComplexPortal PMID:22343915). Reactome also models a cytosolic FA core complex:HSP70 species that binds PKR (R-HSA-9835411, PKR-mediated signaling) — peripheral/less-established, non-core.

## Interactome (protein binding IPI)
- PMID:11063725: FANCA (O15360), FANCG (O15287) — core partners (adaptor function).
- PMID:12649160: FANCA (O15360), FANCG (O15287) — Y2H contact mapping.
- PMID:32296183 (HuRI binary interactome): TCP11 (Q8WWU5-7) — high-throughput Y2H, no established FA relevance; non-core.
- PMID:32814053 (neurodegeneration Y2H interactome): HTT/huntingtin (P42858) — high-throughput screen, no established FA relevance; non-core.

## Disease
Biallelic FANCF loss → Fanconi anemia complementation group F (MIM:603467): bone marrow
failure, congenital malformations, cancer predisposition, cellular ICL hypersensitivity and
chromosomal instability [PMID:10615118, de Winter 2000 Nat Genet, FANCF cloning].

## Action rationale summary
- FA nuclear complex (GO:0043240) part_of, ICL repair (GO:0036297), nucleoplasm/nucleus/chromatin, DNA damage response: ACCEPT (well supported, on-target).
- protein binding (GO:0005515): FANCA/FANCG (PMID:11063725, 12649160) MODIFY → molecular adaptor activity (GO:0060090), the informative MF. TCP11/HTT large-scale hits: KEEP_AS_NON_CORE (real IPI, uninformative, no functional relevance).
- cytosol (GO:0005829, Reactome PKR): KEEP_AS_NON_CORE (predominantly nuclear; peripheral).


## 2026-10-25: integrated assembly-function review

Human FANCF assembly and complementation evidence supports an integral protein-complex scaffold (GO:0140378), refining the historical adaptor terminology without assigning FANCL/UBE2T chemistry or FANCE substrate recognition to FANCF. The more specific ubiquitin ligase complex scaffold term requires an organization not established by these assays. The core keeps one ICL-repair process facet, with independently measured hydroxyurea response described as additional breadth. Nuclear location encompasses the nucleoplasmic and chromatin-associated complex pools; the smaller cytosolic pool remains contextual and does not establish a FANCF-specific PKR mechanism.

The final current source version has 27 imported contexts: 20 ACCEPT, four MODIFY and three KEEP_AS_NON_CORE decisions. All 25 inherited reviews and all 42 inherited quotation paths/texts/reference associations remain exact, including five core supporting objects. No authored NEW annotation or publication quotation is introduced. All 26 reference identities/findings remain; shared historical notes appear once with both current reading scopes labeled. Availability flags follow actual selected cache metadata and are separated from externally recovered originals and the passages/figures actually inspected.

The independently fetched GOA is adopted through genuine seeding: nine supporting-entity lists are backfilled exactly, and the two grouped binding records resolve into FANCA/FANCG partner contexts. The deterministic first match, FANCG, remains at each old position (5 and 6); FANCA contexts are appended at 25 and 26 with their accepted partner-specific reviews and bare reference IDs. Every inherited quote stays at its old index and association. The genuine refreshed GOA replaces its older machine source version; the inherited UniProt bytes remain exact. The inherited COMPLETE status here is historical and has not been recomputed.

See [the FANCF source guide](FANCF-source-guide.md) for public paper, figure, database and PAINT locators, assay species/construct limits, and the distinction between available originals and actual reading. The 374-residue displayed product has no UniProt ALTPROD record; engineered deletions are not natural splice products.

## 2026-10-25 — Canonical validation

All six canonical checks pass, including term labels, ontology components, current source matching and rendering of all 60 narratives. Computed status is DRAFT with three advisories: two supported generic-binding screen associations retained as non-core under the standing campaign instruction, and the unused inherited Affinage file. The final 27 imported contexts have 20 ACCEPT, four MODIFY and three KEEP_AS_NON_CORE decisions, with no UNDECIDED or authored NEW entries. All 42 inherited quotation paths, 26 reference identities and one scaffold core are retained. The genuine refreshed GOA is adopted; existing UniProt and all normal sources remain unchanged. External original-paper access remains distinct from abstract-only cache metadata.


## 2026-10-25: source-specific evidence links and public figure

The 11 Reactome location contexts now cite their own event records, with direct FANCF participant links and complete representative routes in the [source guide](FANCF-source-guide.md). The two ICL-repair rows explicitly cite FANCF-specific PMID:15262960 and PMID:17082180; FA-complex rows also expose the existing curated UniProt SUBUNIT provenance. Nuclear-localization text is not used as direct evidence for cytosol.

The independently inspected mouse HU result remains supported by the genuine Bakker author-dissertation chapter: [Figure 5.2, printed page 84 / PDF page 85](evidence/Bakker-2011-Figure-5.2-page-84.png), with a compact provenance record and the complete dissertation linked in the guide. The measured output is FANCD2 monoubiquitination in Fancf-null versus wild-type MEFs, not FANCF ubiquitin-transfer chemistry. The abstract-only normal cache is unchanged.

FANCG-specific binding reasons no longer repeat the separate FANCA paragraphs; inherited quotations remain exactly where they were. PMID:21915857's former MEDIUM sentence is explicitly historical and superseded by the current HIGH assessment. PMID:17082180 is HIGH relevance because it directly addresses human FANCF, while its independently checked scope remains the original abstract rather than newly recovered full Methods or figures.

All 27 imported source objects, actions (20 ACCEPT, four MODIFY, three KEEP_AS_NON_CORE), 26 reference identities/findings, the core, product boundary and 42 quotation paths/text/reference associations are retained. No new quotation or annotation is added.

Canonical validation of this evidence-link successor passed all six checks and all 60 rendered narratives. DRAFT and the three existing advisories remain: two supported generic-binding screen associations and the unused inherited research file. The public page and provenance are additional evidence artifacts; normal sources and all inherited quotations remain exact.
