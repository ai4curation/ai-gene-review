# SLC4A1 (Band 3 / AE1, UniProt P02730) — curation notes

## Summary of function

SLC4A1 encodes Band 3 (Anion Exchanger 1, AE1), the founding member of the SLC4
bicarbonate-transporter family. It is a polytopic integral membrane glycoprotein
(911 aa; 14 TM segments in the C-terminal membrane domain, residues ~404–911)
with a large N-terminal cytoplasmic domain (residues 1–403). Two roles:

1. **Transport.** The membrane domain carries out electroneutral, sodium-independent
   1:1 exchange of chloride for bicarbonate across the membrane
   (Cl⁻(out)/HCO₃⁻(in) ⇌ Cl⁻(in)/HCO₃⁻(out)). In erythrocytes this underlies the
   "chloride shift" (Hamburger shift) of CO₂ transport; in kidney α-intercalated
   cells (the N-terminally truncated kAE1 isoform) it provides basolateral
   bicarbonate exit required for urinary acidification.
2. **Structural anchor.** The cytoplasmic domain tethers the spectrin–actin
   membrane skeleton to the lipid bilayer by binding ankyrin-1 (ANK1), and binds
   protein 4.2 (EPB42), protein 4.1R, glycolytic enzymes (GAPDH, aldolase) and
   deoxyhemoglobin. Band 3 is the central component of the erythrocyte ankyrin-1
   complex. This confers erythrocyte membrane mechanical stability and biconcave
   shape.

Band 3 is a dimer in solution and a mixture of dimers/tetramers in the membrane
[UniProt CC:SUBUNIT]. It carries the Diego, Swann, Froese and Wright blood group
antigens, and is a receptor for *Plasmodium* merozoite invasion.

Disease: loss/dysfunction causes hereditary spherocytosis type 4 (SPH4),
Southeast Asian ovalocytosis (SAO; the 400–408 deletion), cryohydrocytosis (CHC),
and autosomal dominant/recessive distal renal tubular acidosis (DRTA1/DRTA4).

## Key evidence (provenance)

- Dual transporter + structural role:
  [source: file:human/SLC4A1/SLC4A1-uniprot.txt "Functions both as a transporter that mediates electroneutral anion exchange across the cell membrane and as a structural protein"] (CC:FUNCTION)
- Cl⁻/HCO₃⁻ exchange reaction:
  [source: file:human/SLC4A1/SLC4A1-uniprot.txt "Reaction=hydrogencarbonate(in) + chloride(out) = hydrogencarbonate(out) + chloride(in)"] (CC:CATALYTIC ACTIVITY)
- Erythroid/kidney transport role:
  [source: PMID:28387307 "Erythroid and kidney AE1 play a major role in HCO3- and Cl- exchange"]
- Membrane domain carries transport; cytosolic domain for protein interactions:
  [source: PMID:24121512 "These membrane proteins consist of an amino-terminal cytosolic domain involved in protein interactions and a carboxyl-terminal membrane domain that carries out the transport function"]
  and functional anion exchange measured [source: PMID:24121512 "the membrane domain of AE1 (mdAE1) efficiently mediated anion transport"]
- Kidney isoform, basolateral in α-intercalated cells:
  [source: PMID:7506871 "AE1 in the human kidney is an amino-terminally truncated form of erythroid AE1 that is restricted to the basolateral membrane domain of the acid-secreting intercalated cells of the collecting duct"]
  [source: PMID:12539048 "the polytopic chloride-bicarbonate exchanger AE1 that is normally expressed at the basolateral surface of alpha-intercalated cells in the distal nephron"]
- Ankyrin anchoring of membrane skeleton:
  [source: PMID:379653 "a fraction of band 3 is attached to the erythrocyte cytoskeleton through association with ankyrin, which in turn is bound to spectrin"]
- Ankyrin-1 complex architecture (cryo-EM):
  [source: PMID:35835865 "a core complex of ankyrin-1, the Rhesus proteins RhAG and RhCE, the band 3 anion exchanger, protein 4.2, glycophorin A and glycophorin B"]
  [source: file:human/SLC4A1/SLC4A1-uniprot.txt "Component of the ankyrin-1 complex in the erythrocyte, composed of ANK1, RHCE, RHAG, SLC4A1, EPB42, GYPA, GYPB and AQP1"] (CC:SUBUNIT)
- Stomatin positively regulates AE1 transport:
  [source: PMID:28387307 "stomatin modulates the transport activity of AE1 through a direct protein-protein interaction"]
- Kidney AE1 basolateral residency requires GAPDH:
  [source: PMID:20980406 "in the kidney, GAPDH is required for kidney AE1 to achieve stable basolateral residency"]
