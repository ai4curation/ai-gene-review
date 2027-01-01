# CACNG3 (TARP gamma-3, O60359) research notes

## Summary

CACNG3 encodes TARP gamma-3, a 315-residue four-pass transmembrane protein of the
PMP-22/EMP/MP20/claudin superfamily (CACNG subfamily; InterPro IPR008368, Pfam PF00822).
It was named as a "neuronal voltage-gated calcium channel gamma subunit" by homology to
CACNG1 and stargazin when cloned (PMID:10221464, PMID:10613843), but the functional work
since 2003 places it among the type Ia transmembrane AMPA receptor regulatory proteins
(TARPs: gamma-2/stargazin, gamma-3, gamma-4, gamma-8). TARPs co-assemble with the
pore-forming GluA subunits, promote AMPAR surface delivery and synaptic targeting, and
slow AMPAR deactivation and desensitization. The C terminus of human CACNG3 ends in
...RRTTPV, a class I PDZ ligand like that of stargazin.

Almost all functional evidence is from rat or mouse protein. Direct human evidence is
limited to expression and localization (PMID:14505496): human gamma-3 transfected into
COS-7 cells is largely at the plasma membrane with an intracellular C terminus, mRNA is
brain-restricted (cerebral cortex, amygdala, hippocampus, caudate/putamen), and in human
hippocampus the protein is in the soma and proximal dendrites of pyramidal and dentate
granule cells.

## Key papers

- PMID:12771129 (Tomita 2003, J Cell Biol; rat cDNAs, rat and mouse brain/neurons). Defines
  the TARP family. Rat gamma-3 (GFP-tagged) rescues AMPA currents in stargazer mouse
  cerebellar granule cells [source: PMID:12771129 "stargazin (STG), γ-3, γ-4, and γ-8 restore AMPA-type glutamate-evoked responses"]. AMPAR subunits co-IP with gamma-3 from adult cerebral
  cortex; gamma-3 associates with GluR2 at the PSD in cross-linked PSD fractions [source: PMID:12771129 "γ-3 does indeed associate at the PSD with GluR2 but not with CaMKII"]. gamma-3 highest in cortex.
- PMID:14505496 (Moss 2003, BMC Neurosci; HUMAN). Human gamma-3 at plasma membrane in COS-7;
  C terminus intracellular; brain-restricted mRNA; IHC of human hippocampus (pyramidal and
  granule cell somata, early dendrites); very weak in cerebellum. gamma-3 not tested on
  CaV2.1; gamma-2 and gamma-4 had no effect on CaV2.1/beta4 currents.
- PMID:18304748 (Kott 2009; rat gamma-3 with rat GluR1 in oocytes). All TARPs increase
  agonist potency; gamma-2 and gamma-3 form one functional subgroup; TARPs (except gamma-4)
  reduce NASP block and increase Ca2+ permeability. Abstract only.
- PMID:17880894 (Milstein 2007) and PMID:17880893 (Cho 2007): TARP isoforms differentially
  slow AMPAR deactivation/desensitization; abstracts do not single out gamma-3. Rat IDA
  rows for regulation of AMPA receptor activity cite PMID:17880894 and PMID:19234459.
- PMID:19234459 (Soto 2009, gamma-5 paper; rat TARPs incl. gamma-3 used as comparators).
- PMID:37704721 (Zhang 2023 Nature; rat GluA1 + rat gamma-3). Cryo-EM of GluA1 homotetramer
  fully occupied by four gamma-3 subunits; gamma-3 extracellular loops contact the LBD.
- PMID:18753375 (Menuz 2008; mouse). gamma-2/gamma-3 double KO ataxic; gamma-2 and gamma-3
  are redundantly required for synaptic targeting and kinetics of AMPARs in cerebellar Golgi
  cells; they also influence AMPAR subunit composition.
- PMID:18634809 (Menuz 2009; mouse). gamma-3/4/8 triple KO viable; gamma-2/3/4 triple KO lethal
  at birth. Redundancy.
- PMID:18341993 (Matsuda 2008; mouse). AP-4 mu4 binds TARPs; AP-4 loss or disrupting the
  AP-4/TARP interaction mislocalizes AMPARs to axons (somatodendritic sorting). Basis of
  mouse IMP protein targeting / intracellular protein localization / somatodendritic rows.
