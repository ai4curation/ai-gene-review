# The shikimate-pathway locus of *Adineta ricciae*: gene model, domain architecture, catalytic residues

## Scope and what this analysis does not address

Seven consecutive loci on contig `CAJNOR010000087` of the *Adineta ricciae*
reference proteome (`UP000663828`, assembly `GCA_905250095.1`) encode proteins
whose domains cover all seven steps from phosphoenolpyruvate plus erythrose
4-phosphate to chorismate. This analysis asks four questions about those
protein sequences and their annotation:

1. Does the locus encode a pentafunctional AROM-type protein, and does UniProt's
   current gene model represent it correctly?
2. Are the catalytic and ligand-binding residues of each step conserved against
   characterised reference enzymes?
3. What had UniProt already asserted about this locus, and what did the gene
   model cost the GO annotation?
4. (Reported with 3.) Which GO terms were lost, and by which route.

**The pathway itself is not a finding of this analysis.** UniProt's deleted
entry for the single ORF already named it a pentafunctional AROM polypeptide,
gave it five EC numbers and assigned it to chorismate biosynthesis (section 3).
What is established here is the exact relationship between that deleted model
and the two entries that replaced it, and the annotation loss that followed.

**It does not address whether this DNA is in the rotifer's own genome.** No
contamination test, read-linkage check, phylogeny or horizontal-transfer
analysis was run here. Everything below is agnostic to that question: the
sequences are whatever they are, and the gene-model and annotation findings hold
either way. Nothing here shows that any of these proteins is catalytically
active; no experimental data on any of them exists.

Reproduce with:

```bash
uv run python fetch_data.py
uv run python analyze_cluster.py
```

`fetch_data.py` downloads every input from UniProt (including the archived
flat file of the deleted entry) and InterPro into `data/`;
`analyze_cluster.py` writes `results.json` and prints the report. No result is
written into either script.

## 1. The locus is a split pentafunctional AROM

UniProt holds two models of the same stretch of sequence:

| model | accession | length | status |
|---|---|---|---|
| single ORF | UniParc `UPI001A6B5B7F` | 1532 aa | its UniProtKB accession `A0A815HD89` is **deleted** ("Not part of a reference proteome") |
| two ORFs | `A0A813S5F3` + `A0A813RXU1` | 827 + 696 aa | both current, both in the reference proteome |

The two current proteins reconstruct the single ORF almost exactly:

- `A0A813S5F3` residues 1–825 are identical to single-ORF residues 1–825. Its
  last two residues, `SK`, are not in the single-ORF model.
- `A0A813RXU1` is identical to single-ORF residues 837–1532, over its whole
  length.
- Single-ORF residues **826–836** (`KCSSIRIFLIG`, 11 aa) are assigned to neither
  protein.

So the reference proteome divides one AROM-sized reading frame into two protein
entries and drops eleven residues at the join.

### The split falls inside the shikimate kinase P-loop

The Walker A motif of the shikimate kinase domain in the single-ORF model is
**`GMPCSGKS` at residues 836–843**, directly homologous to `GMRAAGKT` at 895–902
in the yeast pentafunctional AROM (ARO1, `P08566`):

```
rotifer single ORF  831  RIFLIG MPCSGKST MARFI  849
yeast ARO1          891  VVIIGM RAAGKTTI SKWCA  909
                              ^ split: A0A813RXU1 begins at 837
```

`A0A813RXU1` begins at residue 837, the **second** residue of the motif. The
initial glycine, G836, falls in the unassigned gap. Neither current protein
model contains the P-loop whole.

### Domain order matches the fungal AROM step for step

| domain (Pfam) | rotifer single ORF | yeast ARO1 |
|---|---|---|
| 3-dehydroquinate synthase, N (PF01761) | 72–183 | 72–184 |
| 3-dehydroquinate synthase, C (PF24621) | 186–332 | 186–365 |
| EPSP synthase (PF00275) | 383–800 | 411–865 |
| shikimate kinase (PF01202) | 839–996 | 897–1061 |
| type I 3-dehydroquinate dehydratase (PF01487) | 1015–1239 | 1078–1303 |
| shikimate dehydrogenase, substrate binding (PF08501) | 1253–1338 | 1311–1393 |
| shikimate/quinate 5-dehydrogenase (PF01488) | *not detected* | 1430–1505 |
| shikimate dehydrogenase, C-terminal (PF18317) | 1490–1513 | 1556–1581 |

(Rotifer coordinates are the fragment coordinates mapped onto the single ORF:
`A0A813S5F3` positions are unchanged, `A0A813RXU1` positions + 836.)

The order is identical and the positions are close throughout. PF01488 is not
detected in the rotifer protein, though the region between PF08501 and PF18317
does align to the *E. coli* shikimate dehydrogenase NADP-binding region (below),
so this is more likely a model-matching threshold than a missing domain.

### The remaining two steps are separate proteins

Steps 1 and 7 are not part of the AROM-type protein, matching the fungal
arrangement, where DAHP synthase and chorismate synthase are also standalone:

