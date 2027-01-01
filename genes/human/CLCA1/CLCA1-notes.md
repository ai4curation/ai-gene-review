# CLCA1 (human, UniProtKB:A8K7I4) — review notes

Reviewer working notes for `CLCA1-ai-review.yaml`. Provenance is given inline as
`[source: PMID:nnnn "verbatim text"]`. Everything quoted here was read from the cached
`publications/PMID_*.md` entry or the local file named.

## 1. What the protein is

From its own entry (`file:human/CLCA1/CLCA1-uniprot.txt`): a 914-residue precursor,
100226 Da (`SEQUENCE 914 AA; 100226 MW;`), with a cleavable signal peptide
(`SIGNAL 1..21`), **no transmembrane feature of any kind**, a metalloprotease region at
46..199 (`REGION 46..199 /note="Metalloprotease domain"`), a VWFA domain at 306..475, an
autolytic cleavage site between residues 694 and 695, eight predicted N-glycosylation
sites and `EC=3.4.-.- {ECO:0000269|PubMed:23112050}`. MEROPS assigns it family **M87**.
Its only solved structures (PDB 6PYO, 6PYX) cover residues 302-476, the VWA domain.

The entry's curated text already states the modern picture:

- `Secreted, extracellular space {ECO:0000269|PubMed:15919655}. Cell membrane
  {ECO:0000269|PubMed:15919655}; Peripheral membrane protein
  {ECO:0000269|PubMed:15919655}; Extracellular side {ECO:0000269|PubMed:15919655}.`
- `The 125-kDa product is autoproteolytically processed by the metalloprotease domain and
  yields to two cell-surface-associated subunits, a 90-kDa protein and a group of 37- to
  41-kDa proteins. The cleavage is necessary for calcium-activated chloride channel (CaCC)
  activation activity.`
- `The metalloprotease region is responsible for autoproteolytic processing. It can also
  cross-cleave other CLCA substrates.`

The stale half of the entry is the FUNCTION line, which still opens
`May be involved in mediating calcium-activated chloride conductance.` and the GO
cross-references, which still carry `F:chloride channel activity` and
`F:intracellularly calcium-gated chloride channel activity`.

## 2. The channel story and how it was overturned

**1995-1998, the "CaCC" era.** The founding clone was *bovine*, not human
[source: PMID:8537359 "We have isolated and cloned a novel epithelial Cl- channel protein from a bovine tracheal cDNA expression library using an antibody probe."]. Human CLCA1 was cloned
three years later and reported as a channel: [source: PMID:9828122 "Expression of the 914-amino-acid hCLCA1 protein in HEK 293 cells yielded a 125-kDa precursor that was processed to yield two cell-surface-associated subunits, a 90-kDa protein and a group of 37- to 41-kDa proteins."] and, critically for the annotations under review,
[source: PMID:9828122 "Four transmembrane domains were established within the 90-kDa subunit."].
That last sentence is the whole basis of the surviving PINC TAS row for
GO:0005254 chloride channel activity.

**2005, the refutation.** [source: PMID:15919655 "we used detailed bioinformatics analysis and found that no transmembrane domains are predicted in hCLCA1 or mCLCA3 (Gob-5)"],
[source: PMID:15919655 "The accumulation in the medium was shown to be brefeldin A-sensitive, demonstrating that hCLCA1 is constitutively secreted."] and the title conclusion
[source: PMID:15919655 "We conclude that hCLCA1 and mCLCA3 are non-integral membrane proteins and therefore cannot be chloride channels in their own right."]. The same paper shows the
protein is released in vivo: [source: PMID:15919655 "The N-terminal cleavage products of hCLCA1 and mCLCA3 could be detected in bronchoalveolar lavage fluid taken from asthmatic subjects and ovalbumin-challenged mice, demonstrating release from cells in a physiological setting."]. Note that the record of this paper is **abstract-only** in the cache
(`full_text_available: false`), so every quote above is from the abstract.

**2009, what it does to the current instead.** [source: PMID:19307298 "hClCa1 is likely to neither encode for chloride channels nor alter its opening probability (N unaffected) but instead increases the Cl− channel conductance from an estimated 3 pS to values exceeding 10 pS"].
Full text cached and read; the quote is from the Results.

