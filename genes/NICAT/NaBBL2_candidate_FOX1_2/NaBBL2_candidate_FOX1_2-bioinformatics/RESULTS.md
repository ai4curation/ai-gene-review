# Are the five NICAT "NaBBL candidate" FOX proteins nicotine-pathway BBLs? (2026-12-22)

Two reproducible analyses, run with `uv run --script <script>`; raw output is saved
next to each script. Both fetch sequences from the UniProt REST API at run time, so
nothing is hardcoded except the accessions and the two anchor positions, and the
anchor residues are printed so they can be checked.

Scope: this analysis is shared by all five reviewed *Nicotiana attenuata* candidates
(`NaBBL1_candidate_FOX1_0`, `NaBBL2_candidate_FOX1_2`, `NaBBL_candidate_FOX1_4`,
`NaBBL_candidate_FOX2_2`, `NaBBL_candidate_FOX2_4`); it lives in the FOX1_2 folder
because that accession is the one the nicotine-biosynthesis module cited.

## Method validation

Percent identity is computed from a global pairwise alignment (BLOSUM62, open -11,
extend -1, terminal gaps free and excluded from the denominator). The method returns
**92.8% for NtBBLa vs NtBBLb**, the same figure reported in PMID:42151135 ("BBLa
(NicGS) and BBLb are homeologs with 92.8% protein sequence identity"), so the
numbers below are comparable with the published ones.

A caveat on one row: NtOLADO (A0A1S3ZKS9) is an 833-aa entry, far longer than the
~530-570 aa BBE-like proteins, and its identity values are not interpretable; it is
in the matrix only because PMID:42151135 expressed it, and no conclusion here rests
on it.

## 1. `bbl_orthology.py` -> `bbl_orthology.out`

All-by-all identity of the five candidates, the six curated *N. tabacum* BBLs
(BBLa F1T160, BBLb A7WPL6, BBLc1 F1T161, BBLc2 A0A1S3ZQ17, BBLd1 A0A1S3YTK9,
BBLd2 A0A1S4CPU8) and characterised BBE-like enzymes from elsewhere in PTHR32448,
plus a neighbour-joining tree and the residues aligned to the two covalent
FAD-attachment positions of *Eschscholzia californica* reticuline oxidase
(P30986 His104 / Cys166; the script confirms P30986 position 104 is H and 166 is C).

Identity of each candidate to the curated tobacco BBLs (from the output file):

| candidate | BBLa | BBLb | BBLc1 | BBLc2 | BBLd1 | BBLd2 | best match overall |
|---|---|---|---|---|---|---|---|
| FOX1_0 (A0A1J6JGR6) | 39.3 | 39.3 | 40.0 | 38.4 | 39.9 | 40.2 | FOX1_2 68.5% |
| FOX1_2 (A0A1J6KPK0) | 39.1 | 38.8 | 40.0 | 37.8 | 40.0 | 39.5 | FOX2_2 79.6% |
| FOX1_4 (A0A1J6KZ94) | 40.7 | 39.8 | 41.0 | 38.3 | 42.0 | 42.2 | FOX2_4 59.4% |
| FOX2_2 (A0A314LBC4) | 39.4 | 38.5 | 40.2 | 37.2 | 40.2 | 39.9 | FOX1_2 79.6% |
| FOX2_4 (A0A1J6KAK0) | 41.8 | 42.0 | 42.2 | 40.2 | 44.2 | 43.5 | FOX1_4 59.4% |

For comparison, the curated BBLs are 82.6-92.8% identical to each other within the
BBLa/b/c group and 63.8-68.5% to the BBLd pair, i.e. they form a coherent clade that
none of the five candidates joins. The closest characterised relative of FOX1_0,
FOX1_2 and FOX2_2 is instead **AtBBE-like 15 (O64743, monolignol oxidoreductase
MEE23 / At2g34790)** at 61.1%, 62.5% and 61.7%.

The neighbour-joining tree in the output places FOX1_0 / FOX1_2 / FOX2_2 with
AtBBE-like 15, FOX1_4 with FOX2_4, and all five outside the tobacco BBL clade.

Covalent FAD attachment (residue aligned to P30986 His104 / Cys166):

| protein | His104 | Cys166 |
|---|---|---|
| all five NICAT candidates | H | C |
| NtBBLa, NtBBLb, NtBBLc1, NtBBLc2 | H | **G** |
| NtBBLd1, NtBBLd2 | H | C |
| EcBBE P30986, CsTHCAS, AtBBE-like 13/15/22 | H | C |

The five candidates carry the bicovalent 8alpha-N1-histidyl/6-S-cysteinyl pair that
UniProt records for the monolignol oxidoreductases AtBBE-like 13/15
("The FAD cofactor is bound via a bicovalent 6-S-cysteinyl, 8alpha-N1-histidyl FAD
linkage", Q93ZA3 CC PTM). The nicotine-pathway paralogs BBLa/BBLb/BBLc have Gly at
the cysteine position, so the candidates do not even share the cofactor-attachment
state of the enzymes they were named after. Both states bind FAD, so this does not
argue against the FAD-binding annotations; it argues against BBL identity.

## 2. `nicat_bbl_search.py` -> `nicat_bbl_search.out`

Every *N. attenuata* UniProtKB entry carrying the BBE C-terminal domain
(`taxonomy_id:49451 AND xref:interpro-IPR012951`, 23 entries, 3 fragments under 400 aa
skipped) ranked by identity to NtBBLa, NtBBLc1 and NtBBLd1. Top of the ranking:

| rank | accession | gene | NtBBLa | NtBBLc1 | NtBBLd1 |
|---|---|---|---|---|---|
| 1 | A0A1J6IV92 | A4A49_00769 (Reticuline oxidase-like protein) | **93.1** | 83.4 | 64.3 |
| 2 | A0A1J6IW50 | FOX1_1 / A4A49_17187 | **88.7** | 82.9 | 64.8 |
| 3-20 | everything else, including all five reviewed candidates | | 36.7-41.9 | 36.2-42.2 | 37.3-44.4 |

So the *N. attenuata* orthologs of the characterised nicotine BBLs are
**A0A1J6IV92** (93.1% to NtBBLa, i.e. as close as the two tobacco homeologs are to
each other) and **A0A1J6IW50 / FOX1_1** (88.7%), neither of which is among the five
reviewed accessions, and neither of which is currently reviewed in this repository.

## Conclusions

1. None of the five reviewed accessions is an ortholog of a characterised
   nicotine-pathway BBL. Their "NaBBL candidate" labelling traces to the UniProt
   gene names `fox1`/`fox2` and to ARBA-propagated FUNCTION/PATHWAY/SUBCELLULAR
   LOCATION text on the family, not to any sequence comparison.
2. They are other BBE-like (PTHR32448) flavoproteins; the nearest characterised
   relatives of three of them are the apoplastic, cell-wall monolignol
   oxidoreductases AtBBE-like 13/15, which is consistent with the bicovalent FAD
   signature and with PANTHER/PAINT asserting `GO:0009505` plant-type cell wall,
   `GO:0045551` cinnamyl-alcohol dehydrogenase activity and `GO:0050268`
   coniferyl-alcohol dehydrogenase activity at the node seeded by At1g30760 and
   At2g34790 (`interpro/panther/PTHR32448/PTHR32448-paint.tsv`). It does not follow
   that the candidates are monolignol oxidoreductases: 61-62% identity across a
   large, substrate-promiscuous plant family is not a substrate assignment.
3. The FAD-binding and oxidoreductase annotations are supported; the nicotine
   biosynthetic process annotation and the vacuole annotation are not.
4. The *N. attenuata* nicotine-BBL candidates worth reviewing are A0A1J6IV92 and
   A0A1J6IW50.

## Caveats, and why they do not change the conclusion

- **The five sequences are WGS-preliminary.** Every entry carries UniProt's caution
  that it derives from a whole-genome-shotgun entry which is preliminary data, so a
  gene model could be partly wrong. A model error changes identities by a few percent
  at the margins; it cannot move a protein from 39% to the 88-93% range that the two
  genuine orthologs occupy.
- **The inventory sweep is not the whole proteome.** `nicat_bbl_search.py` queries
  `taxonomy_id:49451 AND xref:interpro-IPR012951` and skips entries under 400 aa, which
  excluded three fragments (145, 108 and 387 aa). A BBL ortholog missing from that set
  would be an additional candidate; it would not make any of the five one. The sweep's
  negative result is also not a bare absence: the same query returned the two
  high-identity orthologs at the top of its own ranking, so it demonstrably can return
  a positive.
- **The comparison set is 19 proteins, not 12680.** The statement that nothing outside
  the nicotine clade comes near it is a statement about the characterised members and
  the N. attenuata entries actually compared here, not a survey of the whole family.
