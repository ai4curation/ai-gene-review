# PTHR12196 sequence and membership evidence

## PANTHER 19.0

Source: [TreeGrafter PANTHER 19.0 release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz). The human Q7L8W6 sequence has GEGGEYE at residues 200–206. Locate that string in the ungapped human row of Tree_MSF/PTHR12196.AN.fasta and retain its alignment columns. Count the character in the final column across every leaf, keeping gaps in the denominator. The table gives columns 199–207 (one-based, inclusive) for the human and yeast seeds, every archaeal leaf, and the three leaves without Glu at the scored site (one Leu and two gaps).

Alignment column 205 contains Glu in 104 of 107 leaves, Leu in one leaf and gaps in two leaves. All five archaeal leaves carry Glu.

```tsv
node	organism	accession	alignment_segment
PTN002486638	HUMAN	Q7L8W6	GEGGEYETF
PTN000257673	YEAST	Q12429	GEGGEFETM
PTN000953801	PYRAE	Q8ZUQ0	GEGGEFETY
PTN000257687	METAC	Q8TR10	GEGGEYETV
PTN000953803	METJA	Q57990	FEGGEAETF
PTN000953804	HALSA	Q9HS60	GEGGEFETL
PTN000953805	THEKO	Q5JDA8	GEGGEFETF
PTN007562726	EUCGR	A0A059D4F6	---------
PTN007562718	CAPAN	A0A2G2ZG20	VTFLFFLIT
PTN002638968	NEMVE	A7RG88	---------
```

## InterPro bacterial membership

[InterPro protein matches for PTHR12196 filtered to Bacteria](https://www.ebi.ac.uk/interpro/api/protein/uniprot/entry/panther/PTHR12196/taxonomy/uniprot/2/?page_size=2), retrieved 2026-12-25. The query returned 1734 bacterial matches. Both entries on the first page have an explicit SF2 subfamily match. The table reports the accession, organism and subfamily in those records.

```tsv
accession	organism	subfamily
A0A060RA16	Mucinivorans hirudinis	PTHR12196:SF2
A0A062XPC9	Thermoanaerobaculum aquaticum	PTHR12196:SF2
```
