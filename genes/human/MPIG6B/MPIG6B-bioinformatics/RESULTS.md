# MPIG6B receptor topology and signaling motifs

Run these commands from the repository root with the project environment active.

```bash
python genes/human/MPIG6B/MPIG6B-bioinformatics/family.py
python genes/human/MPIG6B/MPIG6B-bioinformatics/records.py
```

PANTHER 19.0 contains 11 sequences in PTHR37347, all in SF1. Every sequence retains a hydrophobic segment aligned to the transmembrane helix of human G6b-B (O95866 residues 143–163). Seven also retain YADL and YAVV at the two positions aligned to the human inhibitory tail. Human UniProt numbers the tyrosines 211 and 237.

Four PANTHER representatives differ in the aligned tail. For these four, the script queries current UniProt records carrying InterPro IPR028070 in the same taxon and matches the Ensembl gene identifier to the PANTHER release locus, ignoring its version suffix. The current pig sequence under the original accession A0A286ZPK0 contains both motifs. Cow A0ABI0NP27, dog A0A8I3RZ59 and opossum K7E0X1 carry both motifs at the same respective loci as the release representatives. See `family.tsv` for sequence versions, hashes, positions and release identifiers. This comparison supports conservation of the signaling tail at the locus level. Tissue expression, splicing and receptor activity of the predicted ortholog products remain experimental questions.

The human A and B transmembrane isoforms and shorter soluble splice products are documented in the gene review. The family alignment uses one representative sequence per locus and cannot distinguish the activities of those splice products.

`records.tsv` gives the original InterPro2GO and UniProt subcellular location mapping lines and the accession identities used to trace the imported annotations. Mouse D7PDD4 is Mpig6b. Mouse Q9JL99 is Clec1b, which belongs to PTHR46490.
