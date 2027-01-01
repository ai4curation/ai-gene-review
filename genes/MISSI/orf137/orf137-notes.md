# orf137 notes

- The GOA file is header-only, so there are no existing GOA annotations to review or convert into NEW rows.
- UniProt identifies orf137 as uncharacterized protein ycf72 and only provides a chloroplast GO cross-reference [source: file:MISSI/orf137/orf137-uniprot.txt "RecName: Full=Uncharacterized protein ycf72"] [file:MISSI/orf137/orf137-uniprot.txt: GO; GO:0009507; C:chloroplast].
- I left `core_functions` empty because there is no supported molecular-function or biological-process annotation in the UniProt entry.
- PANTHER PTHR37377 contains ycf72 proteins and the subfamily label suggests small ribosomal subunit protein uS2c, but the entries themselves remain uncharacterized ycf72 and do not provide enough evidence to assert a ribosomal molecular function here [source: file:interpro/panther/PTHR37377/PTHR37377-entries.csv "Uncharacterized protein ycf72"].
- The PTHR37377 family-level label is ribulose bisphosphate carboxylase large chain, which appears misleading for these ycf72 entries; I did not rely on that family-level rubisco-like label for the curation decision.