| locus | accession | length | domain | step |
|---|---|---|---|---|
| `XAT740_LOCUS2492` | `A0A813S7H2` | 382 | PF00793 DAHP synthetase I, 50–346 | 1 |
| `XAT740_LOCUS2490` + `XAT740_LOCUS2489` | `A0A813S5F3` + `A0A813RXU1` | 1532 (joined) | AROM, above | 2–6 |
| `XAT740_LOCUS2493` | `A0A815HCD5` | 372 | PF01264 chorismate synthase, 8–361 | 7 |

Three further loci sit in the same stretch and act downstream of chorismate or
on its branches: `XAT740_LOCUS2491` (`A0A813S7I5`, 648 aa, chorismate mutase
PF01817 33–110 plus chorismate-binding PF30495 208–642), `XAT740_LOCUS2494`
(`A0A815H5U2`, 189 aa, prephenate dehydratase PF00800 4–185) and
`XAT740_LOCUS2495` (`A0A813S5L8`, 118 aa, no Pfam match).

## 2. Catalytic and ligand-binding residue conservation

For each step, every `ACT_SITE` and `BINDING` residue that UniProt records on a
characterised reference was transferred through a global alignment of the two
proteins' **matching Pfam domain** (padded 40 residues), not of the whole
sequences — a local alignment of two multidomain proteins settles on the wrong
domain pair, which is how an earlier run of this analysis produced spuriously
poor scores for the branch enzymes.

| rotifer protein | step | reference | identity | sites conserved |
|---|---|---|---|---|
| `A0A813S7H2` | 1 DAHP synthase | *E. coli* AroG `P0AB91` | 49.3% | **7/7** |
| `A0A813S7H2` | 1 DAHP synthase | yeast Aro4 `P32449` | 45.2% | **7/7** |
| `A0A813S5F3` | 2 DHQ synthase | *E. coli* AroB `P07639` | 36.7% | 16/22 |
| `A0A813RXU1` | 3 DHQ dehydratase | *E. coli* AroD `P05194` | 19.5% | 7/10 |
| `A0A813RXU1` | 4 shikimate dehydrogenase | *E. coli* AroE `P15770` | 26.4% | 14/23 |
| `A0A813RXU1` | 5 shikimate kinase | *E. coli* AroL `P0A6D7` | 23.6% | 8/12 |
| `A0A813RXU1` | 5 shikimate kinase | *E. coli* AroK `P0A6E1` | 24.2% | 9/12 |
| `A0A813S5F3` | 6 EPSP synthase | *E. coli* AroA `P0A6D3` | 41.2% | **15/15** |
| `A0A815HCD5` | 7 chorismate synthase | *E. coli* AroC `P12008` | 48.0% | 9/14 |

Reading of these numbers:

- **Steps 1, 6 and 7 are strongly supported.** DAHP synthase conserves every
  annotated site against both a bacterial and a fungal reference; EPSP synthase
  conserves all fifteen at 41% identity; chorismate synthase conserves nine of
  fourteen at 48% identity, the five mismatches all FMN or NADP contacts rather
  than the catalytic core.
- **Steps 2–5 are weaker and the mismatches are concentrated in cofactor
  contacts.** For DHQ synthase all six mismatches are NAD(+) binding residues;
  for shikimate dehydrogenase six of nine are NADP(+) contacts. Steps 3, 4 and 5
  align to their *E. coli* references at only 19–26% identity. Fungal-type AROM
  domains are genuinely divergent from the standalone bacterial enzymes, so a
  low score here is expected and is **not** evidence against the activity — but
  it is also not evidence for it. A proper test would align against AROM-type
  domains specifically.
- The branch enzymes are **not** resolved by this method. `A0A813S7I5` against
  *E. coli* EntC conserves 5/14 sites at 27.9% identity and mismatches the
  annotated active site (E197 → S465), which would argue against isochorismate
  synthase activity if the alignment were trustworthy at that identity; it is
  not. `A0A815H5U2` against PheA is uninformative: five of PheA's seven recorded
  binding residues sit in its chorismate mutase domain, outside the prephenate
  dehydratase domain compared, and the remaining two did not align. No
  conclusion is drawn for either protein.

## 3. What UniProt already asserted, and what the split cost

**This locus was not an undescribed pathway.** UniProt's own entry for the
single ORF, `A0A815HD89`, already carried the whole thing. Its archived flat
file (UniSave, 15 versions, latest entry version 15 of 28-JAN-2026, fetched by
`fetch_data.py`) records:

- `DE RecName: Full=Pentafunctional AROM polypeptide`, assigned by the curated
  UniRule system **`PIRNR000514`**, with all five domain names and all five EC
  numbers: `4.2.3.4`, `2.5.1.19`, `2.7.1.71`, `4.2.1.10`, `1.1.1.25`.
- `CC -!- PATHWAY: Metabolic intermediate biosynthesis; chorismate
  biosynthesis` and `DR UniPathway; UPA00053; UER00085`.
