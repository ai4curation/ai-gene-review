# KT2440 LivH, LivM and LivK

Sonawane et al. measured expression of the KT2440 locus PP_1140–PP_1137 and assigned the BraDEFG names by genome annotation. PP_1141 is the adjacent solute-binding protein. Schmidt et al. found mutant fitness phenotypes at PP_1137–PP_1141 and at a second transporter locus in L-isoleucine and L-leucine conditions. These are growth measurements on the native strain. The transport and binding experiments cited below were performed with homologs. [Sonawane et al.](https://pubmed.ncbi.nlm.nih.gov/17021207/) · [Schmidt et al.](https://pubmed.ncbi.nlm.nih.gov/40248344/)

## Assignment of the three subunits

The published comparison in the PP_0615 review aligned both KT2440 loci independently to the same reference proteins. PP_1139 (LivM) shares 304/417 identical aligned residues with BraE, PP_1140 (LivH) shares 255/307 with BraD, and PP_1141 (LivK) shares 258/369 with BraC. The corresponding identities at the neighboring-subunit positions of the PP_0615–PP_0619 paralogous locus are 96/318, 94/283 and 96/343. All five positions in PP_1137–PP_1141 also match the subfamilies of the reference Bra system. [Original comparison and script](../../PP_0615/PP_0615-bioinformatics/RESULTS.md)

The PANTHER v20 TreeGrafter donor PTN002273395 is the BraD leaf P21627 in PTHR11795:SF371. PTN002412039 is the BraE leaf P21628 in PTHR30482:SF20. Both leaf summaries contain plasma membrane and branched-chain amino acid transporter activity. The GO-slim summaries omit some specific terms in the donor's full GOA record. The BraD phenylalanine rows in that record are IBA transfers from E. coli LivH (P0AEX7), and its experimental D-alanine row is a growth-screen IMP. The leaf identifies the transfer source. The scope of the biochemical assays determines which substrates can be transferred. [BraD source rows](../../../PSEAE/braD/braD-goa.tsv) · [PTHR11795](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11795) · [PTHR30482](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30482)

## Native fitness by nitrogen source

Borchert et al. published matched experiment and gene-fitness tables for KT2440. Scores below are rounded to two decimals. The selected samples have one named nitrogen source and an empty secondary-condition field. The phenylalanine replicates show negative scores for all three genes. This association with phenylalanine utilization does not distinguish direct transport from an indirect effect on growth. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Versioned data files](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Experiment | Nitrogen source | PP_1139 | PP_1140 | PP_1141 |
| --- | --- | ---: | ---: | ---: |
| set27IT034 | D-Alanine | -0.42 | -0.24 | -0.55 |
| set27IT035 | D-Alanine | -0.41 | -0.34 | -0.34 |
| set27IT046 | L-Alanine | -0.21 | -0.31 | -0.39 |
| set27IT047 | L-Alanine | -0.39 | -0.34 | -0.30 |
| set27IT060 | L-Valine | -0.31 | -0.35 | -0.34 |
| set27IT061 | L-Valine | -0.26 | -0.34 | -0.57 |
| set27IT064 | L-Phenylalanine | -1.21 | -1.33 | -1.40 |
| set27IT065 | L-Phenylalanine | -1.36 | -1.31 | -1.40 |
| set27IT066 | L-Isoleucine | -0.63 | -0.77 | -0.83 |
| set27IT067 | L-Isoleucine | -0.67 | -0.70 | -0.77 |
| set27IT068 | L-Leucine | -0.94 | -0.98 | -0.74 |
| set27IT069 | L-Leucine | -0.67 | -0.57 | -0.47 |

Run `python compare_evidence.py` to reproduce the table and the two donor assignments. The script also accepts local copies of the pinned fitness files and the PANTHER family responses. Hoshino, Kose-Terai and Sato reconstituted ATP-dependent uptake with the five Bra components. Fernández et al. directly measured binding by BraC. Those experiments support transfer of the branched-chain amino acid specificity. An additional ligand of the reference receptor or a growth phenotype alone does not establish uptake of that ligand in KT2440. [Reconstitution](https://pubmed.ncbi.nlm.nih.gov/1400443/) · [Binding assays](https://pubmed.ncbi.nlm.nih.gov/31627455/)

The reviewed P. aeruginosa BraE record (P21628) assigns the protein to the cell inner membrane and identifies it as a multipass membrane protein. The [versioned excerpt](BraE-v138-location.txt) retains the original identification, accession, date and location lines. [Archived BraE record, version 138](https://rest.uniprot.org/unisave/P21628?versions=138&format=txt)
