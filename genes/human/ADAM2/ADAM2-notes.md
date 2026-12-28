# ADAM2 (fertilin beta / PH-30 beta / cancer-testis antigen 15; UniProt Q99965) — review notes

## Sources used

- `ADAM2-goa.tsv`: **17 rows, no positive experimental evidence code** (confirmed against
  QuickGO, which returns 17 annotations for `UniProtKB:Q99965`). By code: **6 IBA**
  (`grep -cP '\tIBA\t'` = 6), **6 IEA** (`grep -cP '\tIEA\t'` = 6), **5 TAS**
  (`grep -cP '\tTAS\t'` = 5). By reference: `GO_REF:0000033` = 6 (GO_Central PAINT),
  `GO_REF:0000002` = 3 (InterPro2GO), `GO_REF:0000044` = 1 (UniProt SubCell),
  `GO_REF:0000107` = 2 (Ensembl Compara), `PMID:9041139` = 4 (PINC),
  `Reactome:R-HSA-1297338` = 1. By aspect: **5 MF, 6 BP, 6 CC**
  (`grep -c molecular_function` = 5, `biological_process` = 6, `cellular_component` = 6).
  Twelve distinct terms; `GO:0005886` appears on three rows, `GO:0004222`, `GO:0006508`
  and `GO:0008237` on two each, the other eight once. **No ND rows, no NOT rows, no
  byte-identical duplicate rows.**
- `ADAM2-uniprot.txt` (entry version 203, 2026-11-04). **735 aa, 82457 MW** read off the
  SQ line. Signal 1–16; propeptide 17–174; mature chain 175–735; TOPO_DOM extracellular
  175–686; TRANSMEM 687–707 (Helical, `ECO:0000255`); TOPO_DOM cytoplasmic 708–735.
  Domains: Peptidase M12B 178–375, Disintegrin 384–473, EGF-like 612–645. Five N-glycan
  sites, seven disulfides. **No `ACT_SITE` and no `BINDING` feature anywhere in the
  feature table.** Two isoforms; isoform 2 (`VSP_005471`) is "Missing" residues 172–190,
  which removes the first 13 residues of the Peptidase M12B domain (178–375) and leaves
  the disintegrin loop (449–453) and every other domain intact. `PE 1: Evidence at
  protein level`.
- `ADAM2-deep-research-affinage.md` (16 citations; audited below — two findings are
  mis-attributed to the alpha subunit, and one GO grounding is wrong).
- `reactome/R-HSA-1297338.md` — the cached Reactome entry behind the one Reactome TAS row.
  The second Reactome cross-reference on the UniProt record, `R-HSA-2534343`, has **no
  cached file** in `reactome/`, and nothing is quoted from it here.
- `interpro/panther/PTHR11905/PTHR11905-paint.tsv` — the cached PAINT slice. It carries
  all three PAINT nodes behind this gene's six IBA rows (`PTN000224844`, `PTN000224851`,
  `PTN002628683`) in its 35 data lines, **and an IKR loss of exactly the two faulted terms at
  a fourth node**
  (see "The PAINT loss that already exists").
- `interpro/panther/PTHR11905/PTHR11905-entries.csv` — 357 representative entries
  (a representative subset, so a lead and not proof). ADAM2 sits in `PTHR11905:SF108`,
  whose 7 entries are all mammalian ADAM2 orthologues.
- `interpro/panther/PTHR11905/PTHR11905-metadata.yaml` — note its family description is
  flagged `is_llm: true`, `is_reviewed_llm: false`, so it is not cited as evidence.
- `rules/arba/_interpro2go.txt` (committed snapshot, `!version date: 2025/09/01`) — used
  to identify which cited signatures actually carry the faulted terms.
- QuickGO REST: obsoletion and `relations=is_a,part_of` ancestry for every GO id used
  here; the mouse (`Q60718`) and rat (`Q63202`) orthologue annotation sets in full;
  donor identity checks. NCBI eutils (`db=gene`, `[Source ID]` queries plus `efetch`
  confirmation of the RGD cross-reference) for every MGI/RGD/FlyBase donor id.
  EBI dbfetch for the six non-human ADAM2 orthologue sequences.
- Europe PMC title search (87 hits for fertilin/ADAM2/PH-30); `just fetch-pmid` for every
  PMID cited. Of the cached files, **only `PMID:21060781` and `PMID:27341348` have
  `full_text_available: true`** (checked by grep); every other quote below is from the
  cached abstract and is labelled as such.
- Blocked here: rest.uniprot.org, current.geneontology.org, data.pantherdb.org,
  reactome.org, alliancegenome.org, informatics.jax.org, rest.genenames.org,
  rest.ensembl.org. **No `ADAM2-phylo.yaml` exists and none could be generated**, so the
  cached PAINT export stands in for the tree throughout. No node *placement* is disputed
  on topology grounds; the claims made are about what the seeds are and about a loss that
  PAINT has already recorded elsewhere in the family.