**2012, the mechanism.** Yurtsever et al. identified the internal zincin metalloprotease
domain and showed self-cleavage is a prerequisite for CaCC activation. Full text cached and
read. Results: [source: PMID:23112050 "Mutations to all predicted active site residues (H156A, E157Q, H160A, D167A, E168A) produced only uncleaved, full-length proteins, whereas wild type and a mutation outside the active site (Q150A) displayed proteolytic processing"];
[source: PMID:23112050 "The addition of the divalent metal cation chelators EDTA and 1,10-phenanthroline completely abrogated proteolytic activity as they sequester the catalytically required zinc."]; [source: PMID:23112050 "The addition of EDTA abolished protease activity, whereas the addition of excess Zn 2+ partially restored activity"];
[source: PMID:23112050 "Taken together with the previously presented mutational analysis, these data unambiguously demonstrate that the CLCA proteins contain an N-terminal metalloprotease domain responsible for self-cleavage."]. The decisive negative for the
"protease of the channel" model: [source: PMID:23112050 "This demonstrates that gating of CaCCs by the N-terminal fragment of CLCA1 does not involve direct proteolytic clipping of the channel and suggests a direct interaction that induces gating."] Its introduction already
summarised the field: [source: PMID:23112050 "indicate that CLCA proteins generally lack essential features to form ion channels by themselves as they either contain only a single transmembrane anchor or are fully released in soluble form"].

**2015, the target.** [source: PMID:25781344 "These data indicate that secreted CLCA1 can activate ICaCC in a paracrine fashion."]; [source: PMID:25781344 "These results demonstrate that CLCA1-dependent ICaCC in 293T cells are indeed carried by TMEM16A."]; [source: PMID:25781344 "These results indicate that exogenous secreted CLCA1 colocalizes with and enhances the fraction of TMEM16A located at the cell surface."]; [source: PMID:25781344 "These results indicate that N-CLCA1 engages TMEM16A on the surface of HEK293T cells, and suggests that the enhanced TMEM16A level is a consequence of stabilization by CLCA1.10.7554/eLife.05875.007Figure 5.N-CLCA1"] All human CLCA1
constructs in HEK293T cells; full text cached and read.

**2017 and 2020, the interacting module.** [source: PMID:28420732 "the von Willebrand factor type A (VWA) domain within the cleaved CLCA1 N-terminal fragment is necessary and sufficient for this interaction"], [source: PMID:28420732 "TMEM16A protein levels on the cell surface were increased in HEK293T cells transfected with CLCA1 constructs containing the VWA domain, and TMEM16A-like currents were activated."], [source: PMID:28420732 "consistent with the hypothesis that CLCA1 stabilizes TMEM16A at the cell surface by preventing its internalization"] —
**abstract only** in the cache, PMC serves no full text for PMC5454099, so no Results
claim is made from it here. The crystal structure then put the MIDAS in the engaging
conformation: [source: PMID:31995732 "For both molecules in the ASU, the structure reveals the MIDAS in the open, high-affinity conformation, with S314, S316, and T383 directly coordinating a calcium ion and D312 and D412 indirectly coordinating through a water molecule"] (full text cached; Results). Those residue numbers fall inside the entry's own
VWFA feature at 306..475, so the numbering is on the canonical human sequence.

## 3. The other half of the protein's job: mucus

This is the part the Affinage record misses and it is at least as well evidenced in human
material as the channel work.

- CLCA1 is one of the most abundant proteins in human colonic mucus
  [source: PMID:29885864 "Analysis of the mucus proteome in both mouse and human colon identified calcium-activated chloride channel 1 (CLCA1) to be one of the most abundant proteins in mucus from both species together with albumin, actin, FCGBP and MUC2"], and is in human
  goblet cells and the mucus they secrete [source: PMID:29885864 "Human sigmoid colon sections were stained in a similar fashion, and showed a strong staining of CLCA1 in MUC2 containing goblet cells throughout the colonic crypt and could also be observed in the secreted mucus"].
- Recombinant **human** CLCA1 expands mucus on **human** tissue
  [source: PMID:29885864 "Application of rCLCA1 significantly increased the mucus growth indicating similar effects of rCLCA1 in human and mouse."], and the effect needs the catalytic
  glutamate [source: PMID:29885864 "No increase in mucus growth rate was measured upon application of rCLCA1 p.E157Q, adding to the evidence that rCLCA1 acts as a metalloprotease in the mucus"].
