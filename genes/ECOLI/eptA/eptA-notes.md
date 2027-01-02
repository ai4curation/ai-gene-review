# eptA notes (E. coli K-12 EptA / PmrC / YjdB, UniProt P30845)

## Deep research status
Deep research could not be generated for this review: the falcon provider returned 403 (auth), perplexity is out of quota, and the claude-code provider exited 1. No `-deep-research-<provider>.md` file was written. The literature was read directly from cached publications instead. FEBA fitness data is not available for this organism.

## Function
EptA transfers phosphoethanolamine from phosphatidylethanolamine to lipid A, releasing diacylglycerol; this lipid A modification raises polymyxin resistance. [source: PMID:17362200 "Phosphatidylethanolamine serves as the phosphoethanolamine donor substrate."] [source: PMID:34843376 "EptA, the focus of this work, uses the major GPL phosphatidylethanolamine (PE) as its phospho-form donor resulting in the by-product diacylglycerol (DAG)"]

## Which lipid A phosphate? (needed for the Rhea question)
- E. coli EptA acts predominantly on the 1-phosphate; the 4'-phosphate is a second, later modification. [source: PMID:17362200 "predominantly to the 1 phosphate group, likewise occurs on the outer surface of the inner membrane"] [source: PMID:17362200 "EptA can modify the lipid A 4′ position with a second phosphoethanolamine moiety"]
- Consistent mass-spectrometry work in E. coli K-12: [source: PMID:20384697 "PmrA-activation leads to increased expression of EptA that competes for the 1-position of lipid A."] and [source: PMID:20384697 "allowing for the sequential addition of pEtN to the 1- and 4′-phosphate groups"].
- So RHEA:46900 (4'-phosphate, EC 2.7.8.43), the reaction UniProt curates on MCR-1 and MCR-2, covers only the second step for EptA. The 1-phosphate reaction RHEA:46896, the second-step reaction RHEA:46904 (1-(2-aminoethyl diphosphate) lipid A to the 1,4'-bis product) and RHEA:46900 are all EC 2.7.8.43, all with "lipid A (E. coli)". Rhea also has generic-lipid A versions without an EC (RHEA:51744 1-position, RHEA:51740 4'-position).
- The 29636432 structure/mechanism paper concerns Neisseria EptA expressed in E. coli, not the K-12 enzyme, so it is not used for position claims here. The only direct E. coli K-12 in vitro assay of EptA activity was not found in the cached literature.

## Paralogs
EptB modifies the outer Kdo [source: PMID:17362200 "EptB transfers a phosphoethanolamine moiety from phosphatidylethanolamine to the outer Kdo residue"]; EptC modifies heptose I [source: PMID:28342805 "While EptA and EptB enzymes catalyze the addition of pEtN to the Lipid A and Kdo (pEtN-Kdo-Lipid A), EptC catalyzes the pEtN addition to the Heptose I (pEtN-HeptI)."]. The IBA to GO:0009244 (core region) rests on the EptC seed P0CB39 only and is marked over-annotated.

## Gap record (AMR project, CARD ARO:3003576)
- UniProt P30845: EC is partial, `EC=2.7.-.-`; there is no `CATALYTIC ACTIVITY` / Rhea cross-reference. Function text is by similarity to A0A0H3JML2.
- Missing on the UniProt side: EC 2.7.8.43, and Rhea RHEA:46896 (1-phosphate), RHEA:46904 (second addition) and RHEA:46900 (4'-phosphate). Queried against the Rhea site on 2026-12-14.
- GO side: GO:0043838 (phosphatidylethanolamine:Kdo2-lipid A phosphoethanolamine transferase activity, is_a GO:0016780) is the EptB (outer Kdo) term by definition and source paper PMID:15795227, so it is wrong for EptA and must not receive EC 2.7.8.43 or RHEA:46900; a child of it would be wrong too. `ec2go` has only the broad `EC:2.7.8.-` to GO:0016780 and `rhea2go` has none of RHEA:46896, 46900, 46904, 51740, 51744.
- Proposed: new term "phosphatidylethanolamine:lipid A phosphoethanolamine transferase activity" (EC 2.7.8.43; RHEA:46896, RHEA:46904, RHEA:46900), parent GO:0016780, sibling of GO:0043838, covering both phosphates. The project mapping ARO:3004112 to GO:0043838 should be revisited.

## GOA rows reviewed
Plasma membrane x4 accepted; membrane IEA too general; GO:0016776 (IBA, TAS) kept as non-core; GO:0016772 too general; GO:0009244 over-annotated; GO:0009103 kept as non-core. NEW: lipid A biosynthetic process (GO:0009245, comparator EptB carries it by IDA) and response to antibiotic (GO:0046677).

## Reference caveats
PMID:12184950 (source of two TAS rows) is a proceedings front-matter record, no abstract text. PMID:16079137 gives a tentative cell-division role for YjdB from ZipA co-isolation; not adopted.