## Summary of core function

ADAM2 is a **testis-specific, catalytically dead ADAM**. It has the full ADAM
architecture — prodomain, metalloprotease-like domain, disintegrin domain, cysteine-rich
region, EGF-like repeat, single transmembrane helix and a short cytoplasmic tail — and it
is a genuine, expressed, Swiss-Prot-reviewed protein (`PE 1`). What it does *not* have is
catalysis, and UniProt says so in its own FUNCTION block: "This is a non catalytic
metalloprotease-like protein."

Three independent sequence facts confirm that, and they are the backbone of this review:

1. **The zinc-binding catalytic motif is absent outright.** The consensus adamalysin
   motif is HEXXHXXGXXH followed by the Met-turn aspartate. Searching the 735-residue
   Q99965 sequence for `H[A-Z]{3}H[A-Z]{2}G[A-Z]{2}H` returns **nothing**; so does a
   search for the bare `HExxH`, because the sequence contains **no `HE` dipeptide at
   all**. The same two searches over the catalytically active comparators held in this
   repository return the canonical motif in every case and at one position each —
   ADAM9 `HELGHNLGMNHD` at 347, ADAM17 `HELGHNFGAEHD` at 405, ADAM10 `HEVGHNFGSPHD` at
   383 — so the search is not one that silently returns nothing.
2. **The individual catalytic residues are substituted.** Aligning the Peptidase M12B
   domains of ADAM2 (178–375) and ADAM9 (212–406; ADAM9 is itself one of the seeds of the
   IBA being challenged) with BLOSUM62 gives an unambiguous alignment (score 316) through
   the catalytic region:

   | ADAM9 (Q13443, SV 1) | role | ADAM2 (Q99965, SV 2) |
   |---|---|---|
   | His347 | Zn ligand 1 | **Gln313** |
   | Glu348 (`ACT_SITE`) | catalytic general base | **Leu314** |
   | His351 | Zn ligand 2 | **Leu317** |
   | His357 | Zn ligand 3 | **Tyr323** |
   | Asp358 | Met-turn Asp | Asp324 (retained) |

   ADAM9 reads `...TFASIVAHELGHNLGMNHDDGRDCSC...`; ADAM2 reads
   `...ESLAVILAQLLSLSMGITYDDINKCQ...`. All three zinc ligands and the catalytic
   glutamate are gone; only the downstream Met-turn aspartate survives.
3. **PROSITE agrees.** The UniProt entry matches `PS50215` ADAM_MEPRO (the profile,
   which scores the fold) but carries **no `PS00142` ZINC_PROTEASE** line. ADAM9 and
   ADAM17, the catalytically active comparators checked in this repository
   (`genes/human/ADAM9`, `genes/human/ADAM17`), both carry `PS00142` and both carry
   `ACT_SITE` and three catalytic `BINDING Zn(2+)` features; ADAM2 carries none of these.

The loss is **subfamily-wide, not human-specific**. All seven representative members of
`PTHR11905:SF108` — human Q99965, mouse Q60718, rat Q63202, bovine O77780, macaque
Q28478, guinea pig Q60411 and rabbit Q28660 — lack `H[A-Z]{3}H[A-Z]{2}G[A-Z]{2}H`
(sequences pulled from EBI dbfetch and searched directly). Six of the seven contain no
`HExxH` at all; the single exception is macaque Q28478, whose `HEDSHKMWIKDG` at position
581 lies in the cysteine-rich region, roughly 200 residues past the Peptidase M12B domain,
and lacks both the glycine and the third histidine of the zinc site (human Q99965 reads
`HADSQKMWIKDG` at the aligned position). Two further non-catalytic human ADAMs held in
this repository behave the same way: ADAM5 (which UniProt also calls "a non catalytic
metalloprotease-like protein") and ADAM22 carry neither motif, and neither carries
`PS00142` or an `ACT_SITE` feature. That is what makes this a PAINT-node question rather
than a one-gene annotation question.

What ADAM2 does instead, in rodents, is **assemble and present other ADAMs on the germ-cell
and sperm surface**, and, through its **disintegrin loop**, mediate cell–cell adhesion.
Both of those are developed below, and both come with a human caveat that dominates this
review.

## The human caveat: ADAM2 is a real gene, but its mouse mechanism cannot run in humans

The task brief asked whether human ADAM2 is a pseudogene. **It is not.** What is
pseudogenised in humans is its *partner*, fertilin **alpha** (ADAM1). Three independent
records say so:

- UniProt's own MISCELLANEOUS block on Q99965: "In mammals, exists as a heterodimer
  composed of an alpha and beta subunits. In human, fertilin subunit alpha is a
  pseudogene." (This is a statement about ADAM1, on the ADAM2 record.)
- `PMID:9032439` (abstract only), "The human fertilin alpha gene is non-functional:
  implications for its proposed role in fertilization".
- `PMID:27341348` (full text), discussion: "In humans, ADAM1 is a pseudogene and ADAM3 is
  a non-functional gene [1]."

ADAM2 itself is Swiss-Prot reviewed at `PE 1: Evidence at protein level`, and
`PMID:27341348` is the paper that established the human protein directly: "We found that
human ADAM2 exists as a 100-kDa protein in testis."

But the same paper is the single most consequential result for this review, because it
also shows the protein is **absent from human sperm**:

- "Moreover, anti-hADAM2-CyT did not detect any protein band in human sperm (Figs 5D and
  6D)."
