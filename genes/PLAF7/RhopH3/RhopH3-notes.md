# RhopH3 notes

RhopH3 is the third single-copy subunit of the Plasmodium RhopH complex. It was
not assigned to a PANTHER family in the 2026-11-04 UniProt record for Q8I395, so
P. falciparum RhopH3 currently has no IBA rows despite strong direct evidence
for rhoptry localization, transient parasitophorous vacuole membrane
localization, host erythrocyte membrane assembly, erythrocyte invasion, and
nutrient acquisition through the RhopH/PSAC pathway.

Deep research through the Falcon/Perplexity recipe was unavailable while this
review was prepared, so the review was built manually from the existing UniProt
record and cached primary literature:

- PMID:2823136, abstract only: original 105 kDa RhopH3 antigen and rhoptry
  localization by Western blotting and immunoelectron microscopy.
- PMID:21175202, abstract only: MSP1-associated merozoite-surface complex
  containing RhopH3, CLAG9 and RAP1; RhopH3 binds human erythrocytes and
  anti-RhopH3 blocks merozoite invasion.
- PMID:25157665: RhopH3-C binds the human erythrocyte band 3 5ABC region, binds
  MSP1-19, forms a ternary complex, and inhibits 3D7 invasion.
- PMID:28221136: conditional RhopH3 knockdown impairs erythrocyte invasion and
  later reduces PSAC-dependent solute uptake.
- PMID:28252384: DiCre truncation of RhopH3 disrupts RhopH3/RhopH2 association,
  impairs invasion, and leaves successfully invaded parasites unable to establish
  PSAC/NPP nutrient uptake.
- PMID:33024030: mutation of RhopH3 S804 impairs rhoptry localization, RhopH3
  discharge and host erythrocyte invasion.
- PMID:33393463 and PMID:34446549: soluble RhopH cryo-EM structures showing a
  1:1:1 CLAG3/RhopH2/RhopH3 complex with RhopH3 bound to CLAG3.
- PMID:35393572: endogenous RhopH3 tracking from cytoplasmic synthesis to
  rhoptries, the nascent parasitophorous vacuole, and assembly with Clag3/RhopH2
  at the infected erythrocyte membrane.

GOA currently has no molecular-function term for the RhopH/PSAC channel role.
The review proposes `GO:0005198` structural molecule activity for RhopH3's
subunit role and `contributes_to GO:0015267` channel activity for the
host-membrane complex, mirroring the merged RhopH2 review. It keeps the channel
term broad because RhopH3 and RhopH2 are required for PSAC copy number, but the
membrane-integral pore structure is still unresolved.
