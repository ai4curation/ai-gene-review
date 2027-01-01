# rbcL notes

- Reviewed existing GOA annotations against `rbcL-uniprot.txt` and GOA provenance.
- Core interpretation: Chloroplast ribulose-bisphosphate carboxylase/oxygenase large subunit that catalyzes the carboxylation step of the Calvin cycle and also participates in photorespiration.
- Main evidence source: [file:POPTR/rbcL/rbcL-uniprot.txt].

## Evidence for the chloroplast large chain

Landry and Pell identified the large chain in chloroplasts of hybrid poplar clone 245. [source: PMID:12231790 "Whole plants, crude leaf extracts, and isolated intact chloroplasts of hybrid poplar clone 245 were used to test the hypothesis that O3-induced structural modifications of Rubisco affect the activity of this key photosynthetic enzyme."] [source: PMID:12231790 "Treatment of isolated intact chloroplasts with O3 accelerated both the loss of the 55-kD Rubisco LSU and the accumulation of Rubisco LSU aggregates, as visualized by immunoblotting."]

Sharwood and colleagues tested a land-plant large-chain replacement in tobacco. Their kinetics describe the assembled hybrid enzyme. [source: PMID:17993544 "Plastomic replacement of the tobacco (Nicotiana tabacum) Rubisco large subunit gene (rbcL) with that from sunflower (Helianthus annuus; rbcL(S)) produced tobacco(Rst) transformants that produced a hybrid Rubisco consisting of sunflower large and tobacco small subunits (L(s)S(t))."] [source: PMID:17993544 "The tobacco(Rst) plants required CO(2) (0.5% v/v) supplementation to grow autotrophically from seed despite the substrate saturated carboxylation rate, K(m), for CO(2) and CO(2)/O(2) selectivity of the L(s)S(t) enzyme mirroring the kinetically equivalent tobacco and sunflower Rubiscos."]

The carboxylation and oxygenation reactions initiate different pathways. [source: PMID:11866526 "Ribulose-1,5-bisphosphate carboxylase/oxygenase (rubisco) catalyzes the initial steps of photosynthetic carbon reduction and photorespiratory carbon oxidation cycles by combining CO(2) and O(2), respectively, with ribulose-1,5-bisphosphate."]

## Magnesium ligands in the poplar RuBisCO large chain

Taylor and Andersson solved the activated, unliganded spinach enzyme. [source: PMID:8548461 "The refined crystal structure of activated Rubisco shows that the magnesium ligands are Asp 203, Glu 204, the carbamate of Lys 201, and three water molecules."]

I checked the corresponding residues against the 475-residue sequence in the reviewed poplar record using `uv run ai-gene-review sequence-read residues POPTR rbcL K201 D203 E204`. Poplar A4GYR8 sequence version 1 has Lys201, Asp203 and Glu204 at the three positions identified as protein ligands in spinach. The sequence check establishes conservation. Carbamylation and metal coordination in poplar are inferred from the spinach structure.
