# Atu4170 manual review notes

## 2026-11-05 evidence and identity audit

Table S1 identifies WP_010973612; the frozen UniProt A9CG66 record cross-references WP_010973612.1, and the retrieved RefSeq protein sequence is identical over all 412 residues. Thus the 2025 heterologous construct is linked to this accession, not merely to the same species.

Table S1 verbatim: `Agrobacterium tumefaciens (α-Proteobacteria)   CASDH [WP_010973612]              412` [PMID:40074085 supplement, source at `modules/bacterial_carboxyspermidine_biosynthesis-source-analysis/PMID40074085-supplement.txt`]. The sequence comparison used the frozen UniProt SQ section and the unmodified NCBI FASTA saved as `Atu4170-assayed-refseq.fasta`; both contain 412 residues and sequence SHA256 `34d239a2d31938df3a1d84aef4309b99f86871e50021904c18216e73389e42ad`. Retrieval: https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?db=protein&id=WP_010973612.1&report=fasta&retmode=text . The first E-utilities attempt returned HTTP 500; NCBI sviewer succeeded. This establishes identity, not native expression level.

Native C58 deletion and metabolite analysis establish the spermidine pathway. [source: PMID:40074085 "Fig. 2 shows that all CASDH/CASDC pairs were able to synthesize spermidine in the spermidine-void BL21speD cells."]

Native locus evidence: [source: PMID:26682642 "Compared to the C58 wild-type strain, the ΔCASDH (Atu4170) strain accumulates putrescine and homospermidine but lacks spermidine (Supporting Information Figure 1A); the ΔCASDC (Atu4169) strain accumulates carboxyspermidine, some putrescine and a small amount of homospermidine (Supporting Information Figure 2A)."]

Conditional substrate evidence: [source: PMID:26682642 "The ΔODC strain allowed us to replace putrescine with 1,3-diaminopropane resulting in synthesis of norspermidine, and also with cadaverine, resulting in synthesis of aminopropylcadaverine and the corresponding tetraamine bis(aminopropyl)cadaverine or its isomer aminopentylnorspermidine."] This is conversion of fed substrates, distinct from growth rescue by an already synthesized product. Growth requirement does not justify direct growth, translation or siderophore annotation.

Onward chemistry: [source: PMID:40074085 "Table 1 shows that both Spm and Tspm were produced by each CASDH/CASDC pair."] LC-MS/MS resolves spermine and thermospermine; the carboxylated precursor measurement does not resolve the intermediate isomers. [source: PMID:40074085 "However, in the spermidine-replete BL21speG, the CASDHs of A. tumefaciens and P. denitrificans efficiently produce C-Spm/C-Tspm."] These are heterologous reconstruction results, not purified enzyme kinetics or measurements of native PD1222/C58 flux. The amino donor is aspartate semialdehyde, so the dcAdoMet-dependent spermine or thermospermine synthase MF terms would describe the wrong chemistry.

Further substrate breadth: [source: PMID:40074085 "Consistent with this, approximately 5- to 8-fold more N1-aminopropylhomospermidine was produced by the A. tumefaciens, P. denitrificans, and B. abortus CASDH/CASDC pairs, compared to norspermine, when expressed in spermidine-void BL21speD grown with 500 μM homospermidine or norspermidine (Fig. S1)."] Uptake efficiencies were unknown. The same paper finds much less N1-aminopropylagmatine production by the Agrobacterium/Paracoccus pairs than by the dedicated CAPA comparators. This does not support replacing the native putrescine route with an agmatine route, or transferring CAPA specificity from any family label.

## Ontology and annotation decisions

QuickGO was queried on 2026-11-05. GO:0102143 is active and its definition explicitly says "Also converts carboxyspermidine to putrescine." GO:0102144 is obsolete as the same activity. No specific carboxyspermidine decarboxylase term was found by name; the supported NTR is used instead. Separate QuickGO name searches for carboxyspermine and carboxythermospermine each returned zero hits. Additional tetraamine chemistry is recorded with proposed MF terms and the distinct GO:0006597/GO:1903603 process terms. The added spermidine, spermine, thermospermine and conditional norspermidine BP terms are siblings, not ancestor/descendant duplicates.

The participation test is satisfied because CASDH catalyzes the condensation and CASDC the decarboxylation. This is not an argument from an annotation-count gap. A QuickGO comparator check nevertheless found GO:0008295 on E. coli SpeE (P09158), GO:0006597 on human SMS (P52788), and GO:0008295/GO:0045312 on Vibrio NspC (Q9KRL4), all catalytic participants. No match for these four target accessions or locus names was found in `gocams/index.tsv`. Existing row payloads are preserved, with only reviews changed; new proposals are appended and marked NEW.

The generic source protein name is not functional evidence. In particular, the ProtNLM saccharopine-dehydrogenase name on A9CG66 conflicts with locus-specific pathway characterization; domain homology alone does not supply that reaction. No new PAINT node placement or family-wide specificity is inferred here.

## Research provenance and limitations

The normal `just deep-research` recipe requires a provider explicitly. `just deep-research AGRFC Atu4170 --provider falcon` was attempted and failed with HTTP 403 / "Failed to authenticate". No provider report was generated or fabricated. This notebook records manual assessment of the normally fetched full-text papers and preserved supplement. Physiological regulation and substrate flux remain biological questions, not missing-literature claims.

Validation: `just validate AGRFC Atu4170` passed after the final edits, with no review warnings. All original non-review annotation payloads and both raw file SHA256 values match the acquisition baseline. A helper-generated history record was created and passed `just validate-history`.

## 2026-11-05 independent pre-integration re-audit

