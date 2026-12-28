# SAMD8 evidence notes

## 2026-09-20 full-gene IBA re-review

Restored a directly observed wild-type Golgi pool; made plasma membrane, HPA cytosol, specific SM/CDP-choline chemistry and ceramide biosynthesis unresolved. Corrected PE-only and universal apoptosis claims while retaining demonstrated CPE/PLC functions.

GO:0047493 uses CDP-choline, unlike the PC-dependent SMS reaction. Updated the old NEW PLC proposal with direct human assays and its construct limits, and the old apoptosis proposal with PMID:24259670. Removed universal PE-only/predominant-human activity claims and softened an established ceramide sensor into a mechanistic model.

- PMID:28120887: Full text and localization results explicitly show a minor but significant wild-type GFP-SMSr Golgi pool; the signal is not restricted to SAM mutants. Stable SMSr-knockout HeLa cells survive, qualifying universal apoptosis dependence.
- PMID:19506037: Primary CPE assays use PE/PC/CDP-ethanolamine and establish ceramide-homeostasis regulation. They do not directly test the CDP-choline reaction defined by GO:0047493 or establish ceramide biosynthesis merely through consumption.
- PMID:38388831: 2024 human cryo-EM and catalytic study emphasizes CPE chemistry and gain of SMS function; full wild-type residual-activity controls require focused adjudication.
- PMID:33621517: Full primary study: purified human ΔSAM SMSr hydrolyzes several glycerophospholipids; full-length human protein in COS-7 immunoprecipitates has PAP/PI-PLC activity with catalytic-mutant controls.
- PMID:24259670: Direct apoptosis-focused primary abstract supports acute ceramide-dependent apoptosis suppression by catalytic activity and SAM domain; added to correct the previously indirect supporting citation.
- PMID:28659495: Caspase cleavage releases the N-terminal SAM domain, but does not establish the explanation for HPA cytosolic staining or prove that substrate cleavage accelerates apoptosis.

PAINT: {'family': 'PTHR21290', 'nodes': ['PTN000480004', 'PTN000480007'], 'finding': 'Current ancestral MF/CC/BP assertions checked. Target human SAMD8 is valid experimental descendant evidence for ceramide biosynthesis; its self-inclusion is not circular.'}

All 22 rows were assessed, including experimental, electronic, negated and old proposed entries. Source annotation fields and row counts remain unchanged. Remaining questions are recorded in `projects/IBA_REVIEW/rereview-2026-09-20/receptor-and-lipid-claims.yaml`; coordinated reports will be assessed critically when available.

Corrected the source metadata of the remaining old reviewer-authored NEW proposal to IMP/PMID:24259670. Actual GOA rows are unaffected.

## 2026-09-21 reaction-donor and completed-report follow-up

The existing broad GO:0016780 core already matches PE-to-ceramide transfer. No frozen source row asserts GO:0002950; the report recommendation to add/upgrade that CDP-ethanolamine/CMP reaction is rejected. GO:0047493 now changes UNDECIDED to MODIFY (GO:0016780) because the actual source SMS reaction uses a phospholipid donor/DAG, not CDP-choline/CMP. The old CPE ontology proposal now states the PE donor explicitly and has an exact primary quote. All 22 source/proposal objects remain unchanged outside review fields.

Read the completed report and its CSV/HTML/PDF, rejecting its mutant-only Golgi claim and unverified pairwise-tree explanation. Saved actual Q96LT4 leaf PTN002501711 lineage: it descends from PTN000480004/000480005 through PTN000480086; PTN000480007 in the older shorthand is not on this target path. Details, live GO definitions and full response hash are in `SAMD8-reaction-donor-check.json`.

Full PMID:40998032 adds human observational coexpression and mouse conditional PE/SPT regulatory work. Full PMID:34332077 adds recombinant human CPE/PE-PLC positives and condition-specific negative SM assays, with conflicting broader hydrolysis relative to 33621517. These were missing from the report. Updated description/core/references distinguish human association from mouse interventions and avoid a claimed direct binary SPT switch. The complete critique and remaining primary/curator follow-ups are in `SAMD8-report-assessment.md`. No new provider request or redundant NEW row was added.

## 2026-12-23 RHEA:36079 term request (PE-dependent CPE synthase)

**Reaction.** RHEA:36079, N-acylsphing-4-enine + 1,2-diacyl-sn-glycero-3-phosphoethanolamine = N-acylsphing-4-enine 1-phosphoethanolamine + 1,2-diacyl-sn-glycerol. Staged in `projects/RHEA/rhea2go.sssom.yaml` as `sssom:NoTermFound`, with the comment that GO:0002950 looks right by label but is the CDP-ethanolamine/CMP reaction.

