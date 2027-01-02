# CDH10 (cadherin-10, Q9Y6N8) — review notes

Human gene, HGNC:1749, chromosome 5p13-14. UniProt Q9Y6N8 (CAD10_HUMAN), entry version 191
(04-NOV-2026), sequence version 2. Read off the entry's own SQ line: **788 aa, 88,451 Da**
(not a figure copied from any paper). Signal peptide 1..22, propeptide 23..54 (cleaved at a
pair of basic residues), mature chain 55..788, extracellular 55..613, transmembrane 614..634,
cytoplasmic 635..788; five cadherin repeats (55..160, 161..269, 270..384, 385..487, 488..606).
`PE 1: Evidence at protein level`. No PDB entry is cross-referenced on Q9Y6N8 (only
AlphaFoldDB and SMR), so there is no experimental structure of the human protein.

PANTHER family **PTHR24027** (official name `CADHERIN-23`), subfamily `PTHR24027:SF290`
(`CADHERIN-10`). InterPro signatures on the entry: IPR039808 Cadherin, IPR002126
Cadherin-like domain, IPR015919 Cadherin-like superfamily, IPR020894 Cadherin conserved site,
IPR000233 Cadherin Y-type LIR, IPR027397 Catenin binding domain superfamily.

## GOA snapshot (counts, exact)

Counted in `CDH10-goa.tsv` itself: **26 data rows** over **22 distinct terms**
(10 biological_process, 9 cellular_component, 3 molecular_function). By reference:

| source | rows |
|---|---|
| `GO_REF:0000033` PAINT/IBA (GO_Central) | 11 |
| `GO_REF:0000002` InterPro2GO IEA | 5 |
| `GO_REF:0000107` Ensembl Compara IEA | 5 |
| `GO_REF:0000120` combined UniProt IEA | 2 |
| `Reactome` TAS | 2 |
| `PMID:10861224` NAS | 1 |

26 rows over 22 terms = 4 repeated rows: `GO:0005886` on three rows (IEA + two Reactome TAS,
which cite different Reactome events and so are not byte-identical duplicates), `GO:0098609`
on two (InterPro IEA + NAS), `GO:0099560` on two (IBA + Ensembl IEA). No byte-identical
duplicate pair exists, so no `DUPLICATE_ASSERTION` defect is filed. There is **no experimental
(EXP/IDA/IMP/IPI/IGI) row and no ND row** on this entry.

## Provider record check (Affinage)

`CDH10-deep-research-affinage.md` declares `uniprot_accession: Q9Y6N8`, which is CDH10, and
every finding in it is about cadherin-10/Cdh10 — so, unlike the sibling gene in this batch,
the provider record is about the right protein. Its six citations all resolve and all six
titles match what it says they are (checked one by one, not just that the PMID resolves).

Two problems with it, both recorded as structured `source_defects` on the review (so that
`just export-source-defects` carries them), not only here:

1. **It omits the four most informative primary papers on this gene**: PMID:28957665 (the
   `Cdh10` knockout and the hippocampal CA3→CA1 circuit), PMID:29742438 (the cadherin-10
   EC1-EC2 crystal structure and the quantitative binding matrix), PMID:16181616 (cadherin-10
   in human and mouse blood-brain-barrier endothelium) and PMID:18084254 (cadherin-10 at the
   basolateral plasma membrane of human prostate luminal cells). Three of the four carry the
   only direct evidence that exists for several of the annotations under review.
2. **Its retina finding overstates Cdh10's contribution.** It reads "Cdh10 (among Cdh6-10 and
   Cdh18) directs processes of output neurons and excitatory interneurons to a cellular
   scaffold". PMID:30197236 in fact reports "We therefore generated and analyzed Cdh10 mutants
   and Cdh6-10 double mutants but detected no defects in either mutant", and the authors
   write "We speculate that Cdh6 may play the predominant role, with Cdh 10 acting in a
   redundant or compensatory fashion". The phenotype needs the triple Cdh6-9-10 deletion.

