# iaaM Candidate Review Notes

- The review target `iaaM` does not resolve as an exact UniProt gene symbol in PSEPK. The candidate reviewed here is Q88D45 / PP_4983 because its UniProt record carries the automated `tryptophan 2-monooxygenase` and auxin-pathway assignment. [source: file:PSEPK/iaaM/iaaM-uniprot.txt "RecName: Full=Tryptophan 2-monooxygenase"] (UniProt Q88D45) [source: file:PSEPK/iaaM/iaaM-uniprot.txt "OrderedLocusNames=PP_4983"]
- The PP_4983 assignment to the IAM auxin pathway is entirely automated or homology-based in UniProt: the record says `PE   3: Inferred from homology`, `Belongs to the tryptophan 2-monooxygenase family`, and `PATHWAY: Plant hormone metabolism; auxin biosynthesis.` [source: file:PSEPK/iaaM/iaaM-uniprot.txt "PE 3: Inferred from homology;"] (UniProt Q88D45) [source: file:PSEPK/iaaM/iaaM-uniprot.txt "Belongs to the tryptophan 2-monooxygenase family."] [source: file:PSEPK/iaaM/iaaM-uniprot.txt "PATHWAY: Plant hormone metabolism; auxin biosynthesis."]
- KEGG contradicts the specific iaaM call for the same locus and instead labels PP_4983 as putative amine oxidase with orthology K00274 monoamine oxidase [EC:1.4.3.4]. [KEGG ppu:PP_4983; not in our copy: NAME (GenBank) putative amine oxidase; ORTHOLOGY K00274 monoamine oxidase [EC:1.4.3.4]]
- KT2440 already contains another amino oxidase family member, PP_4155, also labeled putative amine oxidase, and a distinct lysine-pathway enzyme davB / PP_0383 assigned K00468 lysine 2-monooxygenase [EC:1.13.12.2]. [KEGG ppu:PP_4155; not in our copy: NAME (GenBank) putative amine oxidase] [KEGG ppu:PP_0383; not in our copy: SYMBOL davB; NAME (GenBank) Lysine 2-monooxygenase; ORTHOLOGY K00468 lysine 2-monooxygenase [EC:1.13.12.2]]
- The safest current synthesis is amine oxidase / monoamine oxidase-like flavoprotein rather than confirmed tryptophan 2-monooxygenase in auxin biosynthesis.

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: this review handles PP_4983 under the alias iaaM because UniProt/GO automation assigns tryptophan 2-monooxygenase activity and auxin biosynthesis to the locus, but that interpretation is weak.