**Backer choice.** SAMD8 backs the request, not SGMS1 or SGMS2.
- CPE synthesis is SAMD8's main transferase activity. UniProt Q96LT4 gives the RHEA:36079 Reaction line `ECO:0000269|PubMed:38388831`, and gives the sphinganine (RHEA:42136) and phytoceramide (RHEA:42148) variants `ECO:0000269|PubMed:19506037`.
- The PMID:38388831 abstract (cached abstract-only) says "SMSr possesses ceramide phosphoethanolamine synthase activity" and describes PE-PLC hydrolysis followed by "transfer of the phosphoethanolamine moiety to ceramide".
- PMID:19506037 shows that the activity is PE-dependent and not CDP-ethanolamine-dependent.
- In SGMS1 and SGMS2 the same reaction is a secondary activity beside sphingomyelin synthase activity. Both reviews already MODIFY their GO:0002950 rows to GO:0016780 "pending a term". SGMS2 also has its own `proposed_new_terms` entry for the same activity under a different name ("phosphatidylethanolamine:ceramide ethanolaminephosphotransferase activity"). I left both reviews unedited. A follow-up could align the SGMS2 name with this request and add the NTR to the SGMS1/SGMS2 GO:0002950 MODIFY rows as a non-core activity.

**Gap check.** Run on the go-edit.obo snapshot (go-ontology origin/master 1fa35227b, 2026-12-08), with plain `grep` on the read-only file.
- `RHEA:36079`, `RHEA:36080`, `RHEA:42136`, `RHEA:42148`, `RHEA:42128`, `RHEA:42144`: 0 hits each.
- EC: UniProt gives only `EC=2.7.8.-`. In the snapshot, `EC:2.7.8.-` appears only on GO:0016780, the class term.
- Names matching "ceramide phosphoethanolamine" or "ethanolaminephosphotransferase":
  - GO:0002950 ceramide phosphoethanolamine synthase activity. Its definition is "an N-acyl-sphingoid base + CDP-ethanolamine = an N-acyl-sphingoid 1-phosphoethanolamine + CMP + H+" (EC:2.7.8.48; RHEA:45896 exact, RHEA:45892 narrow).
  - GO:0004307 ethanolaminephosphotransferase activity. This is the CDP-ethanolamine + DAG reaction.
  - Process terms for CPE metabolism.
  - None of these is the PE-donor reaction.
- Definitions naming phosphatidylethanolamine together with ceramide: 0 hits.
- **Positive control.** `RHEA:18765` (the PC-dependent SMS reaction) returns GO:0033188 sphingomyelin synthase activity, `xref: RHEA:18765 {source="skos:exactMatch"}`. The search method finds a term when one exists.

**Proposal.** I extended the existing `proposed_new_terms` entry "phosphatidylethanolamine-dependent ceramide phosphoethanolamine synthase activity".
- **Definition.** Rewritten to the generic N-acyl-sphingoid base reaction, in the left-to-right direction that UniProt gives.
- **Parent.** GO:0016780 phosphotransferase activity, for other substituted phosphate groups. In the snapshot its is_a chain is GO:0016772, then GO:0016740, then GO:0003824. Nothing in that chain would be wrongly inherited. The closest siblings are GO:0033188 and GO:0002950, both direct is_a children of GO:0016780.
- **Mapping.** `skos:narrowMatch` to RHEA:36079. The term covers any ceramide acceptor, and SAMD8 has experimental dihydroceramide and phytoceramide reactions as well, so the sphing-4-enine reaction is narrower than the term. This follows the GO:0002950 pattern, which has an exact match to a generic reaction and a narrow match to another.

**Rows revisited.**
- GO:0047493 (IBA, MODIFY): I added the NTR as a second replacement beside GO:0016780, and added the UniProt Reaction line and a PMID:38388831 quote.
- GO:0016780 (IEA, InterPro, ACCEPT): kept. The family signature cannot tell the PC donor from the PE donor, so GO:0016780 is as precise as that row's evidence allows.
- Core function 1: now `proposed_molecular_function` = the NTR, with `directly_involved_in` GO:0006665 (an ACCEPTed row) and location GO:0005789 ER membrane (ACCEPTed IDA/TAS/IEA rows).
- I made no other row changes. The cellular-component judgement is unchanged: the ER membrane is accepted, the minor Golgi pool is kept as non-core, and plasma membrane and HPA cytosol are left UNDECIDED.