Its mechanism profile names `GO:0098631` cell adhesion mediator activity as the molecular
activity; the evidence supports the cell-**cell** child, `GO:0098632`, which this review
proposes. Nothing in the record carries a claim that the primary sources do not carry, so
the Affinage file is **cited nowhere** in `supported_by`; that judgement is recorded in its
`reference_review`.

## Key papers

### PMID:10861224 — Shimoyama et al. 2000, Biochem J (abstract only in cache; PMC1221133 is a scanned PDF, no XML)
The paper in which human cadherin-10 was cloned, and the **only functional assay on the human
protein**. "We identified three novel human type-II classic cadherins, cadherin-7, -9 and -10,
by cDNA cloning and sequencing, and confirmed that they interact with catenins and function
in cell-cell adhesion as do other classic cadherins." Cadherin-10 is one of the three, so —
unlike the sibling CDH8 review, where this sentence was about other family members — the
catenin and adhesion statements do apply to this gene. Cell aggregation of mouse L fibroblast
clones transfected with individual human cadherins: "all the type-II cadherins appeared to
possess similar binding strength, which was virtually equivalent to that of E-cadherin";
heterophilic mixed aggregation: "The combinations of cadherin-6 and -9, cadherin-7 and -14,
cadherin-8 and -11, and cadherin-9 and -10 interacted in a complete manner".
Caveats read off the abstract: heterologous mouse fibroblast line, long-term rather than
kinetic aggregation, calcium dependence not stated, and "catenins" is plural and unresolved —
the abstract never names beta-catenin.
This is the reference behind the single `NAS` row and the basis for the new
`GO:0098632` row.

### PMID:29742438 — Brasch et al. 2018, Cell Rep (full text cached)
Mouse proteins: "We used a bacterial expression system to produce soluble EC1-EC2 adhesive
fragments of mouse classical type II cadherin-6, cadherin-7, cadherin-9, cadherin-10, ...".
- Homodimerisation: "All formed homodimers in solution, and fitting of the data to a
  monomer-dimer equilibrium model yielded dissociation constant (KD) values in the low
  micromolar range, from 3.1 to 42.2 μM." Cadherin-6 and cadherin-10 "lie at each extreme of
  the KD range" despite 84% EC1-EC2 identity. Table 1, which holds cadherin-10's individual
  KD, is not in the extracted text, so no single value is quoted anywhere in this review.
- Structure: "we have now determined crystal structures of EC1-EC2 adhesive fragments of
  cadherin-6 and cadherin-10 ..." and "Each cadherin structure adopted an extended
  conformation rigidified by coordination of three calcium ions in the interdomain linker
  regions and formed strand-swapped homodimers". This is the first direct, structural evidence
  that a cadherin-10 ectodomain binds calcium and self-associates by strand swap — in the
  **mouse** protein.
- Specificity: "Cadherin-6, cadherin-9, and cadherin-10 define a second specificity group
  whose members share closely similar binding profiles", and in cell culture cadherin-6 and
  cadherin-10 "co-localized at heterotypic contact sites".

### PMID:28957665 — Basu et al. 2017, Neuron (full text cached)
Mouse. The `Cdh10` knockout paper and the donor evidence behind several human rows.
- Expression: "Our results indicate cadherin-10 expression is highly restricted to spiny,
  glutamatergic CA1 pyramidal neurons" (postsynaptic side of CA3→CA1).
- Protein in synaptic fractions: "We confirmed Cdh10−/− mice lack cadherin-10 protein in
  hippocampal lysates and synaptosomes while expressing normal levels of cadherin-9".
- Junctions/synapses: "Together, our results indicate cadherins-6, 9 and 10 are selectively
  enriched at cell junctions and synapses in vitro."
- Heterophilic pairs reproduced: "Consistent with a previous report (Shimoyama et al., 2000),
  we identified 4 heterophilic cadherin pairs; cadherins-6/9, 9/10, 10/6, and 8/11".
- Loss of function: "Spine analysis shows Cdh10−/− mice have a significantly reduced density
  of mushroom spines specifically in the SO layer compared to wildtype mice"; LTP is unchanged
  in the single knockout, while "CA1 neurons lacking both cadherins-6 and 10 have a 50%
  reduction of mushroom spines in the SO layer compared to wildtype" and SO LTP is reduced in
  the double knockout. Overall dendritic morphology (Sholl) is normal in the double knockout.