- Mutant transport loss (SAO/dRTA):
  [source: PMID:10926824 "Red cells with A858D/SAO had only 3% ofthe SO(4)(2-) efflux of normal cells, thelowest anion transport activity so far reported for human red cells."]
- Subunit (dimer/tetramer):
  [source: file:human/SLC4A1/SLC4A1-uniprot.txt "A dimer in solution, but in its membrane environment, it exists primarily as a mixture of dimers and tetramers"] (CC:SUBUNIT)

## Curation decisions (by term group)

- **MF transport terms**: GO:0140900 chloride:bicarbonate antiporter (the specific
  coupled activity) is the core MF; GO:0015106 bicarbonate transporter and GO:0015108
  chloride transporter are the substrate-specific facets, kept ACCEPT. The genus terms
  GO:0005452 (solute:inorganic anion antiporter — names neither solute) and GO:0008509
  (monoatomic anion transmembrane transporter) are too general once GO:0140900 is
  asserted: all five GO:0005452 rows (IDA, IEA, Reactome TAS) and the GO:0008509 rows
  are TOO_GENERAL - uniform per-term action (TOO_GENERAL judges the term, not the
  evidence), matching SLC4A3 which marks GO:0005452 TOO_GENERAL. (Reconciled per
  PR #9423 review item 1.)
- **GO:0005515 protein binding** (14 IPI rows): REMOVE per protein-binding policy
  (uninformative). Informative partners are captured by ankyrin binding, the
  ankyrin-1 complex, cytoskeletal protein binding and homodimerization terms. The
  HuRI (PMID:32296183) hits (ADAM33, BMP10, CFHR5, TMEM60) are high-throughput Y2H
  with no functional interpretation.
- **Structural/anchoring MF**: ankyrin binding (GO:0030506) ACCEPT; cytoskeletal
  protein binding (GO:0008092) TOO_GENERAL vs ankyrin binding; protein-membrane
  adaptor activity (GO:0043495) ACCEPT; protein homodimerization (GO:0042803)
  ACCEPT; hemoglobin binding (GO:0030492) KEEP_AS_NON_CORE.
- **Locations**: plasma membrane (GO:0005886), basolateral plasma membrane
  (GO:0016323), ankyrin-1 complex (GO:0170014) ACCEPT; cytoplasmic side of plasma
  membrane (GO:0009898) and cortical cytoskeleton (GO:0030863) KEEP_AS_NON_CORE;
  membrane (GO:0016020) TOO_GENERAL; cytoplasm (GO:0005737, ARBA) not ACCEPT in a
  eukaryote → KEEP_AS_NON_CORE; exosome/blood microparticle (GO:0070062/GO:0072562,
  HDA proteomics) KEEP_AS_NON_CORE.
- **GO:0030018 Z disc** (ISS from rat P23562): REMOVE — the Z disc is a sarcomere
  structure; AE1 is an erythroid/renal anion exchanger with no sarcomeric
  expression. This is an erroneous ISS propagation (recorded as source_defect).
- **Process terms**: bicarbonate transport (GO:0015701) and chloride transmembrane
  transport (GO:1902476) ACCEPT; regulation of intracellular pH (GO:0051453) and
  intracellular monoatomic ion homeostasis (GO:0006873) KEEP_AS_NON_CORE; anion
  transport (GO:0006820), chloride transport (GO:0006821) and transmembrane
  transport (GO:0055085) TOO_GENERAL (specific transports asserted).

## IBA rows (phylo PTHR11453, from SLC4A1-phylo.yaml)

All 6 IBA rows have SLC4A1 inside the seed clade, and SLC4A1 is itself a seed in 5
of 6 (not GO:0051453, seeded by AE2/paralog orthologs but target still in clade).
None are overruled. Plasma membrane, basolateral plasma membrane,
chloride:bicarbonate antiporter and bicarbonate transport IBAs are kept
(ACCEPT); transmembrane transport IBA is TOO_GENERAL; regulation of intracellular
pH IBA is KEEP_AS_NON_CORE. No REMOVE/MARK_AS_OVER_ANNOTATED on any IBA, so no
tree-contradiction argument is needed.

## No NEW terms proposed

The set is comprehensive. CO₂ transport (chloride shift) is physiologically real
but band 3 performs the HCO₃⁻/Cl⁻ exchange step, already captured by bicarbonate
transport; CO₂ itself is not the transported species. Raised as a
suggested_question (carbonic anhydrase metabolon) rather than a NEW annotation.

## Searches performed
- Read cached UniProt record (P02730, entry v285) in full.
- Read cached publications: PMID 28387307, 35835865, 26542571, 7506871, 12539048,
  379653, 14734552, 10926824, 24121512, 16669616, 20980406.
- OLS verification: GO:0043495, GO:0170014, GO:0005452 (all current, correct branch).
