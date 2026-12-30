# MSX2 source records and homeodomain alignment

Run these commands from the repository root with the project environment. The alignment uses the PANTHER 19.0 database installed by `just fetch-panther-release`.

```sh
python genes/human/MSX2/MSX2-bioinformatics/records.py
python genes/human/MSX2/MSX2-bioinformatics/homeodomain.py
```

`records.tsv` lists the GO mapping lines, the matched ARBA inputs, the human–mouse orthology assignment, two species-specific DNA-binding profiles, HPA staining by antibody and cell line, and IntAct records for the two interaction surveys. Separate IntAct experiments can concern the same protein pair. The HPA gene-level reliability rating covers the staining experiment as a whole. These source records were retrieved on 2026-12-30.

`homeodomain.tsv` compares each of the 76 PANTHER tree leaves with human P35548 at the 60 positions of the UniProt homeobox DNA-binding feature (142–201). The script embeds the human alignment row in the full PANTHER sequence and requires an unambiguous mapping for each reference position. The covered count excludes both gaps and unknown residues. The identical count uses all 60 human reference positions.

Fly Drop (Q03372) matches 55 of the 60 human residues and worm VAB-15 (Q09604) matches 51. The two ape SF13 proteins retain complete aligned domains and carry alanine at the position of human Pro148. In contrast, the Daphnia pulex sequence E9I0X0 matches only 8 of 60 human residues. Its current UniProt record still assigns it to SF0 but lists neither a Pfam homeobox match nor a homeobox DNA-binding feature. This flags the individual gene model for verification. The record does not establish loss across Daphnia or crustaceans. `homeodomain-records.tsv` gives the underlying UniProt observations for these models, fly, worm and the gapped macaque sequence.