The initial secondary tetraamine core entry was too strong. PMID:40074085 establishes accession-matched biochemical capabilities by heterologous reconstruction, with final isomers separated by LC-MS/MS, but does not establish native locus-dependent spermine/thermospermine flux or centrality. Native species-level tetraamine observations make the route plausible but do not resolve that gap for each target. The secondary core entry is removed; the experimentally supported NEW BP proposals, proposed MF terms, description and reference findings remain. Spermidine synthesis remains the primary core: it has native C58 genetic support and, for PD1222, a consistent pathway assignment backed by accession-matched reconstruction.

Each NEW reason now states its actual assay and the catalytic step performed by the target, explains the ontology hierarchy and lack of ancestor/descendant duplication, and reports comparator results. QuickGO exact-term queries on 2026-11-05 found: CANSDHs Q9KRL3 and P0DPE4 carry GO:0102143 but no exact GO:0008295/GO:0045312; product-forming catalysts Q9KRL4, P09158 and P19623 carry GO:0008295; NspC proteins Q9KRL4 and Q88IS0 carry GO:0045312; SMS P52788 and SPE4 Q12455 carry GO:0006597. These annotation states check usage and are not cited as biological support. Absences on the same-step CASDH comparators are acknowledged explicitly; the direct experimental pathway evidence, not an absence-based completeness argument, motivates the proposals.

Thermospermine deserves a separate caveat: GO:1903603 has zero exact QuickGO annotations globally. Three same-role catalysts, ACL5 Q9S7X6, H. butylicus SpeE1 A2BIX4 and E. coli SpeE P09158, carry GO:0010487 thermospermine synthase activity but not that BP. This cannot establish that curators overlooked the process. The BP remains a proposal because its active, unrestricted definition is specifically formation of thermospermine under polyamine biosynthesis, and the experiments identify that product plus a direct catalytic route. A suggested question asks curators about use of the currently unpopulated BP for reconstructed pathways. The dcAdoMet-dependent comparator MF is not transferred to the ASA-dependent enzymes.

QuickGO query pattern: https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:Q9S7X6&goId=GO:1903603,GO:0010487&goUsage=exact . Ontology hierarchy was checked with the /ontology/go/terms/{id}/ancestors endpoint (is_a,part_of); a trial /parents endpoint returned HTTP 404 and was not used as evidence. GO:0008295, GO:0006597, GO:1903603 and GO:0045312 lie under polyamine biosynthesis and none is an ancestor/descendant of another. GO:0102143 lies under CH-NH-group oxidoreductase activity with NAD(P) acceptors and includes the carboxyspermidine reaction explicitly.


## PR6089 item 3: native tetraamine context and BP proposals (2026-11-05)

Re-read the primary full text of PMID:40074085 and the C58 experiments in PMID:26682642. The previous annotation audit correctly recognized direct catalytic work in the reconstructed route, but the separate NEW assertions GO:0006597 (spermine biosynthetic process) and GO:1903603 (thermospermine biosynthetic process) went beyond the native product resolution. Both authored NEW BP rows are withdrawn, not recoded as REMOVE: they were proposals, not seeded GOA annotations. All other annotation rows, including earlier supported NEW rows, remain unchanged.

Atu4170 is the CASDH performing reductive condensation: expression alone generated unresolved carboxyspermine/carboxythermospermine intermediates (Table 3). Table 1 resolves both final tetraamine products after expression of the accession-matched pair in E. coli. This supports the retained carboxyspermine/carboxythermospermine MF proposal, with the original assay limits; it does not independently show each native isomer-specific process.

PMID:26682642 Figure 4C measures C58 wild type treated with DFMO, an inhibitor of ODC, rather than testing tetraamine flux after deletion of Atu4170 or nspC/Atu4169. The native LC-MS peak is consistent with either tetraamine isomer. The 2025 paper explicitly states, "These studies did not resolve Spm from the same mass isomer Tspm." [PMID:40074085, New routes for spermine biosynthesis.] The absence of AdoMetDC and APT supports a plausible native alternative route and means the physiological context must not be dismissed as absent. However, exclusion of the canonical route cannot resolve the native product identity or prove the individual reviewed locus carries that flux. The inference is therefore retained as biological context rather than strengthened into two gene-specific BP assertions.

The prior comparator/parent checks remain documented above; human SMS and yeast SPE4 show use of the spermine BP for catalysts, while thermospermine BP lacked exact QuickGO annotations at the audit date. Those comparisons establish neither this target's native substrate usage nor its product identity. No redundant broad polyamine BP is substituted. Existing MF NTRs and core functions are unchanged. Native isomer-resolved metabolomics with CASDH/CASDC perturbation and complementation would distinguish the remaining hypotheses. The earlier default Falcon attempt/failure provenance remains unchanged; this is a focused primary-literature revision, not a new provider report.


## PR 6089 review 5812319279 follow-up (2026-11-07)

Clarified why the conditional norspermidine IC proposal is retained: C58 ΔODC plus 100 µM DAP yields a measured cellular product in PMID26682642, unlike an isolated-enzyme alternate reaction or simple growth rescue. The individual Atu4170 step remains inferred; ordinary wild-type norspermidine flux is not claimed. No proposal payload or lifecycle changed.

Read-only source caches were used; no downloads or source refreshes. Original annotation payloads/order and every historical NEW lifecycle are preserved. Heavy validation and rendering are deferred because disk space is critically low.


## 2026-11-08 — PR #6089 review follow-up

Add explicit enables/involved_in relations to authored NEW proposals where absent. Machine-sourced annotation payloads remain unchanged. Cj0172c explicitly distinguishes its unassayed legacy EC mapping from the accession-matched negative assay for CLOLEP_01502; HP_0020 wording identifies its accepted carboxy-lyase genus and the lateral product-specific process correction. See the review-followup-20261108 receipt for this file’s exact scope.