- It is an endopeptidase, not an exopeptidase, and not MMP-like in its inhibitor profile
  [source: PMID:29885864 "neither the matrix metalloprotease inhibitor batimastat nor the exopeptidase inhibitor bestatin had any effect on the rCLCA1 treatment, suggesting that CLCA1 is an endo-, rather than exopeptidase."]; and the activity needs Ca2+ and Zn2+
  [source: PMID:29885864 "Both EGTA and TPEN, which preferentially chelate Ca2+ and Zn2+ ions respectively, efficiently inhibited the effect of rCLCA1 indicating that CLCA1 is dependent on both Ca2+ and Zn2+ as has been described"].
- Autoprocessing happens in human tissue, not only in transfected cells
  [source: PMID:29885864 "no band corresponding to the full-length un-cleaved CLCA1 could be detected in the human samples"].
- A substrate other than itself exists: [source: PMID:31570526 "CLCA1 fraction 9 resulted in more efficient MUC2-N proteolysis where more or less all intact 250-kDa MUC2-N was cleaved into three fragments with estimated molecular masses of 32, 88, and 125 kDa."] and
  [source: PMID:31570526 "Active CLCA1 is able to cleave off D1–D2 from MUC2 and thereby mediates structural rearrangement of the mucus."]
- In the airway the CLCA1-TMEM16A axis drives mucus production in **human** cells
  [source: PMID:34066250 "Exposure of the cells to N-CLCA1 upregulated mucus production, which was inhibited by simultaneous knockout of TMEM16A (siT16A, Figure 6F,G)."] (polarized human
  BCi-NS1 airway epithelium).
- A CLCA1-null **pig** loses MUC5AC mucous cells
  [source: PMID:35438004 "these animals exhibit loss of MUC5AC+ mucous cells throughout the airway mucosa of the lung without affecting comparable cells in the tracheal mucosa or MUC5B+ mucous cells in submucosal glands"] — abstract only in the cache.

## 4. Counterweights kept in view

- Ion-channel inhibitors did not block the mucus effect, and an in vivo mouse study found
  no chloride-conductance contribution at all
  [source: PMID:29885864 "in contrast to an in vivo study by Mundhenk et al. concluding that CLCA1 does not contribute to chloride conductance in mouse airways"].
- The same airway paper that shows TMEM16A-dependent mucus production failed to reproduce
  the surface-stabilisation step in vivo; its abstract reports no obvious upregulation of
  TMEM16A membrane expression and no difference in ATP-induced short-circuit currents.
- Clca1-null mice have no intestinal mucus phenotype; the pig was made precisely because
  [source: PMID:35438004 "Conventional approaches to functional biology using targeted gene knockout were difficult due to the functional redundancy of additional Clca genes in mice not found in humans."]

These are why the channel-regulator arm is recorded as a core activity on the strength of
heterologous human-cell work, while nothing in this review asserts a channel activity or a
transport process for the protein itself.

## 5. Paralogues and the mouse nomenclature trap

This is the single largest source of error in this entry's annotations, so it is set out
in full. Identifiers were resolved with NCBI eutils (`esearch`/`esummary`/`efetch` on
`db=gene`, read 2026-12-24) and QuickGO, never from memory.

| GOA donor id | resolves to | NCBI Gene | relationship to human CLCA1 |
|---|---|---|---|
| `MGI:MGI:1316732` | mouse **Clca3a1** (aliases `Cacc`, `Clca1`) | 12722 | paralogue; this is the protein the old literature calls "mCLCA1" |
| `MGI:MGI:2139744` | mouse **Clca4a** (aliases `Clca4`, `Clca6`) | 99663 | paralogue |
| `MGI:MGI:2139758` | mouse **Clca2** (alias `Clca5`) | 229933 | paralogue (the eutils search for this MGI id also returns the expressed-sequence record `AI586120`, Gene 99677, which cross-references the same MGI id; the Clca2 record is the gene) |
| `UniProtKB:P54281` | **bovine** CLCA1, taxon 9913, the 1995 tracheal clone | — | ortholog-ish, but bovine, and its one experimental row is GO:0016324 apical plasma membrane by EXP from PMID:8537359 |
| `UniProtKB:Q9UQC9` | human **CLCA2** | — | paralogue with a genuine C-terminal membrane anchor |
| `UniProtKB:Q9D7Z6` / `ENSMUSP00000029919` | mouse **Clca1**, MGI:1346342, aliases `Clca2`, `Clca3`, `gob-5`, `gob5` | 23844 | **this is the true orthologue**, the protein the old literature calls mCLCA3/gob-5 |
| `UniProtKB:A0A0G2JWX9` / `ENSRNOP00000070057` | rat **Clca1** | — | orthologue |