- "These results suggest that ADAM2 is not expressed in human sperm."
- "Although other ADAMs, including ADAM29, ADAM30, and ADAM32, were detected in the
  previous proteomic analyses of human sperm, ADAM2 was not (Table 1) [48–54]."
- Loading controls were run: "All of these marker proteins were detected at their expected
  molecular sizes (Fig 7), confirming the integrity of the human sperm proteins studied
  herein." PRKACA, PRKAR1A, HSPA5, ADAM7, TUBA and GAPDH were all detected, so the
  negative is a real negative and not a degraded sample.

Human ADAM2 **does** appear to be in a complex in human testis, which matters for the
`GO:0032991` row:

- "When gels were run with a low (0.3%) concentration of SDS without pre-boiling of the
  samples, the 80-kDa ADAM2 protein and additional bands with higher molecular weights
  (140 and 160 kDa) were seen in both monkey and human testes (Fig 9A–9D)."
- "These data suggest that ADAM2 may form complexes in monkey and human testes."

So the human picture is: **expressed in testicular germ cells (spermatids), apparently in
a complex, not on sperm, with both of its canonical rodent partners non-functional.** The
authors draw the obvious conclusion and leave the function open: "Thus, we speculate that
human ADAM2 could associate with a yet-unknown protein in spermatogenic cells to regulate
fertilization-related sperm proteins."

Every sperm-stage process term on the human entry therefore rests on rodent biology that
cannot be transferred intact.

## The rodent mechanism, and how the classic model was revised

The 1998 knockout is the origin of the sperm-binding annotations. `PMID:9743500`
(Cho et al., *Science*; abstract only): "Sperm from mice lacking fertilin beta were shown
to be deficient in sperm-egg membrane adhesion, sperm-egg fusion, migration from the
uterus into the oviduct, and binding to the egg zona pellucida." The same abstract is
already careful about mechanism: "Fertilin could also have a direct role in sperm-zona
binding or oviduct migration; alternatively, the effects on these functions could result
from the absence of fertilin activity during spermatogenesis."

That alternative is what later work established. **`PMID:11319869`** (Nishimura et al.;
abstract only) is the pivot: "We found deletion of either ADAM gene resulted in the loss
of multiple gene products. This loss of multiple gene products (sperm membrane proteins)
appears to result from a novel, developmental mechanism during sperm differentiation.
Because the altered sperm protein expression must be responsible for the fertilization
defects, our data suggest new models for the molecular basis of the affected steps in
fertilization."

The missing partner was identified as ADAM3 (cyritestin):

- `PMID:15194697` (abstract only): the ADAM1a/ADAM2 complex "is required for the
  appearance of ADAM3 (cyritestin) on the sperm surface".
- `PMID:16014818` (abstract only): in Adam2-null mice ADAM3 "is synthesized at normal
  levels" and passes the Golgi "but fails to reach the cell surface".
- `PMID:17439939` (abstract only): ADAM2 and ADAM3 form a complex on testicular germ cells
  and cauda epididymal sperm, and calnexin is a component of it.
- `PMID:16407499` and `PMID:19129510` (abstracts only) extend the dependency: ADAM5,
  ADAM7, ADAM4 and ADAM6 levels are all reduced in Adam2-null sperm.

And the **fusion** half of the 1997 model was specifically tested and rejected.
`PMID:16407235` (abstract only), title: "Mouse sperm lacking ADAM1b/ADAM2 fertilin can
fuse with the egg plasma membrane and effect fertilization". Its conclusion: "These
results suggest that mouse ADAM1b/ADAM2 fertilin may play a crucial role not in the
sperm/egg fusion but in the appearance of these two ADAMs on the sperm surface." The
ADAM1b-null sperm in that study lost surface ADAM2 and still fused normally, so this is a
direct test of ADAM2's contribution to fusion, not an argument from absence.

There is also a species trap in the fusion literature. The fusion *peptide* studied in
`PMID:8161498` and `PMID:9266484` is residues ~89–111 of **PH-30 alpha**, i.e. ADAM1, not
ADAM2. `PMID:8161498`: "the fragment identified on the alpha-subunit of PH-30 as a
putative fusion peptide is indeed a good candidate for this role". `PMID:9266484` studies
"residues 90-111 and 89-111 of PH-30 alpha". ADAM2 *is* the beta subunit; there is no
"ADAM2 alpha subunit". And in human, ADAM1 is the pseudogene. See the Affinage audit.