- PMID:15001777 (Tomita 2004; rat). TARPs stable at plasma membrane while AMPARs are
  internalized; glutamate binding dissociates AMPARs from TARPs. Basis of rat PDZ binding,
  dendrite and excitatory synapse IDA rows (per QuickGO). Argues against the Reactome
  endocytic vesicle membrane row for TARPs.
- PMID:11441000 (Kang 2001; rabbit brain). gamma-2 and gamma-3 co-sediment and co-IP with
  neuronal Ca2+ channel subunits; gamma-2 reduces CaV2.1/2.2 currents. Only biochemical
  evidence for gamma-3 in a VGCC complex; not human; the channel role remains disputed
  (PMID:14505496).
- PMID:12151514 (Zhang 2002; mouse). Stargazer (Cacng2) thalamic neurons have larger LVA and
  HVA Ca2+ currents. This is the mouse Cacng2 IMP annotation to voltage-gated calcium
  channel activity that seeds the IBA; it describes stargazin as a regulatory subunit, i.e.
  at most channel regulation, not channel activity.
- PMID:10221464 (Black & Lennon 1999). Cloning of human gamma-2/gamma-3 cDNAs; "putative"
  calcium channel subunits. Basis of all three NAS rows (VGCC activity, VGCC complex, calcium
  ion transport). No function tested.
- PMID:10613843 (Burgess 1999). Identification of CACNG3 by genome evolution models. No function.
- PMID:17264864 (Everett 2007). Linkage/association of CACNG3 region with childhood absence
  epilepsy; no coding variants. Disease association only.
- PMID:41483619 (2026, Int Immunopharmacol). CACNG3 expression decreased in AD brain;
  bioinformatic plus unspecified cell experiments. Low quality for function.
- PMID:22632720, PMID:19265014 (Schwenk 2012, 2009; rat proteomics): TARPs are core AMPAR
  auxiliary subunits (abstracts do not name gamma-3 specifically).

## Annotation verdicts (reasoning)

- Voltage-gated calcium channel activity (IBA, NAS): REMOVE. TARP gamma-3 has no pore; the
  name is historical. IBA seed is mouse Cacng2 IMP (PMID:12151514), which shows altered Ca
  currents in a regulatory-subunit mutant, i.e. regulation. PANTHER unreachable.
- Calcium ion transport (IEA InterPro, NAS) and calcium ion transmembrane transport (IEA from
  GO:0005245): REMOVE; follow from the wrong channel-activity premise.
- Voltage-gated calcium channel complex (NAS): KEEP_AS_NON_CORE (rabbit co-IP only; disputed).
- Channel regulator activity (IBA): ACCEPT (AMPAR gating modulation, rodent evidence).
- NEW: neurotransmitter receptor regulator activity (GO:0099602), ISS from rat Q8VHX0. The GO
  definition explicitly includes changes in desensitization rate and ion selectivity, which is
  what TARPs do to AMPARs. Not in GOA for any TARP (comparator: CACNG2, CACNG4, CACNG8 carry
  channel regulator activity IBA and GO:0005246 rows); proposed as the receptor-side view.
- AMPA glutamate receptor complex (IBA, IEA, ISS): ACCEPT, core.
- Regulation of AMPA receptor activity (ISS): ACCEPT, core.
- Neurotransmitter receptor localization to postsynaptic specialization membrane (IEA): ACCEPT, core.
- Postsynaptic density membrane (IBA, IEA), glutamatergic synapse (IEA): ACCEPT.
- Plasma membrane (IEA, TAS x2): ACCEPT; human COS-7 data.
- Membrane (IEA), organelle (IEA ARBA), intracellular protein localization (IEA, ISS): TOO_GENERAL.
- Protein targeting (IEA, ISS), somatodendritic compartment (IEA, ISS), dendrite (IEA),
  excitatory synapse (IEA), Schaffer collateral-CA1 synapse (IEA), PDZ domain binding (IEA),
  ionotropic glutamate receptor binding (IEA), positive regulation of synaptic transmission,
  glutamatergic (IBA), postsynaptic neurotransmitter receptor diffusion trapping (IBA),
  transmission of nerve impulse (IBA): KEEP_AS_NON_CORE.
- Endocytic vesicle membrane (Reactome TAS): MARK_AS_OVER_ANNOTATED (PMID:15001777).

## Reactome

- R-HSA-416320 (Trafficking of GluR1-containing AMPA receptors): cached summary is about GluR1
  phosphorylation and synaptic delivery; does not name TARPs. CACNG3 is presumably a member of
  a TARP set in the event participants; cannot verify the participant list offline.
