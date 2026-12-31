
## 2026-11-06 taxon audit

Applied the annotation-reviewer and core-function guidance to the complete gene review. All inherited annotation payloads are preserved, including PP_2634's authored NEW process row. Status COMPLETE means annotation decisions are complete; it does not imply direct KT2440 experiments exist.

The normal command `just deep-research PSEPK bcsA --provider falcon` was attempted and failed with HTTP 403 authentication/access error. No Falcon report was produced or fabricated; the existing OpenScientist report and artifacts were preserved. These notes document the manual fallback. Source claims were evaluated against the target UniProt domain/feature annotations and original publications. No IBA rows occur in these targets, so there is no IBA lineage-loss decision. No bare GO:0005515 rows occur.

Shared source distinctions: PMID:23222542 and PMID:24704788 examine Rhodobacter sphaeroides BcsAB expressed heterologously, not KT2440 proteins. PMID:31604608 resolves an E. coli BcsC fragment (710-1157). PMID:39242554 includes Rhodobacter/E. coli chimeras and an engineered BcsC-TPR/BcsB fusion for the detailed interface; neither the fusion nor E. coli BcsB hexamer stoichiometry is transferred to KT2440. PMID:39394223 uses E. coli 1094 for native phenotype assays and a bcs-deleted BL21*(DE3) host for recombinant assembly. PMID:21507177 explicitly studies P. putida mt2 and gives operon-level physiological context; PMID:30889223 uses KT2442/KT2440-related backgrounds to study promoter regulation, not direct accessory-protein catalysis.

Normally fetched PMID:33563593 now has full text. PMID:19400787 remains abstract-only after normal force-fetch; accessible claims are supplemented by later full-text structures, so lack of its full text does not prevent the present inference. Root fetched PMID:39394223 full text. The full 2015 review PMID:26077867 was checked for architecture diversity. Reviews PMID:38688160, PMID:41617292 and PMID:39319708 were available as abstracts only and do not justify additional target molecular claims.

The target has CelA/Cell_synth_A, GT2 and PilZ signatures; RuleBase features predict multiple membrane helices. Retained specific UDP-forming cellulose synthase activity and plasma-membrane location, refined broader terms as before, and changed c-di-GMP binding from KEEP_AS_NON_CORE to ACCEPT because it is integral to synthase regulation. [source: PMID:24704788 "BcsA’s C-terminal PilZ domain binds an intercalated c-di-GMP dimer"] No new annotation rows. Removed ARBA-only localization and bare EC-name support in favor of independent features and primary homolog evidence. The exact KT2440 topology, enzyme kinetics and native polymer output remain untested in the sources checked.


## 2026-11-06 — round 16 follow-up

Retain the catalytic UDP-glucose metabolism claim and add an explicitly inferred cellulose biosynthesis row, preserving product-process coverage without laterally replacing a true term. The target signature plus homolog biochemistry supports participation; direct target enzymology remains unavailable.

## PR2143 round17: bacterial process specificity

BcsA catalyses polymerization. Restore its frozen UniProt CC:PATHWAY quote jointly attributed to RuleBase RU365020 and ARBA00005186: curated-rule evidence is not ARBA-only evidence. The ISS donor is now machine-readable as UniProtKB:Q3J125. This supports inferred KT2440 capacity, not target enzymology or demonstrated native output.

QuickGO definitions checked on 2026-11-06 establish GO:0090540 as an is_a subtype of GO:0030244 with bacterial context. The parent and child share the cellulose chemistry criteria. Native output, intact-cell synthesis, crystallinity and fibrils are independent evidence questions, not extra requirements introduced by the bacterial subtype.

Original source/provider bytes and machine payloads are preserved. Supporting sources and target-specific limits are recorded in the reviewed annotation; no new annotation row is introduced in this follow-up.
