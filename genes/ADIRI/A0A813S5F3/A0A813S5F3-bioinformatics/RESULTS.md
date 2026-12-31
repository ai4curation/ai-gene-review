# The shikimate-pathway locus of *Adineta ricciae*: gene model, domain architecture, catalytic residues

## Scope and what this analysis does not address

Seven consecutive loci on contig `CAJNOR010000087` of the *Adineta ricciae*
reference proteome (`UP000663828`, assembly `GCA_905250095.1`) encode proteins
whose domains cover all seven steps from phosphoenolpyruvate plus erythrose
4-phosphate to chorismate. This analysis asks five questions about those
protein sequences and their annotation:

1. Does the locus encode a pentafunctional AROM-type protein, and does UniProt's
   current gene model represent it correctly?
2. Are the catalytic and ligand-binding residues of each step conserved against
   characterised reference enzymes?
3. What had UniProt already asserted about this locus, and what did the gene
   model cost the GO annotation?
4. (Reported with 3.) Which GO terms were lost, and by which route.
5. Is the split peculiar to this entry, or do other bdelloid rotifers show the
   same pattern?

**The pathway itself is not a finding of this analysis.** UniProt's deleted
entry for the single ORF already named it a pentafunctional AROM polypeptide,
gave it five EC numbers and assigned it to chorismate biosynthesis (section 3).
What is established here is the exact relationship between that deleted model
and the two entries that replaced it, the annotation loss that followed, and how
far the same fragmentation extends across the rest of Bdelloidea.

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
  not. Against yeast Aro7 the same protein conserves 2 of the 5 annotated sites
  that fall inside the compared domain, at 26.7% identity over 120 columns - a
  separate and equally weak comparison, tabulated per site below.
  `A0A815H5U2` against PheA is uninformative: five of PheA's seven recorded
  binding residues sit in its chorismate mutase domain, outside the prephenate
  dehydratase domain compared, and the remaining two did not align. No
  conclusion is drawn for either protein.

### Per-site detail for the two residue-level claims

Two of the gene reviews argue from individual sites rather than from the totals
above, so those sites are listed in full here. Both tables are the per-site
output of `analyze_cluster.py` (`results.json`, `residues[]`), regenerated
2026-12-19; the totals agree with the table above.

**Chorismate synthase, `A0A815HCD5` vs *E. coli* AroC `P12008`.** UniProt records
fourteen binding sites inside the compared domain, twelve for FMN and two for
NADP(+). Nine are conserved: eight of the twelve FMN contacts and one of the two
NADP(+) contacts.

| AroC site | ligand | rotifer residue | conserved |
|---|---|---|---|
| Arg48 | NADP(+) | Arg46 | yes |
| Arg54 | NADP(+) | Lys52 | no |
| Arg125 | FMN | Arg123 | yes |
| Ser126 | FMN | Ser124 | yes |
| Ser127 | FMN | Ser125 | yes |
| Asn238 | FMN | Pro246 | no |
| Ala239 | FMN | Ala247 | yes |
| Gly278 | FMN | Gly294 | yes |
| Lys293 | FMN | Lys309 | yes |
| Pro294 | FMN | Pro310 | yes |
| Thr295 | FMN | Pro311 | no |
| Ser296 | FMN | Ala312 | no |
| Ser297 | FMN | Thr313 | no |
| Arg319 | FMN | Arg335 | yes |

The four FMN mismatches fall in two stretches, Asn238 and
Thr295-Ser296-Ser297, while the Arg125-Ser126-Ser127 triad, Ala239, Gly278,
Lys293-Pro294 and the C-terminal Arg319 are retained.

**Chorismate mutase, `A0A813S7I5` vs yeast Aro7 `P32178`.** This alignment is
weak — 120 aligned columns, 26.7% identity, score 12 — and every site it tests
is an effector contact rather than a catalytic residue, because UniProt records
no `ACT_SITE` on Aro7 at all: its seven annotated positions are all `BINDING`.
Aro7's two L-tyrosine sites Arg75 and Arg76 fall outside the compared domain and
were not tested; of the five inside it, four are L-tryptophan contacts and one
is the L-tyrosine contact Thr145.