So the current mouse symbol `Clca1` denotes the gene historically called **mCLCA3/gob-5**,
and the protein historically called **mCLCA1** is today's `Clca3a1`. The literature states
the orthology directly: [source: PMID:25781344 "the fatal intestinal disease, meconium ileus, arising in CFTR-deficient mice is corrected by overexpression of mCLCA3 (an orthologue of human CLCA1)"]. Consequence for this entry: **neither IBA row names the orthologue.** The
GO:0005229 IBA rests on mouse Clca3a1 plus a PANTHER node, and the GO:0005886 IBA rests on
three mouse paralogues, a bovine protein and human CLCA2. Only the five Ensembl Compara
rows (`GO_REF:0000107`) use the real orthologues, mouse Q9D7Z6 and rat A0A0G2JWX9.

Human paralogues: CLCA2 (Q9UQC9) and CLCA4 are membrane-anchored; CLCA4 was shown in 2024
to modulate TMEM16B rather than TMEM16A (PMID:38825009, not read here beyond its title,
and not cited in the review). CLCA2's own GOA, read in QuickGO, carries the same
channel-activity rows from the same InterPro and PINC sources, so the mapping defects
recorded in this review are family-wide, not CLCA1-specific.

## 6. Donor rows behind the five Ensembl projections (QuickGO, read 2026-12-24)

Mouse Clca1 (Q9D7Z6) has 14 annotations (descendant-inclusive, unrestricted query). Three
are experimental and are the source of three human rows:

- `GO:0030141` secretory granule, **IDA**, PMID:12019299, assigned by MGI
- `GO:0016020` membrane, **IDA**, PMID:12019299, assigned by MGI
- `GO:0005902` microvillus, **IDA**, PMID:23266329, assigned by MGI

PMID:12019299 is sound and exactly on point
[source: PMID:12019299 "identified the mCLCA3 protein exclusively associated with mucin granule membranes of gastrointestinal, respiratory, and uterine goblet cells and other mucin-producing cells"].

**PMID:23266329 is a problem.** It is a Klf5 conditional-knockout study of intestinal
villus morphogenesis; its full text *is* cached (`full_text_available: true`) and a
case-insensitive grep for `clca` over the cached text returns nothing. There is no CLCA
localisation assay anywhere in it, and a microarray supplement, if the transcript appears
in one, would not be a direct assay of microvillar localisation. Filed as a
`WRONG_REFERENCE` / `PROBABLE` / `CHECK` defect against MGI, with PMID:12019299 named as a
*candidate* intended reference and not as an established one.

Rat Clca1 (A0A0G2JWX9) has 14 annotations. Two are experimental, both from PMID:18616988:

- `GO:0071456` cellular response to hypoxia, **IEP**, assigned by RGD
- `GO:0042589` zymogen granule membrane, **IDA**, assigned by RGD

PMID:18616988 is [source: PMID:18616988 "Here we show that Clca1 expression is induced in cultured rat hippocampal neurons exposed to oxygen/glucose-free media; this induction is mediated by a signaling pathway activated by extrasynaptic NMDA receptors."] — abstract only in the
cache. The IEP for a response-to-hypoxia term is ordinary GO practice and is fine *for the
rat gene*. The `GO:0042589` IDA is not: hippocampal neurons have no zymogen granules, and
the paper as abstracted contains only transcript measurements and microelectrode-array
recordings. The most charitable reading is that the curator reached for
"zymogen granule membrane" as the nearest existing term to the *mucin* granule membrane,
which GO does not have. Filed as a defect against RGD at `PROBABLE` / `CHECK`.

## 7. Row-by-row verdicts (17 GOA rows, counted in `CLCA1-goa.tsv`)