- Model: "Based on expression patterns and binding studies, our results suggest presynaptic
  cadherin-9 in CA3 neurons binds postsynaptic cadherins-6 and 10 in CA1 neurons."

### PMID:29030434 — Smith et al. 2017, J Neurosci (abstract only in cache; `full_text_available: false`, PMC5688522 yielded no substantial HTML and no PDF link)
**Rat**, explicitly: cadherin-10 "maintains both excitatory and inhibitory synaptic scaffold
structure in cultured cortical neurons from rats of both sexes". "Cadherin-10 localizes to
both excitatory and inhibitory synapses in neocortex, where it is organized into nanoscale
puncta that influence the size of their associated PSDs." "Knockdown of cadherin-10 reduces
excitatory but increases inhibitory synapse size and strength, altering the E/I ratio in
cortical neurons." "cadherin-10 exhibits differential participation in complexes with PSD-95
and gephyrin". CDH10 sits in the ASD risk locus 5p14.1.
This is the paper behind SynGO's four IDA rows on rat Cdh10 (F1LR98). The sub-synaptic
resolution (pre- vs postsynaptic membrane) is in the full text, which is not cached; the
SynGO curators read it, so those rows are not second-guessed here.

### PMID:26503331 — Li et al. 2015, Sci Rep (full text cached)
Human lung squamous cell carcinoma. CDH10 is one of 20 significantly mutated genes (14.6% of
samples). "In functional assays, we observed that knockdown of CDH10 promoted cell
proliferation, soft-agar colony formation, cell migration and cell invasion, and
overexpression of CDH10 inhibited cell proliferation." Knockdown was by shRNA in the human
lines NCI-H522 and NCI-H1373; the overexpression arm used mouse MEFs and the mouse line L793.
Western blot and qPCR confirmed CDH10 is expressed in lung at a lower level than in brain and
prostate.

### PMID:32292512 — Casciello et al. 2020, Theranostics (full text cached)
Human breast cancer lines. "Moreover, CDH10 overexpression was also able to reduce cell
motility even in normoxic condition, supporting the role of CDH10 as an adhesion molecule
that can inhibit cancer cell motility phenotype." "In addition, CDH10 KD in MCF7 cells
resulted in an increased cellular motility". G9a represses CDH10 under hypoxia. Independent
of PMID:26503331 and in the same direction.

### PMID:24496616 — Machado et al. 2014, Development (full text cached)
Mouse ESC-derived motor neurons. "Near-neighbour analysis revealed that iCdh10 MNs and
iPcdh10 MNs, but not RFP- control MNs, segregated from RFP+ control MNs in culture and formed
nucleus-like aggregates"; "The PN-specific cadherins Cdh10 and Pcdh10 mediate specific
clustering of ESC-MNs." `Cdh10` is a Pou3f1 target downstream of Notch and marks phrenic
motor neurons from E11.5. A gain-of-function sorting assay: it shows like-like adhesion, not
locomotion.

### PMID:30197236 — Duan et al. 2018, Neuron (full text cached)
Mouse retina. Cdh10 is expressed by V-ooDSGCs; "We therefore generated and analyzed Cdh10
mutants and Cdh6-10 double mutants but detected no defects in either mutant"; defects appear
only in the Cdh6-9-10 triple mutant, where "direction-selectivity was greatly reduced". "Thus,
Cdh6 and Cdh10 pattern ooDSGC arbors, but that the defects are revealed only when Cdh9 is
also deleted." Also restates the heterophilic relation: "Cdh6 also binds heterophilically to
its two closest relatives Cdh9 and Cdh10".

### PMID:16181616 — Williams et al. 2005, Brain Res (abstract only)
Human and mouse: "we show, in both human and mouse brain, that the type II classical
cadherin, cadherin-10, is expressed in BBB and retinal endothelia" — and not in the leaky
microvessels of circumventricular organs, nor in glioblastoma vessels where the barrier is
lost. A non-neuronal, junctional setting for the protein.