- R-HSA-5682794 (LGI1 binds ADAM22 and ADAM23): cached summary names stargazin as the TARP
  in the LGI1-ADAM22-PSD95 complex; CACNG3 presumably enters through a TARP set.

## Affinage

Thin: two citations (Burgess 1999 identification; 2026 AD paper). Omits all TARP/AMPAR
literature, so it misses the gene's actual function; empty grounding. Its narrative claim
that the channel-modulatory function "has not been characterized" is true only for VGCCs and
for the human protein.

## Open questions

- Does human gamma-3 modulate human AMPARs as rat gamma-3 does (no human functional data)?
- Does gamma-3 genuinely associate with any VGCC in human brain?
- UniProt FUNCTION "Thought to stabilize the calcium channel in an inactivated (closed) state"
  is a gamma-1-style statement with no gamma-3 evidence.
- Role of CACNG3 regulatory variants in childhood absence epilepsy (PMID:17264864).

## Independent review fixes

- **GO:0005245 IBA (REMOVE kept)**: the reason now says plainly that the PANTHER tree could not
  be fetched in this environment, and that the seed was checked in QuickGO: mouse Cacng2
  (UniProtKB:O88602, MGI:1316660) carries GO:0005245 by IMP from PMID:12151514 (assigned by
  MGI), the only experimental row behind node PTN000251098 for this term.
- **REMOVE rows on GO:0005245 (IBA, NAS), GO:0006816 (IEA) and GO:0070588 (IEA)**: besides the
  family-level closing summary of PMID:12771129, each now also quotes the gamma-3-specific
  Results sentence that gamma-3 "does indeed associate at the PSD with GluR2 but not with
  CaMKII" (verbatim in the cached full text).
- **Reactome TAS plasma membrane rows (R-HSA-416320, R-HSA-5682794)**: neither cached summary
  names gamma-3 or CACNG3. The reasons now say that the Reactome quotes do not themselves place
  CACNG3 at the plasma membrane and that the location rests on PMID:14505496 (human gamma-3 at
  the plasma membrane of transfected COS-7 cells). The cached entries hold summaries only, so
  how CACNG3 enters each event (participant set) is not visible; this replaces the "cannot
  verify offline" wording in the Reactome section above.

### Second-round review fixes (PR 8914 bot findings)

- **GO:0005245 IBA (REMOVE kept, finding 1):** the PANTHER tree is still unavailable, so an
  offline substitute was added to the reason and to the `PANTHER:PTN000251098` entry of
  `propagation_review.source_entities`: `interpro/panther/PTHR12107/PTHR12107-entries.csv` lists
  21 member proteins covering gamma-2, gamma-3, gamma-4, gamma-5, gamma-7 and gamma-8 and no
  CACNG1 (gamma-1), the family's one established voltage-gated calcium channel subunit (the gamma
  subunit of the skeletal-muscle dihydropyridine receptor). The
  seed `UniProtKB:P62955` on the sibling GO:0016247 row for the same node is human CACNG7
  (gamma-7), not gamma-1, so the obvious counter-argument - that a real calcium-channel gamma
  subunit in the family could legitimately seed channel activity - does not appear to hold. On
  this reading the node's channel-activity IBD may have no genuine channel-subunit seed at all,
  only the mouse Cacng2 IMP. Stated as a lead, not a demonstration: entries.csv is a
  representative-entry subset, so gamma-1's absence from it does not show its absence from the
  tree. The file is cited with a verbatim row as `supporting_text` and added to
  `additional_reference_ids` and to `references`, following the practice in genes/human/KAT2A,
  genes/EMENI/sec11 and genes/CANAL/LYS1. The `missing_tree_evidence` validation warning stays.
- **GO:0005891 NAS (finding 2):** added a `WRONG_REFERENCE` source defect (UNIPROT, slot
  DB:Reference, `requested_change: CHECK`, confidence PROBABLE) repointing the row from
  PMID:10221464 to PMID:11441000, so the row and the `reference_review` for PMID:10221464
  (correctness: MISCITED) agree: the row is kept only on the rabbit co-IP in PMID:11441000, while
  the reference it is keyed to reports no biochemistry. Verdict unchanged (KEEP_AS_NON_CORE).
- **record_section (finding 4):** backfilled with `ai-gene-review backfill-record-sections`; three
  UniProt quotes now carry their section (CC:SUBCELLULAR LOCATION x2, CC:FUNCTION).