## The disintegrin loop: the best-supported activity, and the one that survives into human

The disintegrin domain is where the adhesion function sits, and here the residue evidence
runs the other way — human ADAM2 *retains* what matters.

- `PMID:7593287` (abstract only): the mouse disintegrin loop carries QDE in place of RGD,
  and "peptides containing this QDE sequence decrease sperm-egg binding and fusion by
  approximately 70%".
- `PMID:10713078` (abstract only) localises the requirement to one residue: "the terminal
  aspartic acid residue is the critical functional amino acid", while "substitutions at
  the first D have virtually no effect".
- Mouse Q60718 carries that loop as `QDECD` at **453–457** (Gln453, Asp454, Glu455,
  Cys456, Asp457). A full-length BLOSUM62 global alignment of Q60718 against Q99965
  (60.1% identity) maps **mouse Asp457 → human Asp453**, i.e. **the critical terminal
  aspartate is conserved in human**; what changed is the first two positions,
  mouse Gln453-Asp454 → human Phe449-Glu450, which includes exactly the "first D" the
  paper found dispensable. Human therefore reads `FEECD` at 449–453 where mouse reads
  `QDECD` at 453–457. UniProt records the substitution independently in its DOMAIN notes:
  Q99965 says "A tripeptide motif (FEE) within disintegrin-like domain", Q60718 says the
  same sentence with "(QDE)".
- The integrin partners are rodent work on recombinant protein: `PMID:11906941` (abstract
  only) implicates MLDG-sensitive alpha4/alpha9 integrins on the mouse egg;
  `PMID:21060781` (**full text available**) adds ITGB1 and an ITGA9-ITGB7 heterodimer,
  and MGI curated a `GO:0007155` IGI row on mouse Adam2 with ITGA9 (Q13797) from it.
- The one human-relevant adhesion experiment is `PMID:10338366` (abstract only). It used
  the linear octapeptide **SFEECDLP**, which is **exactly residues 448–455 of Q99965**
  (Ser448-Phe449-Glu450-Glu451-Cys452-Asp453-Leu454-Pro455), against human spermatozoa and
  human zona-free eggs: "The FEE-containing peptide, but not the scrampled peptide,
  inhibited sperm adhesion to oocytes and their penetration, over the range 1-5 microM."
  **But the authors deliberately hedge on which protein carries the loop**: "We propose
  that a fertilin-like molecule is functionally active on human spermatozoa". Read beside
  `PMID:27341348`, which cannot find ADAM2 on human sperm, that hedge now looks
  prescient — the peptide may be competing with a different disintegrin-bearing ADAM.
  This is recorded as a suggested question, not as support for a sperm-stage term.
- `PMID:12519902` (abstract only) finds "sites within adhesion domains (disintegrin and
  cysteine-rich) of fertilin beta evolving under positive selection", and `PMID:27341348`
  repeats that "the disintegrin domain of ADAM2 has been found to be under accelerated
  evolution in humans".

## Verdict tally

All 17 rows reviewed; 10 do not stand as written.

| Action | Rows | Terms |
|---|---|---|
| REMOVE | 7 | `GO:0004222` (IBA, IEA), `GO:0008237` (IEA, TAS), `GO:0006508` (IBA, IEA), `GO:0007342` (TAS) |
| MARK_AS_OVER_ANNOTATED | 2 | `GO:0007339` (IBA), `GO:0008584` (IBA) |
| TOO_GENERAL | 1 | `GO:0016020` (IEA) |
| ACCEPT | 5 | `GO:0005178` (TAS), `GO:0007155` (IBA), `GO:0005886` (IBA, TAS ×2) |
| KEEP_AS_NON_CORE | 2 | `GO:0009986` (IEA), `GO:0032991` (IEA) |
| NEW | 0 | — |

Ten structured `source_defects` are filed: two `MISSING_NEGATION` against `GO_CENTRAL`
(PAINT losses for `GO:0004222` and `GO:0006508` on the ADAM2 branch), three `WRONG_TERM`
against `INTERPRO` (the `IPR001590` activity and process mappings and the `IPR024079`
activity mapping), three against `PINC` (two `WRONG_TERM` deletions and one
`WRONG_REFERENCE` re-sourcing query), and two against `AFFINAGE` (the alpha-subunit
misattribution and the `GO:0060089` grounding).

## Row-by-row evidence assessment

### The catalytic cohort — 7 rows, all REMOVE

`GO:0004222` ×2 (IBA + InterPro IEA), `GO:0008237` ×2 (InterPro IEA + PINC TAS),
`GO:0006508` ×2 (IBA + InterPro IEA), and `GO:0007342` ×1 (PINC TAS) are the seven rows
removed. The first six are the catalytic cohort proper; `GO:0007342` is removed for a
different reason, given below.

