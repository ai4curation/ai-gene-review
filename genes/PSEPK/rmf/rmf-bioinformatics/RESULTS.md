# RMF family assignment and mapping provenance

KT2440 A0A140FW57 and E. coli P0AFW2 share 26 identical residues across 55 aligned residue pairs. Both records carry the RMF-specific HAMAP signature MF_00919. The target is 71 residues long and the donor is 55 residues long. A global BLASTP-scored pairwise alignment aligns their N-terminal regions and places a 16-residue gap in the donor. The binding assignment is a family inference. No KT2440 contact residues were measured.

Reproduce the comparison with Biopython by reading the [target record](../rmf-uniprot.txt) and [donor entry version 138](https://rest.uniprot.org/unisave/P0AFW2?format=txt&versions=138) with `SeqIO.read(path, "swiss").seq`. Run `Align.PairwiseAligner(scoring="blastp").align(target, donor)[0]`.

```text
target            0 MRRLKRDPLERAYSRGYQYGVTGKSRELCPFNLPSVRQAWINGWREGRGDNWDGMTGTAG
                  0 |.|.|||.||||..||||.|..|.|.|.||......|..|..||||...|----------
query             0 MKRQKRDRLERAHQRGYQAGIAGRSKEMCPYQTLNQRSQWLGGWREAMAD----------

target           60 IHRLNENHAVG 71
                 60 ------..... 71
query            50 ------RVVMA 55
```

[UniRule UR000100354](https://rest.uniprot.org/unirule/UR000100354), modified 2026-07-20, maps nonfragment gammaproteobacterial MF_00919 proteins to the following GO terms.

```json
{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0006417","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

The branch for taxa outside Escherichia, Shigella and Salmonella gives this function statement.

> During stationary phase, converts 70S ribosomes to an inactive dimeric form (100S ribosomes)

The [UniProt subcellular-location mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go) records the location used on the combined row.

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```