| Aro7 site | ligand | rotifer residue | conserved |
|---|---|---|---|
| Asn138 | L-tryptophan | Arg28 | no |
| Asn139 | L-tryptophan | Asn29 | yes |
| Gly141 | L-tryptophan | Ser31 | no |
| Ser142 | L-tryptophan | Asp32 | no |
| Thr145 | L-tyrosine | Thr39 | yes |

So the three sites that differ are all L-tryptophan effector contacts, and one
of the two retained is the L-tyrosine contact Thr145. The comparison therefore
sampled Aro7's allosteric regulatory site, which a minimal AroQ domain is not
expected to have, and says nothing either way about catalysis.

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

## 4. The split is not peculiar to this entry

Check 5 asks whether other bdelloid rotifers show the same pattern. It surveys
every UniProtKB entry in Bdelloidea (taxon 44578) that either carries one of the
pathway's Pfam domains or belongs to one of the pathway's PANTHER families.

**Both passes are necessary, and for opposite reasons.** A family signature is
built on the full-length protein, so a split model fails it by construction: a
family-only search would have missed the *A. ricciae* fragments, which is the
pattern being looked for. But a Pfam model also fails on an entry too short to
span it: the domain-only search returned 26 entries and missed `A0A814YPE7`, a
94 aa chorismate synthase that only the family pass finds. Neither query is
complete; the union, 27 entries across six species, is the survey.

### One species has the protein intact, and it is not this one

| Species | Entries | Steps with a domain | Steps 2–6 on one chain |
|---|---|---|---|
| *Didymodactylos carnosus* | 10 | 1–7 | **`A0A814M567`, 1533 aa** |
| *Adineta ricciae* | 8 | 1–7 | none |
| *Rotaria sordida* | 3 | 3, 4 | none |
| *Adineta steineri* | 3 | 2 | none |
| *Rotaria magnacalcarata* | 2 | none | none |
| *Rotaria socialis* | 1 | none | none |

`A0A814M567` of *D. carnosus* carries steps 2, 3, 4, 5 and 6 on a single 1533 aa
chain, is named "Pentafunctional AROM polypeptide", and sits in
`PANTHER:PTHR21090:SF5` — the same subfamily as the *A. ricciae* N-terminal
fragment. It is active, in the reference proteome, and carries
`GO:0004765` shikimate kinase activity. This is the control the *A. ricciae*
locus lacked: the same protein, in a sister genus, annotated whole.

**The split also splits the family assignment.** In *A. ricciae* the N-terminal
fragment `A0A813S5F3` is in `PTHR21090` (AROM/DEHYDROQUINATE SYNTHASE) and the
C-terminal fragment `A0A813RXU1` is in `PTHR21089` (SHIKIMATE DEHYDROGENASE).
One protein has become two entries in two different families, which is why no
single family review covers the locus.

### *Rotaria sordida* looks like the same failure, one stage worse

`A0A814RY97` (708 aa) is in `PTHR21089:SF1`, the same subfamily as the
*A. ricciae* C-terminal fragment, and carries steps 3 and 4. *R. sordida* has no
`PTHR21090` entry at all, and `A0A814RY97` has no `PF01202`: on this evidence the
C-half survives as an entry, the N-half does not appear, and the shikimate kinase
domain is absent even from the half that would carry it. Whether that reflects
real gene loss or a second fragmented model was not determined.

### No bdelloid has a standalone shikimate kinase

Two short entries carry `PF01202` with no other pathway domain, and one of them,
`A0A816AW95` (*D. carnosus*, 170 aa), is *named* "Shikimate kinase". The other,
`A0A820TEG7` (*R. magnacalcarata*, 109 aa), is named "ATPase AAA-type core
domain-containing protein". Neither is a shikimate kinase. `PF01202` is a domain of threonine
synthase as well as of shikimate kinase, and both entries sit in `PTHR43515`,
the family of the survey's eight entries that carry threonine synthase's own
domains, seven of them full-length at 704-743 aa.
The check flags them automatically, by that family membership rather than by a
hardcoded list, because at these lengths the PLP-binding domain that would
settle it is itself missing.