QuickGO confirms `GO:0004222 is_a GO:0008237`, so the two MF terms are in an
ancestor/descendant relation and had to receive the same verdict; they do.

- **IBA rows (`GO_REF:0000033`, node `PTN000224844`).** The cached PAINT line reads
  verbatim: `PTHR11905	PTN000224844	GO:0004222	F	IBD	false	FB:FBgn0034903|FB:FBgn0265140|MGI:MGI:105376|UniProtKB:Q13443|UniProtKB:Q9H013	taxon:33154	20260528`.
  Every seed resolves to a **catalytically active** enzyme: FB:FBgn0034903 = *Drosophila*
  `sona` (sol narae), FB:FBgn0265140 = *Drosophila* `Meltrin`, MGI:MGI:105376 = mouse
  Adam9, UniProtKB:Q13443 = human ADAM9, UniProtKB:Q9H013 = human ADAM19 (all resolved via
  NCBI eutils `[Source ID]` queries and QuickGO). The `GO:0006508` IBD line adds
  MGI:MGI:105377 = mouse **Adam19** and, in the GOA row's WITH/FROM, UniProtKB:O12960 =
  *Xenopus laevis* `adam13.L`. **No non-catalytic ADAM is among the seeds**, and neither
  ADAM2 nor any ADAM2 orthologue appears in either seed list. The node is placed at
  `taxon:33154` (Opisthokonta), far above the duplication that produced the dead ADAMs.
  In the representative-entry file, the two resolvable human seeds sit in other
  subfamilies (`Q13443` in `PTHR11905:SF136`, `Q9H013` in `PTHR11905:SF19`), not in
  ADAM2's `SF108`; the file is a representative subset, so this is a lead rather than
  proof.
- **A caution about the GOA row's WITH/FROM vs the PAINT extract.** The extract is dated
  20260528 for `GO:0004222` and **20260828** for `GO:0006508`, while the GOA rows are both
  dated 20260528, so the `GO:0006508` extract **post-dates** its row. Comparing the two
  lists item by item: for `GO:0004222` the extract and the GOA WITH/FROM carry the same
  five seeds, with the GOA row additionally naming `PANTHER:PTN000224844` itself. For
  `GO:0006508` the extract carries six seeds and the GOA WITH/FROM carries the same six
  plus `PANTHER:PTN000224844` and `UniProtKB:O12960`; that is, the newer extract **drops
  O12960** relative to the row. Neither list is described as matching exactly.
- **InterPro IEA rows.** The committed mapping snapshot confirms both offending mappings:
  `InterPro:IPR001590 Peptidase M12B, ADAM/reprolysin > GO:metalloendopeptidase activity ; GO:0004222`
  and the matching `GO:0006508` line, plus
  `InterPro:IPR024079 Metallopeptidase, catalytic domain superfamily > GO:metallopeptidase activity ; GO:0008237`.
  So all three IEA rows are genuine InterPro2GO output, and `record:` on each defect names
  the signature that carries the mapping. `IPR001590` is a family signature that ADAM2
  really matches; `IPR024079` is explicitly a **structural superfamily** of the catalytic
  domain, which a fold-retaining dead enzyme matches on fold alone. In both cases the
  mapping is right for most of M12B and wrong for the dead ADAM clade — a condition
  InterPro could express, and the shape this repository would otherwise handle with a
  curated rule under `rules/curated/`.
- **The `GO:0008237` TAS row misreads its own paper.** `PMID:9041139` is the human cDNA
  cloning paper, and what it reports is a **domain architecture**, not an activity: "the
  deduced amino acid sequence of human fertilin beta contains pro-,
  metalloprotease-like, disintegrin-like, cysteine-rich, epidermal growth factor-like
  (EGF) repeat, transmembrane, and cytoplasmic domains". "Metalloprotease-**like**" in a
  domain list is not an author statement that the protein is a metallopeptidase. This is
  the most clear-cut defect on the entry, and it needs no full text to see.