Composition, counted from the file: 2 IBA, 11 IEA, 4 TAS; by aspect 5 MF, 8 CC, 4 BP; by
reference 5 `GO_REF:0000107`, 2 `GO_REF:0000002`, 2 `GO_REF:0000033`, 2 `GO_REF:0000044`,
1 `GO_REF:0000117`, 1 `GO_REF:0000120`, 2 `Reactome:R-HSA-5333671`, 1
`Reactome:R-HSA-983712`, 1 `PMID:9828122`. No duplicate rows, no NOT rows, no ND rows, and
no experimental row of any kind. QuickGO returns the same 17 rows for A8K7I4, so the file
is current.

- **Removed, eight rows, all asserting that CLCA1 transports or conducts chloride**:
  `GO:0005229` ×2 (IBA, InterPro IEA), `GO:0005254` ×2 (ARBA IEA, PINC TAS), `GO:0006821`
  (InterPro IEA), `GO:1902476` (`GO_REF:0000120`, mechanically inferred from the two
  channel-activity terms), `GO:0034220` (Reactome TAS) and `GO:0042589` (Ensembl, the rat
  zymogen-granule row above). Parent and child go the same way in each pair: QuickGO's
  `is_a,part_of` ancestor closure puts `GO:0005229` under `GO:0005254`, and `GO:1902476`
  under both `GO:0006821` and `GO:0034220`.
- **Over-annotated, one row**: `GO:0071456`, for the reasons in section 6.
- **Too general, one row**: `GO:0016020` membrane, the textbook case named in CLAUDE.md,
  with `GO:0005886` asserted and kept on this gene as the entailing descendant.
- **Kept as non-core, two rows**: `GO:0005902` microvillus and `GO:0030141` secretory
  granule. `GO:0030141` is *not* marked too general once `GO:0042589`, its only asserted
  descendant, is removed.
- **Accepted, five rows**: `GO:0004222` metalloendopeptidase activity, `GO:0005576`
  extracellular region, and all three `GO:0005886` plasma membrane rows.

5 + 2 + 1 + 1 + 8 = 17.

### Why the plasma-membrane rows survive a "secreted protein is not in the membrane" sweep

This was the one place where the obvious correction would have been wrong. GO defines
`GO:0005886` as "The membrane surrounding a cell that separates the cell from its external
environment. It consists of a phospholipid bilayer and associated proteins" (QuickGO, read
2026-12-24) — *associated* proteins, not only integral ones. UniProt records CLCA1 as
`Cell membrane`, `Peripheral membrane protein`, `Extracellular side`, each with
`ECO:0000269|PubMed:15919655`: the very paper that proves it is not integral also places a
fraction of it on the outer leaflet. And the activity the `is_active_in` IBA row asserts
does happen there, since N-CLCA1 engages TMEM16A on the surface of intact cells
(PMID:25781344, PMID:28420732). So the distinction that matters is **membrane association
versus membrane integration**: the former survives, the latter, and every channel and
transport claim built on it, does not.

`GO:0005902` microvillus is a weaker case and is why that row is non-core rather than
accepted. The entry supports it only in untagged curated free text
(`Note=Protein that remains attached to the plasma membrane appeared to be predominantly
localized to microvilli.`, with no ECO tag of its own in the flat file), and QuickGO's
`is_a,part_of` ancestors for `GO:0005902` are GO:0005575, GO:0005622, GO:0005856,
GO:0015629, GO:0042995, GO:0043226, GO:0043228, GO:0043229, GO:0043232, GO:0098858,
GO:0110165, GO:0120025 — the term sits under *intracellular anatomical structure* and the
actin cytoskeleton, which is an awkward home for a protein on the extracellular face.
Worth noting: `GO:0005902` is **not** an is_a/part_of descendant of `GO:0005886`, so the
two rows are not a redundant pair.

## 8. New rows and the terms rejected

Proposed (all four checked in QuickGO for obsoletion and for ancestry against each other
and against every term already on the gene):

1. `GO:0017081` **chloride channel regulator activity** (IDA). Definition, verbatim from
   QuickGO: "Binds to and modulates the activity of a chloride channel." Ancestors
   (`is_a,part_of`): GO:0003674, GO:0016247, GO:0098772, GO:0099106, GO:0141108 — so
   neither it nor `GO:0005254` is an is_a/part_of ancestor or descendant of the other, and
   proposing it alongside removing the channel rows is not redundancy. Comparator check,
   run by term id against human: 13 annotations (descendant-inclusive, so the count
   includes `GO:0019869`), carried by BSND, NHERF1, CHRNA7, CLCN2, SGK1 and CFTR. BSND
   (barttin) is the closest comparator — an accessory protein annotated to the regulator
   term — so the convention exists and CLCA1's absence from it is a gap.