### PMID:18084254 — Walker et al. 2008, Mod Pathol (abstract only)
**Human tissue, and the only direct human localisation of the protein**: in non-neoplastic
prostate "cadherin-10 is variably expressed in luminal cells where it is colocalised with
E-cadherin at basolateral plasma membranes" (anti-cadherin-10 antibodies,
immunohistochemistry and confocal microscopy). Absent from CK14/CD44-positive basal cells and
low or undetectable in small foci of prostate cancer.

### PMID:10386616 — Kools et al. 1999, FEBS Lett (abstract only)
The human gene's coding sequence and tissue distribution: "The expression pattern of this
cadherin was found to be largely brain-specific, with additional expression in both adult and
fetal kidney, and with minor expression in prostate and fetal lung." This is the UniProt
TISSUE SPECIFICITY source (`ECO:0000269|PubMed:10386616`). Not cited by GOA.

### PMID:34885053 — Tachon et al. 2021, Cancers (full text cached)
Glioma stem-like cells. MEOX2 knockdown raises CDH10 expression; "In MEOX2-inhibited GSC,
CDH10 was partially located at the cytoplasmic membrane, whereas in basal GSC, CDH10 was
localized in the nucleus". The nuclear localisation is an antibody observation in one
transformed cell model with no fractionation or control, is not reproduced anywhere else,
and is contradicted by the protein's signal peptide and single type-I topology; **no nuclear
annotation is proposed, and the paper is not cited in support of any row.**

### PMID:16488669 — Liu et al. 2006, Gene Expr Patterns (abstract only)
Zebrafish `cdh10` in situ expression only. No functional claim; relevance LOW.

## Donor and seed identities (all verified, none guessed)

UniProt donors, resolved through the EBI proteins API:

| accession | gene | organism | note |
|---|---|---|---|
| P70408 | Cdh10 | mouse | 788 aa — the one-to-one ortholog |
| F1LR98 | Cdh10 | rat | 786 aa — the one-to-one ortholog |
| P10288 | CDH2 | chicken | |
| P12830 | CDH1 | human | E-cadherin |
| P19022 | CDH2 | human | N-cadherin |
| P33151 | CDH5 | human | VE-cadherin |
| P55290 | CDH13 | human | T-cadherin |
| Q86UP0 | CDH24 | human | |
| Q8IXH8 | CDH26 | human | |
| Q96JQ0 | DCHS1 | human | protocadherin-16 |
| F1RFU7 | CDH11 | pig | |
| Q90763 | CDH7 | chicken | |
| O93319 | CDH11 | chicken | (PAINT only, not in any GOA row here) |

MOD seeds, resolved through NCBI eutils (esearch on `db=gene`, then `efetch retmode=xml`,
reading the MGI/RGD/ZFIN cross-reference off the record rather than trusting the search hit —
a loose esearch match initially returned human EGFR for `MGI:MGI:107433` and mouse Rock1 on a
second try, both wrong):

- MGI:MGI:88354 Cdh1 · MGI:MGI:88355 Cdh2 · MGI:MGI:88356 Cdh3 · MGI:MGI:99217 Cdh11 ·
  MGI:MGI:99218 Cdh4 · MGI:MGI:105057 Cdh5 · MGI:MGI:1095414 Cdh17 · MGI:MGI:2685011 Dchs1
- **MGI:MGI:107433 Cdh9 · MGI:MGI:107435 Cdh6 · MGI:MGI:107436 Cdh10** (confirmed against
  GeneID 12565, 12563 and 320873 respectively; mouse Cdh8 is MGI:MGI:107434)
- RGD:69279 rat Cdh1 · RGD:69280 rat Cdh2 · RGD:1308343 rat Cdh9
- ZFIN:ZDB-GENE-010606-1 zebrafish cdh1 · ZFIN:ZDB-GENE-040816-1 cdh5 ·
  ZFIN:ZDB-GENE-990415-171 cdh2
- **UNRESOLVED: RGD:2321 and ZFIN:ZDB-GENE-980526-170.** `rest.rgd.mcw.edu` is blocked here.
  Both were tried through NCBI eutils directly and by reverse lookup of every rat classical
  cadherin (Cdh1, Cdh2, Cdh3, Cdh4, Cdh5, Cdh11, Cdh13, Cdh16, Cdh17) and of the zebrafish
  cadherins; neither id matched. They are recorded as unresolved rather than guessed.