- **ADAM2 is a proteolytic substrate, not an agent.** UniProt's PTM block: "The prodomain
  and the metalloprotease domain are cleaved during the epididymal maturation of the
  spermatozoa", and `PMID:19342015` (abstract only) reports cholesterol-efflux-dependent
  processing of ADAM2 from 46 kDa to 27 kDa during capacitation. Being cleaved is not
  participation in proteolysis (CLAUDE.md's participation test), so none of this rescues
  `GO:0006508`.

### The PAINT loss that already exists

The cached PAINT slice contains, verbatim:

```
PTHR11905	PTN002275931	GO:0004222	F	IKR	true	PANTHER:PTN000224844	taxon:	20260528
PTHR11905	PTN002275931	GO:0006508	P	IKR	true	PANTHER:PTN000224844	taxon:	20260828
```

PAINT has therefore **already judged, by key residues (IKR), that exactly these two terms
are lost somewhere in this family**, pruning them from node `PTN000224844` — the very node
ADAM2's two rows descend from. This is strong evidence that the mechanism is in place and
the request is a narrow one.

What cannot be established here is **where `PTN002275931` sits relative to ADAM2**.
data.pantherdb.org is blocked, `interpro/panther/panther.obo` contains no `PTN` nodes
(`grep -c "PTN0"` = 0), and no `ADAM2-phylo.yaml` exists. The indirect evidence says the
node is **not** ancestral to ADAM2: GO_Central prunes per annotation, and ADAM2's
`GO:0004222` IBA still carries the date `20260528`, the same release as the IKR, so the
loss evidently did not intercept ADAM2's branch. The third IKR line at the same node
(`GO:0006509`, seeded from `PTN002628656`, whose own IBD seed is the *Drosophila* gene
FB:FBgn0265140) hints that `PTN002275931` lies in a different part of the tree. This is
recorded as unresolved, and the `GO_CENTRAL` defects ask for a loss on the ADAM2 branch
rather than asserting that the existing one is misplaced.

### `GO:0007339` binding of sperm to zona pellucida — MARK_AS_OVER_ANNOTATED

The row's WITH/FROM is `MGI:MGI:102518|PANTHER:PTN000224851`, and the PAINT line confirms
the node has **one seed**: `PTHR11905	PTN000224851	GO:0007339	P	IBD	false	MGI:MGI:102518	taxon:32524	20200625`.
MGI:MGI:102518 resolves (eutils, `[Source ID]`) to **mouse Adam3** — i.e. the one protein
in this story that actually binds the zona pellucida, and the protein whose surface
delivery ADAM2 enables. A short seed list is not weak support in itself (CLAUDE.md), so
the objection is not the count: it is that the seed stands in a *different role* from
ADAM2 relative to the process. Adam2-null sperm fail to bind ZP because they have lost
ADAM3 from the surface (`PMID:16014818`, `PMID:11319869`), which is necessity, not
participation. In human the argument is stronger still: ADAM3 is a non-functional gene
and ADAM2 is not on sperm at all.

Checked, and not assumed: `GO:0007339` is **not** a descendant of `GO:0007155` cell
adhesion. QuickGO's `relations=is_a,part_of` ancestors for `GO:0007339` are
GO:0008150, GO:0007339, GO:0035036, GO:0009566, GO:0022414, GO:0008037, GO:0019953,
GO:0007338, GO:0009988, GO:0009987 — it sits under sperm-egg recognition and cell
recognition, not under cell adhesion. So accepting `GO:0007155` while marking
`GO:0007339` over-annotated is not a parent/child inconsistency; the two terms are not in
an is_a/part_of ancestor-descendant relation at all. `GO:0007342` likewise has no
`GO:0007155` ancestor, and is a sibling of `GO:0007339` under `GO:0007338` single
fertilization rather than its descendant.

I also checked that mouse Adam2 itself carries **no experimental** `GO:0007339` row and no
experimental descendant of it: Q60718's 21 QuickGO annotations include `GO:0007339` only
by IBA from the same node. The absence is therefore real and is not being asserted from a
failed query — the same pull returns five MGI experimental BP rows (`GO:0007155` IGI,
`GO:0008542` IMP, `GO:0010467` IMP, `GO:0010628` IMP, `GO:0030534` IMP), so the query can
return positives.

### `GO:0008584` male gonad development — MARK_AS_OVER_ANNOTATED

The PAINT line is `PTHR11905	PTN000224851	GO:0008584	P	IBD	false	RGD:621469|RGD:621471|RGD:69299	taxon:32524	20221108`,
and the three rat seeds resolve, with their RGD cross-references confirmed by eutils
`efetch`, to **rat Adam3a (RGD:621469), rat Adam5 (RGD:621471) and rat Adam2 (RGD:69299)**.
Querying QuickGO for `GO:0008584` + `taxonId=10116` + `evidenceCode=ECO:0000270` returns
all three — and **every one of them holds the term only by IEP**, from a single
expression-timing study, `PMID:12815633` ("Chronological gene expression of ADAMs during
testicular development: prespermatogonia (gonocytes) express fertilin beta (ADAM2)"),
assigned by RGD; rat Adam5 has a second IEP from `PMID:9291465`. Rat Adam2's full
annotation set (Q63202, 21 rows) confirms there is no experimental non-IEP support:
`GO:0008584` IEP `PMID:12815633`, `GO:0007283` IEP `PMID:9358007`, `GO:0001669` IDA
`PMID:9358007`.

An expression-timing annotation says when a gene is transcribed during testicular
development; it does not identify the gene product as performing any step of gonad
development. Nothing in the knockout literature implicates ADAM2 in building the gonad
either — the Adam2-null phenotype is a sperm-function phenotype. The term is not false
for a testis-restricted protein, which is why this is over-annotation and not removal.

### `GO:0007155` cell adhesion — ACCEPT

Here the seed *is* the orthologue: `PTHR11905	PTN000224851	GO:0007155	P	IBD	false	MGI:MGI:1340894	taxon:32524	20200625`,
and MGI:MGI:1340894 resolves to **mouse Adam2** (aliases Ftnb, Ph30-beta). Mouse Adam2's
own `GO:0007155` is an **IGI with ITGA9 (Q13797) from `PMID:21060781`**, assigned by MGI —
so this node rests on experimental work on the gene's own one-to-one orthologue, which is
exactly the situation CLAUDE.md says not to second-guess. The human protein retains the
loop residue the mouse mutagenesis identified as critical (Asp453, above). The term is
broad, but no more specific descendant of it is asserted anywhere in this review, so it is
not `TOO_GENERAL`.

### `GO:0005178` integrin binding — ACCEPT, but the row is mis-sourced

The claim is right and the citation is not. `PMID:9041139` offers it only as a hypothesis
built on sequence similarity: "A phenylalanine-glutamate-glutamate (FEE) binding
tripeptide within the disintegrin-like domain of human fertilin beta, homologous to other
fertilin beta RGD-like (arginine-glycine-aspartic acid) tripeptides, **could** compete for
recognition by integrins and other receptors." The experimental support came later and in
rodents (`PMID:11906941`, `PMID:21060781`), plus the human FEE-peptide competition in
`PMID:10338366`. The right fix is to re-source the row, not to drop it, so a
`WRONG_REFERENCE` / `CHECK` defect is filed against PINC and the row is kept.

### The three `GO:0005886` plasma membrane rows — all ACCEPT

They are not byte-identical duplicates: one is IBA `is_active_in` from `PTN002628683`
(10 seeds, 8 of them mouse ADAMs plus rat Adam9 and human ADAM9), one is PINC TAS
`located_in` from `PMID:9041139`, one is Reactome TAS `located_in` from
`R-HSA-1297338`. No `DUPLICATE_ASSERTION` defect is filed, and the review collapses the
three into one judgement: a single-pass type I membrane protein (TRANSMEM 687–707, with
the disintegrin and metalloprotease-like domains in the 175–686 extracellular segment) on
the surface of spermatogenic cells. `PMID:9041139` calls fertilin "a heterodimeric sperm
surface protein"; the cached Reactome entry places the ADAM/B4GALT1–ZP3 association at the
sperm surface, though its summary names only a generic "ADAM" ("In humans induction of
acrosome reaction is mediated by ADAM and B4GALT1 binding to ZP3 and ZP4"), so it is taken
as support for the location and not for the ZP-binding process.

### `GO:0016020` membrane — TOO_GENERAL

QuickGO's `relations=is_a,part_of` ancestors of `GO:0005886` are GO:0016020, GO:0110165,
GO:0005575, GO:0005886, GO:0071944 — so plasma membrane **is** a descendant of membrane,
and membrane is asserted elsewhere in this review at the more specific level. The row's
own evidence is the `SL-0162` SubCell mapping, which stops at "Membrane", so it is not a
`MODIFY` (the row's own evidence does not resolve the compartment).

### `GO:0009986` cell surface and `GO:0032991` protein-containing complex — KEEP_AS_NON_CORE

Both are Ensembl Compara projections from the same donor pair,
`UniProtKB:Q60718|ensembl:ENSMUSP00000022618`. Q60718 is **mouse Adam2** (QuickGO), and
the donor genuinely carries both terms experimentally, so the projections are faithful:
`GO:0009986` by two MGI IDA rows (`PMID:16407499` `is_active_in`, `PMID:21273369`
`located_in`) and `GO:0032991` by an MGI IDA row (`PMID:19129510` `part_of`). Note that
the abstracts of `PMID:16407499` and `PMID:19129510` foreground *other* ADAMs while using
Adam2-null sperm as the tool; MGI's curators read the full texts, which I have not, so
these rows are deferred to rather than second-guessed, and the quotes used in the review
are from sources that speak about ADAM2 directly.

`GO:0009986` is **not** an ancestor or descendant of `GO:0005886`: QuickGO gives its
is_a/part_of ancestors as only GO:0110165 and GO:0005575, so keeping both rows is not
redundant. `GO:0032991` is the root complex term and no more specific complex term is
asserted on this gene, so by the repository's convention it is `KEEP_AS_NON_CORE` rather
than `TOO_GENERAL` — and it has positive support of its own, the 140/160 kDa human testis
species in `PMID:27341348` Fig 9.

## No NEW rows — and why

Nothing is proposed. The candidates were considered and each fails:

- **`GO:0098631` cell adhesion mediator activity** (Affinage's own MF grounding) is
  **barred outright**, not merely unsupported. QuickGO with `relations=is_a,part_of`
  lists `GO:0007155` among its ancestors, and `GO:0007155` is already on the gene;
  CLAUDE.md's redundancy bar on an ancestor or descendant of a term the gene carries is a
  flat rule. (Under `relations=is_a` alone its ancestors are only GO:0030674, GO:0060090
  and GO:0003674, so the relation runs through `part_of`; the repository's rule uses the
  is_a/part_of closure, so the bar applies.) Recorded as a suggested question instead.
- **`GO:0001669` acrosomal vesicle** has a rat IDA (`PMID:9358007`) and a mouse ISO from
  it, but proposing it for a protein that cannot be detected on human sperm would invert
  the evidence.
- **`GO:0005794` Golgi apparatus** (Affinage's second localization grounding) rests on the
  mouse ADAM3-trafficking work, in which ADAM3 passes the Golgi and the defect is
  *post*-Golgi; it is not a localization claim about ADAM2 in human.
- **`GO:0007283` spermatogenesis** has rat IEP support only, which is the same weakness
  that downgrades `GO:0008584`.
- No **NOT** row is proposed for the catalytic terms. The repository's proposed NOTs for
  pseudoenzymes (`projects/PSEUDOENZYMES.md`) rest on direct assay data with a positive
  control working in the same experiment; no one has ever assayed ADAM2 for peptidase
  activity, so the argument here is residue-and-motif based and supports REMOVE, not a
  negative assertion.
- Per the batch policy, no NEW row duplicates a term GOA already carries under a
  non-experimental code; where later evidence bears on such a term it is cited on the
  existing row.

## Affinage audit

The narrative half of `ADAM2-deep-research-affinage.md` is good: it gets the
surface-presentation mechanism right, cites the right papers for it, and — to its credit —
carries the human caveat ("in humans, ADAM2 is expressed as a ~100 kDa protein in testis
but is absent from sperm"). Three things in it are wrong, and all three are filed as
structured `source_defects` on its `references` entry:

1. **Two dated findings attribute ADAM1 data to ADAM2.** The 1994 row calls
   `PMID:8161498` a study of "the putative fusion domain of ADAM2 alpha-subunit (PH-30
   alpha residues 90-111)", and the 1997 row calls `PMID:9266484` a study of "PH-30 alpha
   (ADAM2 alpha subunit, residues 89-111)". ADAM2 **is** the beta subunit; the alpha
   subunit is a different gene (ADAM1), which is a pseudogene in human. Both papers say
   "PH-30 alpha" in their own titles. Filed as one `WRONG_STATEMENT` defect on
   `dated_findings`.
2. **`GO:0060089` molecular transducer activity is a wrong grounding.** Nothing in the
   record, or in anything read for this review, shows ADAM2 transducing a signal; the
   protein has a 28-residue cytoplasmic tail, no signalling module, and the one cited
   signalling-adjacent result (`PMID:37258521`, mouse lung cancer) is a phenotype, not a
   transducer activity. Filed as a `WRONG_TERM` defect on `molecular_activity`.
3. Not filed as defects, because the citation identifiers themselves are correct and the
   year field plays no part in this review: several `Year` cells drift by one against
   Europe PMC (`PMID:27341348` is dated 2015 and is a 2016 paper; `PMID:19443142` and
   `PMID:19342015` are dated 2009 and are 2010 papers). Recorded here as an observation.

Its `partners` and `complexes` fields are sound for the rodent system and are the reason
the file is cited in support of the complex/surface-presentation reading.

## Open questions

- Which protein does the SFEECDLP peptide of `PMID:10338366` actually compete with on
  human sperm, if ADAM2 is not there? ADAM29, ADAM30 and ADAM32 were detected in human
  sperm proteomes (`PMID:27341348` Table 1) and would be the obvious candidates.
- What is human ADAM2's partner in testicular germ cells? The 140/160 kDa species exist;
  the partner is unidentified, and ADAM1 and ADAM3 are both out of the running.
- Should PAINT place a key-residue loss for `GO:0004222` and `GO:0006508` on the ADAM2
  branch of PTHR11905? The machinery is already there at `PTN002275931`, and the motif
  loss is shared by all seven representative `SF108` members.
- Should InterPro scope the `IPR001590` activity mappings away from the non-catalytic
  ADAMs, or should this repository express it as a curated rule under `rules/curated/`?
  Three human members were checked here and all three lack the zinc motif, `PS00142` and
  any `ACT_SITE`: ADAM2 (Q99965), ADAM5 (which UniProt also calls non-catalytic and a
  possible pseudogene product) and ADAM22 (Q9P0K1). How far the cohort extends beyond
  those three was not established and would need a family-wide motif scan, which is out of
  scope for a single-gene review.
- Rat Adam2's `GO:0001669` acrosomal vesicle IDA (`PMID:9358007`) has reached mouse by ISO
  but not human. Whether a human projection is wanted depends on resolving the
  sperm-absence result first — a curation question, not a biological one.