This is worth stating plainly: **`PF01202` is a false friend, and it is the most
likely source of the "Shikimate kinase" names on these entries.** The same
ambiguity sits behind the name on `A0A813RXU1`, where it happens to be right.
Discounting the false friends, the only shikimate kinase domains in Bdelloidea
are the one inside the intact *D. carnosus* AROM and the one on the *A. ricciae*
C-terminal fragment.

The survey's own PANTHER pass does not reach the shikimate kinase family. That
pass was seeded from the families the domain hits themselves fall in, and no
bdelloid entry falls in `PTHR21087` ("SHIKIMATE KINASE"), so the family is not in
the list. Queried on its own, `xref:panther-PTHR21087 AND taxonomy_id:44578`
returns 0 UniProtKB entries (checked 2026-12-19). The same query shape returns 5
for *E. coli* K-12 (`taxonomy_id:83333`), 18820 for Bacteria (`2`) and 2353 for
Eukaryota (`2759`), so the zero is a real absence rather than a malformed query;
the species taxon for *E. coli* (`562`, every strain) returns 37, so the 5 is the
K-12 figure alone. The negative is narrower than it looks: it is an absence from
UniProt's PANTHER cross-references across the six annotated bdelloid proteomes,
which rests on those proteomes' gene models, so it cannot separate a gene that is
absent from one that is split or missed - the failure this analysis is about.

### The *A. ricciae* reference proteome is the more duplicated of the two

Both *A. ricciae* proteomes come from the same isolate, and UniProt gives them the
same BUSCO score of 90:

| Proteome | Assembly | Proteins | BUSCO complete | of which duplicated | Fragmented | Missing |
|---|---|---|---|---|---|---|
| `UP000663828` (reference) | GCA_905250095.1 | 64,111 | 839/954 | 715 (85%) | 24 | 91 |
| `UP000663852` | GCA_905250025.1 | 49,015 | 846/954 | 386 (46%) | 18 | 90 |
| `UP000663829` (*D. carnosus*) | GCA_905250885.1 | 46,721 | 790/954 | 183 (23%) | 42 | 122 |

The summary score hides the difference that matters here. The reference proteome
carries 15,096 more proteins than the other assembly of the same genome and has
85% of its complete BUSCOs duplicated against 46%. That is a property of the
assembly, not of the organism, and it is the proteome the split entries come
from. It does not by itself show that the split model is the wrong one — the
reference also recovers slightly fewer complete BUSCOs and slightly more
fragmented ones, so neither assembly is uniformly better — but it is direct
evidence that this assembly's gene models are the more redundant.

### Chorismate synthase in *D. carnosus* is itself fragmented

*A. ricciae* has one chorismate synthase entry; *D. carnosus* has five, which is
the opposite pattern to the AROM and suggests fragmentation is not confined to
one locus or one species. Aligned against *E. coli* AroC (`P12008`, 361 aa):

| Entry | Length | Covers AroC | % identity over aligned columns |
|---|---|---|---|
| `A0A815P1J2` | 306 aa | 23–361 | 45.0 |
| `A0A815S5V5` | 338 aa | 34–352 | 49.2 |
| `A0A815YX62` | 235 aa | 3–250 | 40.0 |
| `A0A814YMA5` | 143 aa | 229–361 | 39.8 |
| `A0A814YPE7` | 94 aa | 105–184 | 27.5 |
| `A0A815HCD5` (*A. ricciae*) | 372 aa | 3–356 | 48.0 |

Two of the *D. carnosus* entries span nearly the whole reference, so the enzyme
itself is not missing from this genome. Two more tile it: `A0A815YX62` covers the
N-terminal two-thirds and `A0A814YMA5` the C-terminal third, meeting at about
residue 230. The fifth, `A0A814YPE7`, is a short internal piece covering 80
residues in the middle.