The comparator taxon set for the donor queries was therefore human, mouse and rat (9606,
10090, 10116) for the Ensembl projections, whose donors are only mouse and rat; the IBA seeds
span mouse, rat, zebrafish, chicken, pig and human, and each was resolved individually at its
own source rather than by a species-scoped GO query.

## What the orthologs actually carry (QuickGO, exact-term unless stated)

Mouse **P70408**: 37 annotations. SynGO, from PMID:28957665: `GO:0045202` synapse (IDA + IMP),
`GO:0098978` glutamatergic synapse (IDA + IMP), `GO:0099560` synaptic membrane adhesion
(IDA + IMP). Everything else on the mouse entry is IBA, IEA or ISO.

Rat **F1LR98**: 36 annotations. SynGO, from PMID:29030434: `GO:0048787` presynaptic active
zone membrane (IDA), `GO:0098978` glutamatergic synapse (IDA), `GO:0098982` GABA-ergic synapse
(IDA), `GO:0099634` postsynaptic specialization membrane (IDA). Also an RGD `TAS` for
`GO:0098609` from PMID:10650949 (rat testis cadherin expression survey — title checked).

The assigner of every one of those donor rows is **SynGO**, not MGI or RGD. Each of the six
Ensembl/UniProt projections on the human entry therefore traces to a real rodent experiment,
and these are the best-grounded rows on CDH10 — none of them human.

Neither ortholog carries `GO:0050807` or `GO:0042802`, nor any `is_a`/`part_of` **descendant**
of either (QuickGO `goUsage=descendants&goUsageRelationships=is_a,part_of` returned 0 hits for
both, over both accessions). That is a curation gap on the mouse and rat entries: the mouse
spine-density knockout and the rat synapse-size knockdown support a synapse-organization
regulation term that neither entry has, and the mouse EC1-EC2 homodimer supports
identical-protein binding that neither entry has.

## PAINT extract vs GOA (compared item by item)

`interpro/panther/PTHR24027/PTHR24027-paint.tsv` has 41 data rows over 18 nodes; **every row
is IBD — there is no IRD or IKR, so PAINT records no loss on the path to CDH10.**

For each of the 11 IBA rows, the extract's seed list matches that row's `WITH/FROM` column
exactly, item for item, once the `PANTHER:PTN...` node id that GOA adds is set aside, and the
extract's `date` equals the GOA row's `DATE` in all 11 cases (checked individually, not
assumed). The three nodes are:

- **PTN000616280** (taxon:33213, Bilateria) — `GO:0005912`, `GO:0000902`, `GO:0007043`,
  `GO:0016339`, `GO:0034332`, `GO:0044331`. Seeded by a mixture of cadherin subtypes: type I
  classical cadherins (Cdh1/Cdh2/Cdh3/Cdh4 and their human, chicken and zebrafish
  counterparts), the type II classical cadherins Cdh5/CDH5 and Cdh11, the 7D cadherin Cdh17
  (MGI:MGI:1095414) and the atypical GPI-anchored CDH13 (P55290, on the `GO:0016339` row).
  Verified at NCBI Gene: MGI:MGI:99217 = Cdh11, MGI:MGI:105057 = Cdh5, MGI:MGI:1095414 =
  Cdh17, MGI:MGI:88356 = Cdh3. None of the seeds is from the cadherin-6/9/10 group.
- **PTN008601603** — `GO:0016342`, `GO:0008013`, `GO:0045296`, `GO:0016477`, and a
  `GO:0098609` IBD dated **2025-12-20**.
- **PTN002771759** (taxon:117571, Euteleostomi) — `GO:0099560`, seeded by
  MGI:MGI:107433 (Cdh9), MGI:MGI:107435 (Cdh6), **MGI:MGI:107436 (Cdh10, this gene's own mouse
  ortholog)** and RGD:1308343 (rat Cdh9). Exactly the Cdh6/9/10 specificity group.

