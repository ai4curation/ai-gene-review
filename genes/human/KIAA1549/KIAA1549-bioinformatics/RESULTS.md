# KIAA1549 and KIAA1549L evidence records

## PANTHER 19.0

The human and mouse KIAA1549 proteins meet at the speciation node PTN000491815 in SF4. The two human paralogs meet at the earlier duplication PTN000491781. Each bony-vertebrate subfamily has 21 sequences. The four invertebrate SF6 assignments share a common ancestor with all 46 members. The PAINT 19.0 IBD file has no record for any of the 91 family nodes.

The second predicted membrane span of human KIAA1549 (residues 1299–1319) and the predicted span of KIAA1549L (1180–1200) both map to alignment columns 1131–1151, counted from one. In 45 of 46 sequences, 17–19 positions in that window contain A, C, F, I, L, M, V, W or Y. The *Strongylocentrotus purpuratus* protein A0A7M7T0R6 has nine. Its UniProt sequence matches the release exactly, and UniProt predicts a transmembrane feature at residues 1709–1735. Its endpoints map to columns 1630 and 1645. The counted window describes sequence conservation. Neither the count nor the separate sea urchin prediction identifies a particular cellular membrane.

## Experimental records and annotation mappings

The two KIAA1549L antibodies agree on nucleoplasm in U-251MG and U2OS. Only HPA010132 reports vesicles. The KIAA1549 nuclear membrane signal comes from one antibody, HPA019560. The table preserves the Human Protein Atlas gene-level ICC/IF reliability and the individual antibody and cell line results.

Five Reactome events list the KIAA1549 accession in RAF fusion complexes. The component records identify the specific molecular entities as the KIAA1549–BRAF fusion dimer (6802593) and the phosphorylated fusion dimer (6802694). The plasma membrane label belongs to these entities. The IntAct rows preserve the assay, both human accessions and the two interaction identifiers. The external2go rows reproduce the cilium and membrane mappings.

## Reproduction

Run from the repository root in the project Python environment. The release database supplies the tree, source sequences and alignment. The PAINT snapshot supplies the IBD file. The scripts write the TSVs beside themselves.

```sh
just fetch-panther-release
just fetch-panther-paint PTHR21590
python genes/human/KIAA1549/KIAA1549-bioinformatics/family.py
python genes/human/KIAA1549/KIAA1549-bioinformatics/records.py
```

The family table records the PAINT file digest and the sea urchin sequence version. The records table includes the source URL on each line. Rerunning the web queries after a database update can yield different records.