2. `GO:2001225` **regulation of chloride transport** (IDA). Ancestors: GO:0008150,
   GO:0032879, GO:0043269, GO:0044070, GO:0050789, GO:0051049, GO:0065007. Neither this
   term nor `GO:0006821`/`GO:1902476`/`GO:0034220` is an is_a/part_of ancestor or
   descendant of the other; the regulates-inclusive closure does contain the relation, but
   the repository's redundancy rule uses the is_a/part_of closure. 225 annotations across
   all taxa, 3 in human (both counts descendant-inclusive, so they include `GO:2001226`).
   GO has no positive-regulation child of this term — only `GO:2001226` negative
   regulation exists — which is recorded as an ontology gap in `suggested_questions`.
3. `GO:0016540` **protein autoprocessing** (IDA). Ancestors include GO:0006508, GO:0016485,
   GO:0019538; none of those is on this gene. 68 human annotations
   (descendant-inclusive). This is the self-cleavage, and CLAUDE.md names autoprocessing
   explicitly as the case where the substrate legitimately carries the proteolysis term.
4. `GO:0008270` **zinc ion binding** (IDA). Comparator: human MMP10 carries it (2
   annotations, IEA from InterPro and TAS from PMID:2844164); ADAM17 does not, so the
   convention is partial rather than universal, and the row rests on CLCA1's own measured
   metal dependence rather than on family practice.

Rejected after checking:

- `GO:0070701` **mucus layer** as a `NEW` CC row. It is where the protein demonstrably is
  — one of the five most abundant proteins in human colonic mucus (PMID:29885864) with its
  N-terminal fragment detectable there by immunoblot — but QuickGO gives its
  `is_a,part_of` ancestors as GO:0005575, GO:0005576, GO:0070701, GO:0110165, i.e. it is a
  `part_of` descendant of `GO:0005576` extracellular region, which the gene already
  carries. CLAUDE.md's bar on proposing an ancestor or descendant of a term already on the
  gene is flat and covers CC terms, so the row is dropped and the question is raised in
  `suggested_questions` instead. MODIFYing the `GO:0005576` row to it is also barred: that
  row's own evidence is the UniProt `Secreted` keyword (`SL-0112`), which reaches
  "extracellular region" and no further, and the 2026-11-14 maintainer ruling requires a
  MODIFY to be supported by the row's own evidence.
- `GO:0005615` extracellular space — **obsolete**, confirmed in QuickGO
  (`obsolete extracellular space`, `isObsolete: true`). It would also have been barred as a
  descendant of `GO:0005576`. Noted because the repository's `cache/go/terms.csv` in this
  checkout still lists it as live.
- `GO:0070254` mucus secretion and `GO:0070257` positive regulation of mucus secretion. The
  colonic work explicitly excludes a secretion mechanism: the authors "ruled out a role for
  CLCA1 in mucus secretion and ion transport to modulate mucus" (PMID:29885864,
  Discussion). The airway effect is on mucin expression, which is not what these terms say.
- A MUC5AC-expression term. CLCA1 is required for inducible MUC5AC expression in human
  airway cells (PMID:35438004) but the only fitting GO terms are generic
  regulation-of-gene-expression classes, and the step is several removes from anything
  CLCA1 is shown to catalyse. Raised as a question instead.
- `GO:0009986` cell surface was considered as a lateral alternative to `GO:0005886` and
  dropped: the plasma-membrane rows are defensible as they stand (section 7), so replacing
  them would be change without gain.

## 9. Source defects filed (13)