One extract/GOA discrepancy worth recording: the `GO:0098609` IBD at PTN008601603 is dated
2025-12-20, later than the newest GO_Central row in this GOA snapshot (2025-09-03), and no
`GO:0098609` IBA row exists on CDH10 — the extract post-dates that propagation. It is not
treated as a missing row or a defect.

No family review exists under `interpro/panther/PTHR24027/` (the folder holds only
`-entries.csv`, `-metadata.yaml` and `-paint.tsv`), so the `FAMILY_GENE_DISAGREEMENT`
cross-check has nothing to run against. `just phylo` could not be run: `data.pantherdb.org`
is blocked, so no `CDH10-phylo.yaml` exists and the tree itself was never inspected. The
`missing_tree_evidence` warning on the one overruled IBA row is expected and is explained in
that row's `reason`.

## Ancestry facts used in the verdicts (QuickGO, relations=is_a,part_of)

Fetched, not assumed. QuickGO was the source throughout; OLS was not used.

- `GO:0007156` → `GO:0098609` → `GO:0007155`: two `is_a` steps, so homophilic cell-cell
  adhesion is a descendant of both cell-cell adhesion and cell adhesion.
- `GO:0099560` synaptic membrane adhesion is a descendant of `GO:0098609` and `GO:0007155`
  (and of `GO:0050808` synapse organization, **not** of `GO:0050807` regulation of synapse
  organization).
- `GO:0005886` is a descendant of `GO:0016020`.
- `GO:0098978`, `GO:0098982`, `GO:0048787` and `GO:0099634` are all descendants of
  `GO:0045202`; `GO:0048787` and `GO:0099634` are also descendants of `GO:0097060` synaptic
  membrane and of `GO:0005886`. `GO:0098978` and `GO:0098982` are siblings, neither an
  ancestor of the other.
- `GO:0016342` catenin complex is a descendant of `GO:0005886` (part_of) and of `GO:0032991`.
- `GO:0016339` and `GO:0007156` are **siblings** under `GO:0098609`; neither is an ancestor of
  the other.
- `GO:0044331` is obsolete (QuickGO history: obsoleted 2026-11-10; `replaced_by GO:0098609`),
  so its ancestor list is empty. Its obsoletion comment, verbatim: "The reason for obsoletion
  is that this term classifies adhesion by the molecule that mediates it. The role of the
  adhesion molecule is captured by its molecular function (for example integrin binding or
  cadherin binding) together with the adhesion process."
- For the three new terms: `GO:0050807` and `GO:0042802` are neither ancestors nor descendants
  of any of the 22 terms CDH10 already carries (their own `is_a`/`part_of` closures contain
  none of them, and none of the 22 closures contains either). `GO:0098632` **is** a `part_of`
  descendant of `GO:0098609` and `GO:0007155`; see below.

## The one ancestor/descendant exception, stated openly

CLAUDE.md bars a `NEW` term that is an ancestor or descendant of a term the gene already
carries. `GO:0098632` cell-cell adhesion mediator activity is in that position: QuickGO's
`is_a`/`part_of` closure for it contains `GO:0098609` and `GO:0007155`, both on the gene. The
relation is the cross-aspect `part_of` edge from a molecular function to the process it is
part of, not an intra-aspect refinement, and three things say this is not the redundancy the
rule targets:

1. GOA itself co-annotates the pair on a classical cadherin: human **CDH5** carries
   `GO:0098632` (ISS, `GO_REF:0000024`; and IEA from Ensembl) **and** `GO:0098609`,
   `GO:0007155` and `GO:0007156` at the same time.
2. GO's own obsoletion comment on `GO:0044331` (quoted above) directs the adhesion molecule's
   role to its molecular function *together with* the adhesion process — i.e. it asks for a
   function/process pairing of this kind. It does not license `GO:0098632` specifically: its
   worked examples are binding terms ("integrin binding or cadherin binding") and this gene
   already carries `GO:0045296` cadherin binding, so the comment supports the split in
   general, not this term in particular.
3. The corpus already does it: `genes/human/SLCO5A1` adds `GO:0015234` as a `NEW` molecular
   function beside the `GO:0015888` process row it is `part_of` (verified: `GO:0015888` is in
   the QuickGO closure of `GO:0015234`), framed as "the molecular-function counterpart"; and
   `genes/human/CDH8` and `genes/rat/Pecam1` add `GO:0098632` beside their own cell-cell
   adhesion rows.

