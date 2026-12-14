# PP_0615–PP_0619 comparison with the PAO1 Bra importer

Run `python compare_bra.py` from this folder with Biopython installed. The script globally aligns the full-length UniProt sequences with BLOSUM62, gap opening −10 and extension −0.5. The denominator counts positions with residues in both sequences. Four PAO1 records are in the repository. For BraE the script reads [UniSave P21628 version 138](https://rest.uniprot.org/unisave/P21628?format=txt&versions=138).

PP_0615 and PAO1 BraG (P21630) share 102/229 identical aligned residues (44.5%). Their PANTHER placements are PTHR43820:SF2 and PTHR43820:SF4.

PP_0616 and PAO1 BraF (P21629) share 109/242 identical aligned residues (45.0%). Their PANTHER placements are PTHR45772:SF3 and PTHR45772:SF11.

PP_0617 and PAO1 BraE (P21628) share 96/318 identical aligned residues (30.2%). Their PANTHER placements are PTHR30482:SF17 and PTHR30482:SF20.

PP_0618 and PAO1 BraD (P21627) share 94/283 identical aligned residues (33.2%). Their PANTHER placements are PTHR11795:SF442 and PTHR11795:SF371.

PP_0619 and PAO1 BraC (P21175) share 96/343 identical aligned residues (28.0%). Their PANTHER placements are PTHR30483:SF6 and PTHR47151:SF3.

The two ATPases and two permeases each share a family with the PAO1 comparison protein but occupy different subfamilies. The binding proteins occupy different families. The KT2440 receptor PP_0619 carries the natural-amino-acid transporter binding-protein assignment PTHR30483:SF6. Its Tat export signal and IPR051010 support an exported Liv-like receptor, while PAO1 BraC has a conventional signal peptide compatible with Sec and carries cd06342 and IPR000709. PP_0619 lacks both of these BraC signatures. The comparisons support roles in an amino acid importer. They do not establish one-to-one orthology or an identical ligand range.

With PANTHER 19.0, `just phylo PSEPK GENE` reports no IBA rows for each of the five genes. The release leaf index contains the five PAO1 accessions and none of the five KT2440 accessions. The placements above are from the annotated UniProt subfamilies. Sonawane et al. identify a separate KT2440 BraDEFG locus at PP1140 to PP1137. [KT2440 amino acid transport study](https://pubmed.ncbi.nlm.nih.gov/17021207/)
