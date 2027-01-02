# ERICH3 domain conservation

All 25 PANTHER 19.0 leaves descend from PTN001494965 and belong to PTHR23034:SF2. The current reviewed-entry export additionally includes mouse F6QRE9, which is absent from the release tree.

Pfam reports PF15257 (DUF4590) at residues 300–411 of human Q5RHP9. The source is https://www.ebi.ac.uk/interpro/api/entry/pfam/PF15257/protein/uniprot/Q5RHP9/. The columns show exact identities to human across these 112 positions and the aligned triplets corresponding to human CCE and PCY. Gaps count as mismatches. This comparison tests conservation of the domain and makes no assumption about binding activity.

Organism | Accession | Node | Subfamily | Identity to human | CCE site | PCY site
---|---|---|---|---|---|---
HUMAN | Q5RHP9 | PTN002507069 | PTHR23034:SF2 | 112/112 | CCE | PCY
PANTR | H2PZ88 | PTN000547417 | PTHR23034:SF2 | 112/112 | CCE | PCY
GORGO | G3RM67 | PTN002745447 | PTHR23034:SF2 | 111/112 | CCE | PCY
MACMU | F7GVW6 | PTN000547418 | PTHR23034:SF2 | 111/112 | CCE | PCY
RAT | A0A8I6G9B4 | PTN009059015 | PTHR23034:SF2 | 93/112 | CCE | PCY
HORSE | F6PH30 | PTN001494970 | PTHR23034:SF2 | 107/112 | CCE | PCY
FELCA | A0A5F5XHX4 | PTN001888670 | PTHR23034:SF2 | 107/112 | CCE | PCY
ORNAN | A0A6I8PC78 | PTN001494973 | PTHR23034:SF2 | 94/112 | CCE | PCY
CHICK | A0A8V0ZXA7 | PTN009059016 | PTHR23034:SF2 | 92/112 | CCE | PCY
ANOCA | H9GHP1 | PTN001494975 | PTHR23034:SF2 | 87/112 | CCE | PCY
XENLA | A0A8J1KIV8 | PTN009059019 | PTHR23034:SF2 | 86/112 | CCE | PCY
XENLA | A0A8J1MXU5 | PTN009059020 | PTHR23034:SF2 | 86/112 | CCE | PCY
XENTR | A0A803JJ45 | PTN008588051 | PTHR23034:SF2 | 88/112 | CCE | PCY
ORYLA | H2L545 | PTN002789656 | PTHR23034:SF2 | 47/112 | CCE | PCY
ORYLA | A0A3B3I278 | PTN007726861 | PTHR23034:SF2 | 84/112 | CCE | PCY
DANRE | A0A8M3B4S6 | PTN009059023 | PTHR23034:SF2 | 86/112 | CCE | PCY
LEPOC | W5M6M1 | PTN002745451 | PTHR23034:SF2 | 91/112 | CCE | PCY
BRAFL | A0A9J7HKZ6 | PTN009059024 | PTHR23034:SF2 | 62/112 | CCE | PCY
STRPU | A0A7M7HEP0 | PTN008588052 | PTHR23034:SF2 | 56/112 | CCE | PCY
CAEEL | A0A5E4LZG5 | PTN002745454 | PTHR23034:SF2 | 20/112 | PPT | PAP
CAEBR | A8XNH5 | PTN001888673 | PTHR23034:SF2 | 19/112 | PPT | PVP
PRIPA | A0A2A6CEM1 | PTN008378904 | PTHR23034:SF2 | 20/112 | PPA | PAV
HELRO | T1FDS7 | PTN002745457 | PTHR23034:SF2 | 51/112 | CCE | FCE
MONBE | A9V5N9 | PTN001126485 | PTHR23034:SF2 | 27/112 | CCP | PCP
BATDJ | F4PBR8 | PTN001494981 | PTHR23034:SF2 | 10/112 | LAK | ---

## Reproduction

Run this in the repository environment with the release 19.0 database.

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR23034")
alignment = release.alignment("PTHR23034")
human = alignment["AN14"].upper()
columns = [i for i, aa in enumerate(human) if aa != "-"]
domain = "LSSDNPDFRDEIKVYQQHCGGENLCVYKGKLLEKETFQFISKRHHGFPFSLTFFLNGMQVNRLSSCCEYKHRKGSRLGGKRGYFGFVCVERSSPCYKCIIAMGLDKKPSLPK"  # Q5RHP9 residues 300–411
start = human.replace("-", "").index(domain)
columns = columns[start:start + len(domain)]
reference = "".join(human[i] for i in columns)
for leaf in tree.leaves_below(tree.root):
    segment = "".join(alignment[leaf][i] for i in columns).upper()
    identities = sum(a == b for a, b in zip(reference, segment))
    motifs = [segment[reference.index(m):reference.index(m) + 3] for m in ("CCE", "PCY")]
    print(tree.leaf(leaf), tree.ptn_of[leaf], tree.subfamily_of[leaf], identities, *motifs)
```

## Mouse accession F6QRE9

PANTHER 19.0 organism classification, PTHR19.0_mouse, MGI:1919095

```text
MOUSE|MGI=MGI=1919095|UniProtKB=F6QRE9	F6QRE9	Erich3	PTHR34551:SF2	GLUTAMATE-RICH 3	GLUTAMATE RICH 3
```

Mouse Swiss-Prot record retrieved 2026-12-27 from https://rest.uniprot.org/uniprotkb/F6QRE9.txt

```text
DR   PANTHER; PTHR23034:SF2; GLUTAMATE-RICH PROTEIN 3; 1.
```

The current UniProt cross-reference agrees with the InterPro export. The older PANTHER classification assigns mouse Erich3 to PTHR34551:SF2, explaining its absence from the PTHR23034 release alignment.