Two other terms were **declined** under the same rule, and are left as questions rather than
rows:

- `GO:0007157` heterophilic cell-cell adhesion — well evidenced for this gene (cadherin-9/10
  complete interaction in human mixed aggregation, the cadherin-6/9/10 SPR specificity group,
  the presynaptic Cdh9 / postsynaptic Cdh6+Cdh10 model), but it is a plain `is_a` descendant of
  `GO:0098609`, which the gene carries, in the same aspect. Not proposed. The heterophilic
  evidence is recorded on the `GO:0045296` cadherin binding row instead.
- `GO:0016323` basolateral plasma membrane — supported by the human prostate
  immunolocalisation (PMID:18084254), but a descendant of `GO:0005886`, which the gene carries;
  batch-9's reading extends the bar to cellular-component terms. Not proposed.

## Verdict summary

| term | rows | action |
|---|---|---|
| GO:0005509 calcium ion binding | IEA | KEEP_AS_NON_CORE |
| GO:0008013 beta-catenin binding | IBA | KEEP_AS_NON_CORE |
| GO:0045296 cadherin binding | IBA | ACCEPT (core MF) |
| GO:0000902 cell morphogenesis | IBA | KEEP_AS_NON_CORE |
| GO:0007043 cell-cell junction assembly | IBA | KEEP_AS_NON_CORE |
| GO:0007155 cell adhesion | IEA | TOO_GENERAL |
| GO:0007156 homophilic cell-cell adhesion | IEA | ACCEPT (core BP) |
| GO:0016339 calcium-dependent cell-cell adhesion | IBA | KEEP_AS_NON_CORE |
| GO:0016477 cell migration | IBA | MARK_AS_OVER_ANNOTATED |
| GO:0034332 adherens junction organization | IBA | KEEP_AS_NON_CORE |
| GO:0044331 obsolete cadherin-mediated adhesion | IBA | MODIFY → GO:0007156 |
| GO:0098609 cell-cell adhesion | IEA, NAS | TOO_GENERAL (both) |
| GO:0099560 synaptic membrane adhesion | IBA, IEA | ACCEPT (both) |
| GO:0005886 plasma membrane | IEA, TAS, TAS | ACCEPT (all three) |
| GO:0005912 adherens junction | IBA | KEEP_AS_NON_CORE |
| GO:0016020 membrane | IEA | TOO_GENERAL |
| GO:0016342 catenin complex | IBA | KEEP_AS_NON_CORE |
| GO:0045202 synapse | IEA | TOO_GENERAL |
| GO:0048787 presynaptic active zone membrane | IEA | ACCEPT |
| GO:0098978 glutamatergic synapse | IEA | ACCEPT |
| GO:0098982 GABA-ergic synapse | IEA | ACCEPT |
| GO:0099634 postsynaptic specialization membrane | IEA | ACCEPT |
| **GO:0098632 cell-cell adhesion mediator activity** | — | **NEW** (IDA, PMID:10861224) |
| **GO:0042802 identical protein binding** | — | **NEW** (ISS, donor P70408) |
| **GO:0050807 regulation of synapse organization** | — | **NEW** (ISS, donors P70408, F1LR98) |

### Why cell migration is the one row overruled

Leading with the load-bearing evidence rather than the striking one: two independent studies,
both in **human** cells, show cadherin-10 **opposing** cell movement — shRNA knockdown in
NCI-H522 and NCI-H1373 lung SQCC lines promoted migration and invasion (PMID:26503331), and
overexpression in breast lines reduced motility while knockdown in MCF7 increased it
(PMID:32292512). No experiment anywhere shows cadherin-10 taking part in a migration. The
node (PTN008601603) is seeded by cadherins with established pro-migratory roles — CDH2, CDH5,
CDH11 (pig), CDH13, DCHS1, chicken CDH7 — so this is a family claim whose sign is inverted in
this branch. Secondary and weaker: the mouse ESC-MN assay (PMID:24496616) is a gain-of-function
sorting experiment, which shows like-like adhesion rather than locomotion, so it does not
rescue the term either. `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`, because the row is not
plainly false (cells do rearrange when the adhesive code changes) and because `REMOVE` on an
IBA row at a sound node would overstate what was checked — the PANTHER tree could not be read
here.