- Eleven GO cross-references, **including `GO:0004765` shikimate kinase
  activity**, which arrived by `IEA:UniProtKB-EC` from EC `2.7.1.71` — that is,
  from the PIRNR-assigned EC number, not from InterPro2GO — and `GO:0009423`
  chorismate biosynthetic process by `IEA:UniProtKB-UniPathway`.

So the pentafunctional identification, the complete chorismate pathway and the
shikimate kinase activity were all already asserted by UniProt. Nothing in this
analysis discovered them. What the analysis adds is the precise correspondence
between the deleted model and the two live entries (section 1), and the
quantified annotation regression below.

**Four GO terms that the deleted entry carried are on neither live fragment**,
comparing the archived record against the two committed GOA files:

| lost term | name | route on the deleted entry |
|---|---|---|
| `GO:0004765` | shikimate kinase activity | `IEA:UniProtKB-EC` (EC 2.7.1.71) |
| `GO:0005524` | ATP binding | `IEA:UniProtKB-KW` |
| `GO:0008652` | amino acid biosynthetic process | `IEA:UniProtKB-KW` |
| `GO:0046872` | metal ion binding | `IEA:UniProtKB-KW` |

All four trace to the same cause: the name, keywords and EC numbers came from
`PIRNR000514`, a **full-length** rule, and neither fragment matches it. The
C-terminal half's name is now `Shikimate kinase` from `Google:ProtNLM`, a
machine-learning model, carrying no EC number at all — so the `UniProtKB-EC`
route to `GO:0004765` no longer exists on it. `GO:0009423` does survive on both
halves, by UniRule on the N-half and TreeGrafter on the C-half.

### The InterPro route was also closed, independently

Comparing InterPro entries on the intact yeast AROM with those on the two
fragments, six entries are present on the intact protein and on neither
fragment. One of them would have supplied the lost activity term:

**`IPR008289` Pentafunctional AroM protein** maps to six GO terms:
`GO:0003855`, `GO:0003856`, `GO:0003866`, `GO:0004764`, `GO:0004765` and
`GO:0009073`. Its only signatures are **HAMAP `MF_03143` and PIRSF
`PIRSF000514`**, both full-length models, which cannot match an 827 aa or 696 aa
fragment of a 1532 aa protein.

Five of those six terms are recovered anyway, because each is also carried by a
single-domain entry that does match a fragment — `IPR016037` gives
`GO:0003856`, `IPR006264` gives `GO:0003866`, `IPR001381` gives `GO:0003855`,
`IPR022893` gives `GO:0004764`.

**`GO:0004765` shikimate kinase activity is the exception, and is lost.** The
three single-domain shikimate-kinase InterPro entries carry no InterPro2GO
mapping at all:

| entry | name | InterPro2GO |
|---|---|---|
| `IPR031322` | Shikimate kinase/gluconokinase | none |
| `IPR000623` | Shikimate kinase/Threonine synthase-like 1 | none |
| `IPR023000` | Shikimate kinase, conserved site | none |

`A0A813RXU1` carries `IPR031322` (3–160) and `IPR027417` (P-loop NTPase
superfamily, 1–153), neither of which maps to a GO term. It does **not** carry
`IPR000623` or `IPR023000`, which the intact yeast AROM does.

So both available routes to `GO:0004765` are gated on the full-length protein:
the EC route through `PIRNR000514`, which is the one that actually delivered the
term before deletion, and the InterPro2GO route through `IPR008289`, which would
have delivered it too. The split closes both at once, and no single-domain
signature can substitute.

The consequence is checkable in the GOA files in this directory's sibling gene
folders: across all six annotated proteins of the locus, **26 GO annotation rows
exist and not one of them is `GO:0004765`**. As GOA currently stands, six of the
seven steps to chorismate are annotated on these proteins and step 5 is not —
not because the sequence lacks a shikimate kinase domain, which Pfam and
InterPro both detect, and not because UniProt never asserted the activity, which
it did until the single-ORF entry was deleted, but because every route to the
term needs the unsplit protein.

This is an annotation artefact of the gene model, not a biological gap, and it
is a **regression**: the information was present in UniProt and was lost, which
is a stronger and more actionable claim than a gap would have been. It is worth
stating precisely because the completeness of this pathway is the whole point of
interest in the locus: anyone counting annotated steps in GO today would find
six, and conclude the pathway is incomplete.

## Caveats

- Nothing here tests catalytic activity. Domain presence and residue
  conservation are consistent with function and do not establish it.
- Nothing here tests whose genome this is. The contamination question is open
  and is not touched by this analysis.
- The weak alignments at steps 3–5 reflect comparison against bacterial
  standalone enzymes. They are the wrong comparators for AROM-type domains and
  the low identities should not be read as evidence of pseudogenisation.
- `PF01488` is not detected in the rotifer protein. Whether that is a real
  difference from the fungal AROM or a threshold effect was not determined.
- The single-ORF model comes from a different assembly of the same clonal
  culture than the reference proteome. Which assembly's gene model is right was
  not determined here; the point is only that they disagree, and that the
  disagreement has an annotation consequence.
