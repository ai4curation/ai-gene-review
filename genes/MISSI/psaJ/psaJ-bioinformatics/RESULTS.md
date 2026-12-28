# PsaJ chlorophyll ligand

The pea 4Y28 chain J LINK record places the Glu28 side-chain oxygen 2.78 Å from the magnesium of chlorophyll J1302. The script checks position 28 independently in the deposited pea chain J sequence, tobacco P12193 and the Miscanthus translation. Each has glutamate there. P17229 is a partial pea UniProt entry and does not cover that position.

Run the comparison with the decompressed [4Y28 coordinates](https://files.rcsb.org/download/4Y28.pdb.gz) and the [tobacco FASTA](https://rest.uniprot.org/uniprotkb/P12193.fasta).

~~~sh
uv run --script pigment_site.py 4Y28.pdb P12193.fasta
~~~

~~~text
LINK         OE2 GLU J  28                MG   CLA J1302     1555   1555  2.78
pea 4Y28:J               MRDLKTYLSVAPVASTLWFAALAGLLIEINRLFPDALTFPFF   28=E
tobacco P12193           MRDLKTYLSVAPVLSTLWFGALAGLLIEINRFFPDALTFPFFSF   28=E
Miscanthus A0A0S2RMA4    MRDIKTYLSVAPVLSTLWFGALAGLLIEINRLFPDALSFPFF   28=E
~~~