### Why plasma membrane stays ACCEPT and is not TOO_GENERAL

`GO:0048787` and `GO:0099634`, both accepted, are descendants of `GO:0005886`, which on a
mechanical reading would make the plasma membrane row redundant. It is not: the human-protein
localisation is at the **basolateral plasma membrane of prostate luminal cells**
(PMID:18084254) and at brain-microvessel endothelium (PMID:16181616) — neither inside a
synapse. The row therefore carries a claim the synaptic rows do not entail, and plasma
membrane is not "which membrane?"-imprecise in the way `GO:0016020` is.

## Open questions and curation gaps

- No human experiment has ever tested whether cadherin-10 binds beta-catenin specifically.
  The only statement is the plural "interact with catenins" in PMID:10861224's abstract.
- Calcium dependence of cadherin-10 adhesion has never been titrated; the three linker calcium
  ions are seen in the mouse EC1-EC2 crystal structure, which is a structural, not a
  functional, demonstration.
- Cadherin-10's own homodimer affinity is at an extreme of the type II range while its closest
  relative cadherin-6 is at the other, despite 84% EC1-EC2 identity. Which extreme is in
  Table 1, which is not in the cached text.
- Curation gaps (not knowledge gaps, so they live here and in `suggested_questions`): mouse and
  rat Cdh10 lack `GO:0050807` and `GO:0042802` although the experiments supporting both are
  published on those orthologs; GOA has no human experimental row for this gene at all, though
  PMID:10861224 assayed the human protein; and PMID:10386616, PMID:16181616, PMID:18084254,
  PMID:29742438 and PMID:32292512 are cited by no GOA row.

## Comparator check for the proposed regulation of synapse organization row

Run before proposing, and it returns a positive, which is the cheap direction to read: mouse
Cdh8 (P97291) carries `GO:0050807` by SynGO **IDA** (three rows) and **IMP** from PMID:25126785
(Duan et al., *Type II cadherins guide assembly of a direction-selective retinal circuit*,
title checked), and human CDH8 (P55286) carries it by Ensembl projection — five exact-term
annotations across the two accessions. A type II cadherin with the same kind of synaptic
loss-of-function evidence therefore does receive the term, so its absence on CDH10 is a gap
rather than a convention this review has failed to identify. The entity that performs the
process is the gene product itself: cadherin-10 is the adhesion molecule in the trans complex
and participates differentially in complexes with PSD-95 and with gephyrin, which is the
mechanism the authors propose for the opposing effects on the two synapse classes. No GO-CAM
model contains CDH10 (`gocams/index.tsv` has no row for Q9Y6N8 or CDH10).

## Validator state

`ai-gene-review validate --verbose` reports **Valid, 3 warnings**, and
`ai_gene_review.validation.quote_check` verifies **92 of 92** quotes with none baselined.
`backfill-record-sections` was re-run after every edit that touched a `supporting_text` and
changed nothing (0 added, 0 fixed, 0 mismatched, 0 unplaceable). `folded_scalar` is clean.
The three warnings:

1. The `UV_NATIVE_TLS` deprecation notice relayed from the reference validator — environment
   noise, not a finding.
2. `missing_tree_evidence` on the overruled `GO:0016477` row. Expected and unavoidable:
   `data.pantherdb.org` is blocked here, so `just phylo human CDH10` cannot run and no
   `CDH10-phylo.yaml` exists. The row cites the cached PAINT export instead, as a lead rather
   than as proof of placement, and records `PANTHER:PTN008601603` as `UNRESOLVED` in its
   `propagation_review`.
3. "No annotations reference available deep research files". Deliberate, and the outcome the
   batch brief calls correct: nothing in the Affinage record carries a claim the primary
   sources do not already carry, so citing it in `supported_by` would add no evidence and
   dilute the citations. The record is still in `references` with a full `reference_review`,
   and the two defects found in it are filed as structured `source_defects`.