Pairwise identities among the five run from 23% to 89%, and the spread is mostly
an artefact of how little the short entries overlap. The lowest value,
`A0A814YMA5` against `A0A814YPE7` at 23.1%, rests on 13 aligned columns between
two entries whose reference spans do not overlap at all, and is meaningless as a
divergence estimate. Among the pairs that do overlap substantially — 190 aligned
columns or more — identities run from 68% to 84%. These are therefore divergent
copies rather than near-identical haplotype duplicates, but whether
*D. carnosus* has several real chorismate synthase genes, one gene split across
models, or both, is not settled by protein sequence alone.

### The annotation route, read on the intact ortholog

The intact *D. carnosus* AROM lets the central claim of section 3 be checked
directly rather than inferred. Reading the WITH/FROM column of its GOA file, the
support for each activity is:

| GO term | Supported by |
|---|---|
| `GO:0003855` 3-dehydroquinate dehydratase | `InterPro:IPR001381`, `InterPro:IPR008289`, `EC:4.2.1.10` |
| `GO:0003856` 3-dehydroquinate synthase | `InterPro:IPR008289`, `InterPro:IPR016037`, `EC:4.2.3.4` |
| `GO:0003866` EPSP synthase | `InterPro:IPR006264`, `InterPro:IPR008289`, `EC:2.5.1.19`, `PANTHER:PTN008574457` |
| `GO:0004764` shikimate 3-dehydrogenase | `InterPro:IPR008289`, `InterPro:IPR013708`, `EC:1.1.1.25` |
| **`GO:0004765` shikimate kinase** | **`InterPro:IPR008289`, `EC:2.7.1.71`** |

Every other activity has at least one single-domain InterPro signature behind it
— `IPR001381`, `IPR016037`, `IPR006264`, `IPR013708` — which a fragment inherits
along with the domain. Shikimate kinase has none: its only two routes are
`IPR008289`, the full-length AROM signature, and the EC number that the
full-length family assignment confers. Both are properties of the whole protein.

That is why `GO:0004765` is the one activity that cannot survive a split, and it
is read here off UniProt's own annotation of the intact ortholog rather than
reasoned from the InterPro entry list.

## Caveats

- Nothing here tests catalytic activity. Domain presence and residue
  conservation are consistent with function and do not establish it.
- Nothing here tests whose genome this is. The contamination question is open
  and is not touched by this analysis.
- The weak alignments at steps 3–5 reflect comparison against bacterial
  standalone enzymes. They are the wrong comparators for AROM-type domains and
  the low identities should not be read as evidence of pseudogenisation.
- `PF01488` is not detected in the rotifer protein. The intact *D. carnosus*
  AROM also lacks it while carrying every other step-4 domain, which makes a
  lineage feature more likely than a per-entry threshold effect, but neither was
  established here.
- `A0A814YPE7` (94 aa) has no Pfam match, so its only domain-level evidence of
  identity is its PANTHER family. Its alignment to AroC (105–184, 27.5%) is
  consistent with that assignment but is too short and too weak to confirm it
  independently.
- The survey reads UniProtKB entries, not genomes. An absence in the table is an
  absence from the protein set of the assembly UniProt holds, which is not the
  same as absence from the organism. *A. vaga* and *M. quadricornifera*, the two
  species most discussed in this literature, have no UniProt proteome and so do
  not appear at all.
- The single-ORF model comes from a different assembly of the same clonal
  culture than the reference proteome: it is `CAF1349967.1` on contig
  `CAJNOJ010000263` of `UP000663852` (GCA_905250025.1), while the two-protein
  model is `CAF0791179.1` and `CAF0791160.1` on contig `CAJNOR010000087` of the
  reference proteome `UP000663828` (GCA_905250095.1). Which assembly's gene
  model is right was not determined here; the point is only that they disagree,
  and that the disagreement has an annotation consequence.
