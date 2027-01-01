# EMC7 (Q9NPA0) review notes

## Identity and structure
EMC7 (Endoplasmic reticulum membrane protein complex subunit 7; synonyms C11orf3, C15orf24, HT022, UNQ905/PRO1926) is a 242-aa **single-pass type I membrane protein** of the ER and a constitutive subunit of the **ER membrane protein complex (EMC)**.

- Topology (from UniProt FT, PMID:32439656): signal peptide 1-23 (cleaved after Ser-23), **lumenal domain 24-159**, single transmembrane helix 160-180, cytoplasmic tail 181-242 (with a disordered/low-complexity C-terminus 217-242).
  - [source: file:human/EMC7/EMC7-uniprot.txt "TOPO_DOM 24..159"], [source: file:human/EMC7/EMC7-uniprot.txt "Lumenal"], [source: file:human/EMC7/EMC7-uniprot.txt "TRANSMEM 160..180"].
- The lumenal portion forms a **beta-sandwich** ("Beta_sandwich_EMC7", Pfam PF09430 EMC7_beta-sandw; SUPFAM "Starch-binding domain-like"). This carbohydrate-binding-like fold is the basis of the IEA carbohydrate binding annotation, but there is no evidence EMC7 actually binds carbohydrate; the fold is structural.
  - [source: file:human/EMC7/EMC7-uniprot.txt "Beta_sandwich_EMC7"], [source: file:human/EMC7/EMC7-uniprot.txt "Starch-binding domain-like"].
- Belongs to the EMC7 family. [source: file:human/EMC7/EMC7-uniprot.txt "Belongs to the EMC7 family."]

## Core role: EMC complex membership + ER membrane localization
EMC7 is one of ~9 subunits of the EMC, a conserved **co- and post-translational transmembrane-domain insertase/chaperone** of the ER that inserts newly synthesized membrane proteins energy-independently.

- EMC complex membership: [source: file:human/EMC7/EMC7-uniprot.txt "Component of the ER membrane protein complex (EMC)."]; experimentally identified in the EMC by affinity proteomics [PMID:22119785] and present in cryo-EM EMC structures [PMID:32439656, PMID:32459176].
- Subcellular location: [source: file:human/EMC7/EMC7-uniprot.txt "Endoplasmic reticulum membrane"]; [source: file:human/EMC7/EMC7-uniprot.txt "Single-pass type I membrane protein"].
- EMC function (whole-complex): [source: file:human/EMC7/EMC7-uniprot.txt "enables the energy-independent insertion into endoplasmic reticulum membranes of newly synthesized membrane proteins"]; required for cotranslational insertion of multipass membrane proteins and post-translational insertion of tail-anchored (TA) proteins [source: file:human/EMC7/EMC7-uniprot.txt "required for the post-translational insertion of tail-anchored/TA proteins in endoplasmic reticulum membranes"].

## EMC7 is a LUMENAL, NON-CATALYTIC subunit
The catalytic insertase machinery (hydrophilic vestibule) is formed by **EMC3 and EMC6** in the membrane (PMID:32439656 abstract: "occurs via an enclosed hydrophilic vestibule within the membrane formed by the subunits EMC3 and EMC6"). EMC7's bulk is a lumenal beta-sandwich plus one TM helix; it is a peripheral/architectural subunit, not the catalytic core.

Therefore for EMC7:
- **CORE = EMC complex membership (GO:0072546) + ER membrane (GO:0005789).**
- The insertase **molecular function** annotations (GO:0032977 membrane insertase activity, `contributes_to`) and the **BP** insertion terms (GO:0045050, GO:0071816) describe the whole-complex activity to which EMC7 contributes; they are correct (note `contributes_to` qualifier is appropriate for a complex member) but the insertase MF should NOT be elevated to EMC7's own core catalytic function. Keep BP insertion terms as genuine EMC-mediated processes EMC7 is involved in.

## protein binding (GO:0005515, IPI) entries
Eight IPI protein-binding annotations from interactome/IntAct screens. Per CLAUDE.md, bare `protein binding` is uninformative -> KEEP_AS_NON_CORE. Partners are recorded in the UniProt IntAct block and in the goa WITH/FROM column:
- PMID:28514442 -> PDIA4 (P13667). [source: file:human/EMC7/EMC7-uniprot.txt "P13667: PDIA4"]
- PMID:28734904 (Wntless interactome) -> WLS (Q5T9L3-1). [source: file:human/EMC7/EMC7-uniprot.txt "Q5T9L3-1: WLS"]
- PMID:31286866 (Wntless splicing/PPI) -> WLS (Q5T9L3-1). [source: file:human/EMC7/EMC7-uniprot.txt "Q5T9L3-1: WLS"]
- PMID:32296183 (HuRI binary interactome) -> CYSRT1 (A8MQ03), NOTCH2NLC (P0DPK4), KRTAP5-9 (P26371), KRTAP1-1 (Q07627), MEOX2 (Q6FHY5), KRTAP5-2 (Q701N4). [source: file:human/EMC7/EMC7-uniprot.txt "A8MQ03: CYSRT1"]
- PMID:33961781 (BioPlex) -> PDIA4 (P13667). [source: file:human/EMC7/EMC7-uniprot.txt "P13667: PDIA4"]

