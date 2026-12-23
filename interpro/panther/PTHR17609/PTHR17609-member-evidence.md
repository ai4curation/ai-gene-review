# PTHR17609 release membership and representative sequence features

The rows give the accession, subfamily, organism code and terminal node from the PANTHER 19.0 TreeGrafter release. The feature excerpts give the corresponding UniProt entry and its sequence annotation. [PANTHER release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/)

### Q12766 (Homo sapiens)

[UniProt record](https://rest.uniprot.org/uniprotkb/Q12766.txt)

```tsv
Q12766	PTHR17609:SF2	HUMAN	PTN002497833
```

```text
FT   DNA_BIND        42..110
FT                   /note="HMG box"
```

### Q6AXF8 (Mus musculus)

[UniProt record](https://rest.uniprot.org/uniprotkb/Q6AXF8.txt)

```tsv
Q6AXF8	PTHR17609:SF2	MOUSE	PTN000426878
```

```text
FT   DNA_BIND        41..99
FT                   /note="HMG box"
```

### A0A3B3HUW4 (Oryzias latipes)

[UniProt record](https://rest.uniprot.org/uniprotkb/A0A3B3HUW4.txt)

```tsv
A0A3B3HUW4	PTHR17609:SF3	ORYLA	PTN007662782
```

```text
FT   DOMAIN          618..652
FT                   /note="SAP"
```

### A7SZI7 (Nematostella vectensis)

[UniProt record](https://rest.uniprot.org/uniprotkb/A7SZI7.txt)

```tsv
A7SZI7	PTHR17609:SF4	NEMVE	PTN001446655
```

```text
FT   DOMAIN          139..238
FT                   /note="HMG"
```

## Profile search across the release tree

All 40 terminal accessions were joined to their full protein sequences by the release-19 tree leaf identifier. PyHMMER 0.12.1 hmmsearch tested four Pfam models using each model’s sequence and domain gathering thresholds. The two HMG-box models overlap, so hits to both count as one box per region. Coordinates below are one-based inclusive aligned regions on the release protein. A dash means no domain passed the chosen profile threshold. Short or divergent sequences may miss a domain. [PANTHER 19.0 sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)

The profiles were PF09011.17 (HMG-box domain, GA 22.4), PF00505.27 (HMG box, GA 25.4), PF18717.8 (CxC4, GA 26.9) and PF02037.35 (SAP, GA 23.9). IPR040648 integrates PF18717. IPR039598 is the family entry defined by PTHR17609 itself, so family membership supplies no independent domain call. [Pfam profiles](https://www.ebi.ac.uk/interpro/entry/pfam/PF09011/) · [CxC4 integration](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR040648/) · [HMGXB3 family integration](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR039598/)

Both HMG-box profiles and the CxC4 profile match 20 of 22 SF2 sequences, including human Q12766 and mouse Q6AXF8. Neither HMG-box profile nor CxC4 reaches threshold in the two short zebrafish entries E9QE82 and F1Q9F1.

In SF3, neither HMG-box profile reaches threshold in any of the 16 release sequences. CxC4 matches three proteins, including the medaka protein A0A3B3HUW4. The 16 leaves comprise one medaka, 13 zebrafish and two lancelet proteins.

Neither SF4 sequence matches either HMG-box profile at threshold. In A7SZI7, residues 139–238 match CxC4. UniProt assigns the feature labelled “HMG” to PF18717 at precisely those coordinates. A7RKF9 has no qualifying match to these four profiles. [A7SZI7 integrated matches](https://www.ebi.ac.uk/interpro/protein/UniProt/A7SZI7/) · [UniProt sequence features](https://www.uniprot.org/uniprotkb/A7SZI7/entry)

Medaka A0A3B3HUW4 carries a PROSITE SAP call (PS50800) at 618–652. SAP is a putative DNA-binding motif and supplies a separate reason to consider DNA association. It does not demonstrate binding or establish a shared HMG-box mechanism. The Pfam SAP model misses the medaka PROSITE call but detects zebrafish A0A8M9P2A8. This illustrates the limits of a negative result from a single profile. [Medaka sequence features](https://www.uniprot.org/uniprotkb/A0A3B3HUW4/entry) · [SAP domain](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR003034/)

| Subfamily | Accession | Species | Length (aa) | HMG PF09011 | HMG PF00505 | CxC4 PF18717 | SAP PF02037 |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| SF2 | A0A337RV18 | FELCA | 1540 | 288–351 | 291–348 | 983–1105 | — |
| SF2 | A0A3B3HV82 | ORYLA | 1201 | 64–124 | 66–124 | 628–750 | — |
| SF2 | A0A5F5PMQ4 | HORSE | 1292 | 40–103 | 43–100 | 735–859 | — |
| SF2 | A0A6I8P1H5 | ORNAN | 1315 | 43–105 | 46–103 | 749–866 | — |
| SF2 | A0A8I3NBU8 | CANLF | 1292 | 40–103 | 43–100 | 735–859 | — |
| SF2 | A0A8J0UNY5 | XENLA | 1291 | 57–119 | 57–118 | 727–840 | — |
| SF2 | A0A8V0YY36 | CHICK | 1433 | 160–223 | 163–220 | 873–994 | — |
| SF2 | A0A8W4FDK7 | PIG | 1290 | 40–106 | 43–100 | 730–851 | — |
| SF2 | E7FFB0 | DANRE | 1222 | 36–96 | 38–95 | 659–786 | — |
| SF2 | E9QE82 | DANRE | 391 | — | — | — | — |
| SF2 | F1MAL8 | RAT | 1286 | 39–102 | 42–99 | 733–856 | — |
| SF2 | F1N0X8 | BOVIN | 1256 | 40–103 | 43–100 | 699–823 | — |
| SF2 | F1Q9F1 | DANRE | 399 | — | — | — | — |
| SF2 | F6SYT4 | MONDO | 1298 | 40–103 | 43–100 | 738–861 | — |
| SF2 | F6ZNN6 | XENTR | 1304 | 44–106 | 44–105 | 740–861 | — |
| SF2 | F7BTJ4 | MACMU | 1292 | 40–103 | 43–100 | 735–859 | — |
| SF2 | G1KRJ9 | ANOCA | 1310 | 49–112 | 51–109 | 755–874 | — |
| SF2 | G3SDR9 | GORGO | 1292 | 40–103 | 43–100 | 735–859 | — |
| SF2 | H2QRS6 | PANTR | 1292 | 40–103 | 42–100 | 735–859 | — |
| SF2 | Q12766 | HUMAN | 1292 | 40–103 | 42–100 | 735–859 | — |
| SF2 | Q6AXF8 | MOUSE | 1286 | 39–102 | 42–99 | 733–857 | — |
| SF2 | W5MYX2 | LEPOC | 1284 | 43–106 | 46–103 | 729–841 | — |
| SF3 | A0A3B3HUW4 | ORYLA | 1048 | — | — | 385–503 | — |
| SF3 | A0A8M1RNJ9 | DANRE | 1025 | — | — | — | — |
| SF3 | A0A8M1RSP7 | DANRE | 984 | — | — | 493–593 | — |
| SF3 | A0A8M6Z6J2 | DANRE | 420 | — | — | — | — |
| SF3 | A0A8M9NYY0 | DANRE | 805 | — | — | — | — |
| SF3 | A0A8M9P2A8 | DANRE | 858 | — | — | — | 200–230 |
| SF3 | A0A8M9PAN0 | DANRE | 412 | — | — | — | — |
| SF3 | A0A8M9PI10 | DANRE | 232 | — | — | — | — |
| SF3 | A0A8M9PVF3 | DANRE | 332 | — | — | — | — |
| SF3 | A0A8M9PW62 | DANRE | 1302 | — | — | 586–694 | — |
| SF3 | A0A8M9Q195 | DANRE | 294 | — | — | — | — |
| SF3 | A0A8M9Q6L1 | DANRE | 282 | — | — | — | — |
| SF3 | A0A8M9Q773 | DANRE | 272 | — | — | — | — |
| SF3 | A0A8M9QBX8 | DANRE | 284 | — | — | — | — |
| SF3 | A0A9J7KCQ0 | BRAFL | 1058 | — | — | — | — |
| SF3 | A0A9J7MB53 | BRAFL | 359 | — | — | — | — |
| SF4 | A7RKF9 | NEMVE | 371 | — | — | — | — |
| SF4 | A7SZI7 | NEMVE | 678 | — | — | 139–238 | — |
