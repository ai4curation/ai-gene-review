# CCL21 (C-C motif chemokine 21; SLC, 6Ckine, Exodus-2, TCA4) curation notes

- UniProtKB: O00585 (134 aa; signal peptide 1-23; mature chain 24-134; C-terminal basic extension 98-134)
- PANTHER: PTHR12015 (SMALL INDUCIBLE CYTOKINE A) / PTHR12015:SF72 (C-C MOTIF CHEMOKINE 21)
- Pathway term: GO:0038120 CCL21-activated CCR7 signaling pathway (child of GO:0038118 C-C chemokine
  receptor CCR7 signaling pathway and GO:0038116 chemokine (C-C motif) ligand 21 signaling pathway;
  verified in OLS and the local GO build).
- Campaign: LIGANDS_IN_SIGNALING; companion of the CCL19 review (genes/human/CCL19) and of the
  CCR7 review done in the same slice.

## Literature search (manual; no deep-research provider available)

PubMed queries run 2026-11-24/28: "CCL21 glycosaminoglycan" (38 hits; titles screened, 12 abstracts
read), "CCL21 heparan sulfate C-terminus" (0), "Förster R[Author] CCR7 1999 Cell", plus every
GOA-cited PMID and the mouse Ccl21a (P84444) source papers behind the ISS rows, found by listing
P84444 experimental annotations in QuickGO (PMID:12200351, 15845453, 12609829, 27400149, 9507024).

## Ligand and receptor

- Cloned as SLC, a highly basic CC chemokine with a unique C-terminal extension
  [source: PMID:9235955 "has a unique carboxyl-terminal extension of about 30 amino acids which contains two extra cysteine residues"]; lymphocyte-specific chemoattractant [source: PMID:9235955 "this novel chemokine was not chemotactic for monocytes or neutrophils, suggesting that it is specific for lymphocytes"].
  Independently cloned as Exodus-2 [source: PMID:9300671 "It selectively stimulated the chemotaxis of T-lymphocytes and was preferentially expressed in lymph node tissue"].
- High-affinity functional CCR7 ligand [source: PMID:9507024 "SLC is a high affinity functional ligand for chemokine receptor 7 (CCR7)"]; shares CCR7 with CCL19 [source: PMID:9507024 "SLC and ELC were essentially equivalent in terms of cross desensitization in calcium mobilization via CCR7"].
- Human CCL21 is not a CXCR3 ligand (mouse Ccl21 is) [source: PMID:10201891 "human CC chemokine 6Ckine is not a ligand for the human or mouse CXC chemokine receptor CXCR3"].
- Expressed in HEV, T zones and lymphatic endothelium; attracts naive T cells and triggers
  beta2-integrin firm adhesion [source: PMID:9419363 "SLC induces firm adhesion of naive T lymphocytes via beta2 integrin binding to the counter receptor, intercellular adhesion molecule-1"].
- Biased agonism relative to CCL19: equal G protein activation, little desensitization or
  beta-arrestin recruitment [source: PMID:15054093 "only activation by CCL19, not CCL21, promotes robust desensitization of endogenous CCR7"].
- NMR structure: monomer; CCR7 N-terminus binds the chemokine domain [source: PMID:22221265 "Chemical shift mapping indicates that the CCR7 N-terminus binds to the N-loop and third β-strand of CCL21's chemokine domain"].
- Atypical receptor ACKR4 (CCX-CKR) binds and scavenges CCL21 [source: PMID:23341447 "recruitment of β-arrestins to CCX-CKR in response to CCL19, CCL21, and CCL25"].

## Glycosaminoglycan binding (C-terminal tail)

- Human CCL21 binds heparin through its C-terminal extension [source: PMID:27338641 "Deletion of this extended C-terminus reduces CCL21's affinity for heparin"]; CCL21 binds a sulfated heparin hexasaccharide
  strongly where CCL19 does not [source: PMID:18030990 "CCL21) strongly bind to a hexasaccharide containing the GlcNSO3(6-OSO3)-IdoA(2-OSO3) repeating unit, CCL19 does not bind"].
- In mouse skin, interstitial CCL21 is immobilised on heparan sulfate and forms haptotactic gradients
  guiding DCs to lymphatics [source: PMID:23329049 "Interstitial CCL21 is immobilized to heparan sulfates"];
  lymphatic endothelial heparan sulfate is, however, dispensable for gradient shape (PMID:33717158),
  so the in vivo anchor is not settled.
- Plasmin cleaves the tail, releasing soluble CCL21 [source: PMID:27301418 "plasmin cleaves surface-bound CCL21 to release the C-terminal peptide responsible for CCL21 binding to glycosaminoglycans"].
- Decision: NEW heparin binding (GO:0008201, IDA PMID:27338641) as a core-adjacent molecular function;
  heparan sulfate binding (GO:1904399) is the physiologically relevant term but human data are with
  heparin; mouse in vivo data are not on this gene product.

## Key curation decisions

1. MF: chemokine activity (GO:0008009) core ligand activity (campaign decision 1). CCR7 chemokine
   receptor binding (ISS), CCR chemokine receptor binding (IBA) and the ARBA chemokine receptor binding
   row are MODIFY to chemokine activity (decision 4). ACKR4 binding (IDA, PMID:23341447) KEEP_AS_NON_CORE
   (non-signalling scavenger receptor), as in the CCL19 review.
2. BP: GO:0038120 accepted as the core pathway; the ISS GO:0038116 parent row is MODIFY to it.
   Generic cell-cell signaling TAS (PMID:9235955, receptor not yet known) MODIFY to chemokine-mediated
   signaling pathway. Chemotaxis rows refined to T cell / lymphocyte / myeloid DC / neutrophil chemotaxis.
3. REMOVE: 16 bare protein binding rows (PDPN, chemokine heterodimer screen, HuRI, JPH3 Y2H);
   eosinophil chemotaxis IBA (CCL21 is lymphocyte-specific; no CCR7 on eosinophils).
4. Mouse ISS rows describing indirect T-cell outcomes of DC maturation (immunological synapse,
   T cell costimulation, glycoprotein biosynthesis, receptor-mediated endocytosis) MARK_AS_OVER_ANNOTATED;
   cellular response to chemokine and cellular response to PGE2 are the responding cell's processes,
   MARK_AS_OVER_ANNOTATED. Both dendrite-assembly rows from PMID:12200351 MARK_AS_OVER_ANNOTATED: CCL21
   only modestly and late induced extension and antagonised CCL19 at high dose in a DC line.
5. Obsolete GO:0033630 (replaced_by GO:0045785) and mesangial cell-matrix adhesion MODIFY to positive
   regulation of cell-matrix adhesion (GO:0001954): the data are adhesion of CCR7+ mesangial cells to
   fibronectin, which CCL21 stimulates.