WLS (Wntless) is itself an EMC substrate/client, so the WLS interactions plausibly reflect EMC client engagement; the HuRI keratin-associated-protein hits are likely sticky binary Y2H artifacts. None elevate to core; all KEEP_AS_NON_CORE.

## carbohydrate binding (GO:0030246, IEA InterPro)
From the SUPFAM "Starch-binding domain-like"/carbohydrate-binding-like fold (IPR013784). This is a fold-homology electronic inference with no experimental support; EMC7 is not known to bind carbohydrate. Over-propagated IEA -> MARK_AS_OVER_ANNOTATED (or REMOVE-candidate). Using MARK_AS_OVER_ANNOTATED to be conservative.

## membrane (GO:0016020, IDA/NAS)
Generic "membrane" — correct but less informative than ER membrane (GO:0005789). KEEP_AS_NON_CORE / MODIFY to ER membrane is debatable; the IDA (PMID:22119785) is real but generic. Keep as non-core (parent of the specific ER membrane term).

## Annotation tally (21 in goa, deduped from goa.tsv rows 2-28; stub has 21 entries)
- EMC complex (GO:0072546): IBA, IPI (PMID:32439656), IDA (PMID:22119785) — all ACCEPT (CORE).
- ER membrane (GO:0005789): IEA, NAS (PMID:29242231), EXP (PMID:22119785), IDA (PMID:32439656) — ACCEPT (CORE).
- carbohydrate binding (GO:0030246): IEA — MARK_AS_OVER_ANNOTATED.
- protein binding (GO:0005515) x6 IPI rows in stub — KEEP_AS_NON_CORE.
- membrane insertase activity (GO:0032977) x2 IMP contributes_to — KEEP_AS_NON_CORE (whole-complex MF; EMC7 non-catalytic, contributes_to qualifier appropriate).
- protein insertion by stop-transfer (GO:0045050) IDA + 2x IMP — ACCEPT (EMC process; non-core relative to complex membership but a genuine function).
- tail-anchored insertion (GO:0071816) IDA — ACCEPT (EMC process).
- membrane (GO:0016020) IDA + NAS — KEEP_AS_NON_CORE (generic).

## References to verify
All EMC mechanism papers (29242231, 29809151, 30415835, 32439656) have cached full text (32439656 abstract-only). Interaction papers all cached. Per guidelines, do not REMOVE experimental IMP/IDA/IPI just because a cached abstract foregrounds the whole complex; these are complex-member annotations and are appropriate.

## Falcon deep-research findings (incorporated 2026-06)
- EMC7-specific substrate-capture role: EMC7 contributes conserved hydrophobic cytosolic loops (and a C-terminal amphipathic helix) beneath the EMC hydrophilic vestibule that transiently capture incoming substrate TMDs; hydrophobicity (not exact sequence) matters "A selectivity filter in the ER membrane protein complex limits protein misinsertion at the ER" (PMID:37199759). PMID verified via PubMed.
- EMC7 confirmed as a type I single-pass subunit (lumenal N-terminus, cytosolic C-terminus) by protease-protection, and is experimentally required for biogenesis of the tail-anchored client squalene synthase (SQS) [PMID:37199759]. This is the most direct EMC7-specific functional evidence and now also added to the core_function supported_by.
- Post-translational topology rectification: EMC inserts terminal/C-terminal TMDs of multipass proteins after ribosome-Sec61 release, estimated to apply to ~250 human multipass proteins; expands EMC-dependent processes EMC7-containing complexes participate in (complex-level) "EMC rectifies the topology of multipass membrane proteins" (PMID:37957425). PMID verified.
- Non-canonical organelle tethering: EMC7 (with EMC4) tethers ER to late endosomes during SV40 polyomavirus entry; the cytosolic C-terminal tail binds Rab7, and EMC7/EMC4 bind ER SNARE syntaxin-18 (Stx18); EMC7 depletion blocks SV40 infection "Selective EMC subunits act as molecular tethers of intracellular organelles exploited during viral entry" (PMID:32111841). PMID verified. This is an EMC7-specific (cytosolic-tail-mediated) function distinct from insertase activity.
- ER-mitochondria contact role: in the EMC-VDAC1 cryo-EM structure, EMC7's TMH becomes ordered upon VDAC1 binding and forms ~one-third of the EMC-VDAC1 interface at mitochondria-ER contact sites "Structural insights into human EMC and its interaction with VDAC" (PMID:38517390). PMID verified (Aging Albany NY 2024).
- Authoritative review framing (Hegde 2022) places EMC7 contributing a TMH and cytosolic loops to the dynamic front subdomain near the EMC3/EMC6 catalytic vestibule; non-catalytic architectural/regulatory subunit "The Function, Structure, and Origins of the ER Membrane Protein Complex" (PMID:35287476). PMID verified.
- Note (not added to YAML): a 2024 sickle-cell GWAS reports a genome-wide-significant HbF locus at 15q14 "near EMC7" (rs8182015), but the authors caution proximity does not establish EMC7 causality; left out of annotations as it does not establish EMC7 function.