Eight sit on GOA rows: GO Central ×1 (the PAINT node PTN000061437 asserting
`GO:0005229`), InterPro ×2 (the `IPR004727` → `GO:0005229` and → `GO:0006821` mappings),
UniProt ×1 (`ARBA00026476` → `GO:0005254`), PINC ×1 (the 1998 TAS row), Reactome ×1 (CLCA1
as a participant in ion channel transport), RGD ×1 (the rat zymogen-granule IDA) and MGI ×1
(the mouse microvillus IDA's reference). One is on the UniProt entry's own curated text (the
stale `CC FUNCTION` line), filed on that reference's `reference_review`. Four are against
the Affinage record, likewise on its `reference_review`. 8 + 1 + 4 = 13. The InterPro and
ARBA mappings are family-wide rather than CLCA1-specific: human CLCA2 carries the identical
rows from the identical sources (QuickGO, read 2026-12-24).

Reactome `R-HSA-983712` is cached locally and its own summary is the argument against the
row it supports: [source: Reactome:R-HSA-983712 "They are integral membrane proteins, typically a multimer of proteins, which, when arranged in the membrane, create a pore for the flow of ions."] `R-HSA-5333671`, which carries two of the three Reactome rows, has **no cached file
under `reactome/`**, so nothing is quoted from it and the verdicts on its two rows rest on
the primary literature alone.

## 10. On the Affinage record

Its mechanistic narrative is, unusually, right about the hard part: it leads with
"CLCA1 is a secreted, self-cleaving metalloprotease" and states plainly that the protein
does not form a channel. What it gets wrong is at the edges:

1. Its `molecular_activity` grounding includes `GO:0008092 cytoskeletal protein binding`,
   which none of its own 17 findings supports and which nothing read for this review
   supports.
2. It omits `PMID:15919655` entirely — the paper that settles the channel question — while
   reproducing the superseded 1998 claim "Four transmembrane domains were identified within
   the 90-kDa subunit." in its findings table with no counterweight.
3. It omits `PMID:29885864` and `PMID:31570526`, both peer-reviewed and both well before the
   2026-06-09 run date, so the mucin-architecture role appears in the record only as a 2025
   bioRxiv preprint finding ("Functional assays support CLCA1 cleaving glycosylated
   substrates, altering mucin architecture.").
4. Two of its dated findings (2002, PMID:11850505 and PMID:11994272) report experiments on
   mouse **mCLCA1** — today's `Clca3a1`, a paralogue — under a human CLCA1 record, and one
   of them is worded so that the species is easy to miss ("CLCA1 expressed in HEK293 cells
   stably expressing mCLCA1"). Both abstracts were fetched and read to check this, and both
   say plainly what they studied: [source: PMID:11850505 "RT-PCR demonstrated the expression of mCLCA1 transcripts, but not mCLCA3 transcripts, in various murine smooth muscle cells including portal vein, as well as cardiomyocytes"] and [source: PMID:11994272 "We have recently compared the biophysical and pharmacological properties of native Ca(2+)-activated Cl(-) currents in murine portal vein with mCLCA1 channels cloned from murine portal vein myocytes"]. The trap is in their titles, both of which say "CLCA1" with no species
   qualifier. One consequence worth flagging for future curation: the KCNMB1 interaction the
   Affinage record lists among CLCA1's partners was shown for the mouse paralogue, so whether
   human CLCA1 associates with KCNMB1 is untested as far as anything read here shows, and no
   binding or channel-complex annotation is proposed on it.

Each of the four is filed as a structured `source_defect`.

## 11. Environment and limits

- `data.pantherdb.org` is blocked here, so `just phylo` could not be run, there is no
  `CLCA1-phylo.yaml`, and `interpro/panther/` holds no `PTHR10579` directory at all (no
  `-paint.tsv`, no `-entries.csv`). The `GO:0005229` IBA row is therefore overruled without
  a tree citation; `just validate` is expected to emit `missing_tree_evidence` for it and
  the reason says so. The node ids `PTN000061437` and `PTN002577191` appear nowhere under
  `interpro/`.
- `reactome.org` is blocked; only `R-HSA-983712` is in the local cache.
- `rest.uniprot.org`, `current.geneontology.org`, `alliancegenome.org`,
  `informatics.jax.org`, `rest.genenames.org` and `rest.ensembl.org` were not contacted.
  Ancestry, obsoletion and annotation counts come from QuickGO; gene and MGI identifiers
  from NCBI eutils; both read 2026-12-24.
- Every annotation count quoted in this file and in the review is
  **descendant-inclusive**, because QuickGO's `goId` filter is descendant-inclusive unless
  restricted, and the convention is kept the same throughout.
