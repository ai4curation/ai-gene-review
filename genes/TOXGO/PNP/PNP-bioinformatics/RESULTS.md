# TgPNP sequence comparison

The entire 247-residue RH cDNA product (Q2HXR2, ABC94782.1) matches residues 84–330 of the ME49 translation A0A125YGH7. The 83-residue N-terminal extension is specific to the longer model in this comparison. Neither sequence comparison nor a recombinant RH assay establishes the start used in ME49. Donaldson et al. explicitly questioned the longer prediction. [Primary study](https://pubmed.ncbi.nlm.nih.gov/24585883/)

The best full-length match in PDB 3MB8 entity 1 spans residues 4–250 of the 279-residue deposited construct. There are 246 identities in 247 positions. Position 233 in RH numbering is isoleucine in Q2HXR2 and valine in the deposited construct. The independent ABC94782.1 translation in DQ385445 also has isoleucine at 233. The paper describes a Val233Ile change in its structural clone, the reverse of the archived sequence comparison. The deposit therefore verifies the overall match but cannot corroborate the published direction of this change. The two crystallographic chains represent the same entity. Construct length describes the sequence deposited for the experiment, including flanks, rather than the number of residues resolved in electron density. [RCSB entity](https://data.rcsb.org/rest/v1/core/polymer_entity/3MB8/1)

Run `python compare.py Q2HXR2.txt A0A125YGH7.txt pdb.json` with the two UniProt flat files and RCSB entity JSON. The script compares every full-length ungapped placement and reports substitutions in Q2HXR2 numbering. Both UniProt sequences are version 1. The records checked were [Q2HXR2 entry 98](https://rest.uniprot.org/unisave/Q2HXR2?format=txt&versions=98) and [A0A125YGH7 entry 32](https://rest.uniprot.org/unisave/A0A125YGH7?format=txt&versions=32).

From the directory containing `compare.py`, retrieve the inputs and run the comparison with

```sh
curl -fsSL 'https://rest.uniprot.org/unisave/Q2HXR2?format=txt&versions=98' -o Q2HXR2.txt
curl -fsSL 'https://rest.uniprot.org/unisave/A0A125YGH7?format=txt&versions=32' -o A0A125YGH7.txt
curl -fsSL 'https://data.rcsb.org/rest/v1/core/polymer_entity/3MB8/1' -o pdb.json
python compare.py Q2HXR2.txt A0A125YGH7.txt pdb.json
```
