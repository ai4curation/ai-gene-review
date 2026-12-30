# PP_2304 and the experimentally studied PpiD

KT2440 PP_2304 and E. coli K-12 PpiD (P0ADY1) have 190 identical residues among 606 aligned pairs. The E. coli parvulin fragment (264–357) aligns to KT2440 residues 262–363 with 33 identities across all 94 donor residues. Both the KT2440 and E. coli entries carry PTHR47529:SF1. The target carries IPR052029 (PpiD chaperone) across the same protein as the PpiC domain. Both proteins have 623 residues. UniProt predicts one N-terminal membrane helix in each (KT2440 12–34, K-12 16–36). Q88KI6 has both the PpiD family signature IPR052029 and the broader PpiC domain signature. The alignment supports family transfer. It cannot determine catalytic activity in KT2440.

Run the global BLOSUM62 comparison from this directory with Biopython and the deposited K-12 sequence.

~~~sh
curl -fsSL 'https://rest.uniprot.org/unisave/P0ADY1?versions=139&format=txt' -o P0ADY1.txt
python compare_ppid.py P0ADY1.txt
~~~

## Mapping provenance

- The [UniRule](https://rest.uniprot.org/unirule/UR000414156.json) requires PS50198 and either Bacteria or Eukaryota. Q88KI6 matches PS50198. The rule emits `{"database":"GO","id":"GO:0016853","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}`.
- The [subcellular location mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go) reads `UniProtKB-SubCell:SL-0037 Cell inner membrane > GO:plasma membrane ; GO:0005886`.
- The [InterPro2GO file](../../../../rules/arba/_interpro2go.txt) contains these two mappings.

~~~text
InterPro:IPR000297 Peptidyl-prolyl cis-trans isomerase, PpiC-type > GO:peptidyl-prolyl cis-trans isomerase activity ; GO:0003755
InterPro:IPR046357 Peptidyl-prolyl cis-trans isomerase domain superfamily > GO:peptidyl-prolyl cis-trans isomerase activity ; GO:0003755
~~~

## KT2440 expression

“P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed.” [PMID:40413180](https://pubmed.ncbi.nlm.nih.gov/40413180/). The [PP_2304 row](RS-counts.csv) is from the [authors’ count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). Its three counts are ribosome footprints assigned to the transcript.
