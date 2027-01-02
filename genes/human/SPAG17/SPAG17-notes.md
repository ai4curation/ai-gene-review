# SPAG17 (human, UniProtKB:Q6Q759) — review notes

Working notes for the GO annotation review. All database queries in this file were run on
2026-12-31 unless another date is given. QuickGO was the ontology and annotation service used
throughout; OLS was not used for ancestry, following the batch instruction that QuickGO is the
service the repository's own checks use.

## 1. The protein

Read off the entry's own flat file (`file:human/SPAG17/SPAG17-uniprot.txt`): 2223 residues,
251742 Da, Swiss-Prot entry version 151 (04-NOV-2026), chromosome 1, HGNC:26620, MANE-Select
ENST00000336338.10 / NM_206996.4. No transmembrane segment, no signal peptide and no catalytic
motif are annotated. The features are three predicted coiled coils (266..295, 940..966,
1874..1907, all `ECO:0000255`), nine MobiDB-lite disordered regions, and one Pfam match,
PF14874 PapD-like. The family cross-references are `DR   InterPro; IPR026173; SPAG17.` and
`DR   PANTHER; PTHR21963; PF6; 1.` — the PANTHER family's own name is the *Chlamydomonas*
gene, PF6, which is the orthology relationship the whole annotation set rests on.

No isoforms are recorded in the entry: there is no `CC   -!- ALTERNATIVE PRODUCTS` block and no
`VAR_SEQ` feature, so every row in this review is a whole-entry claim. That matters, because the
mouse literature reports several SPAG17 protein species with tissue-specific requirements
(§5.6), and it is a curation gap rather than a settled negative.

Protein existence is `PE   1: Evidence at protein level;` — quoted nowhere in the review as
support, per the UniProt-quoting rules.

## 2. What is under review: the GOA file

`SPAG17-goa.tsv` holds 23 rows (counted with `tail -n +2 SPAG17-goa.tsv | wc -l`), over 13
distinct GO terms: 6 biological-process terms and 7 cellular-component terms. **There is no
molecular-function row of any kind**, not even `GO:0005515` protein binding. QuickGO returned
the same 23 rows for Q6Q759 on 2026-12-31, so the cached file is current.

By evidence code (`cut -f9 | sort | uniq -c`): IBA 3, IEA 11, ISS 9. By reference
(`cut -f10`): GO_REF:0000024 nine, GO_REF:0000033 three, GO_REF:0000044 one, GO_REF:0000107 six,
GO_REF:0000108 one, GO_REF:0000120 three. By assigner (`cut -f14`): UniProt 13, Ensembl 6,
GO_Central 3, GOC 1.

**Not one row cites a publication.** Every claim on the human gene is either a phylogenetic
inference (GO_Central/PAINT), an orthology projection from mouse (UniProt ISS, Ensembl Compara),
a UniProt subcellular-location vocabulary mapping, or an inter-ontology logical inference. The
review therefore turns almost entirely on two questions: does the mouse donor's experimental
evidence hold, and does the human literature — which GOA has not yet reached — say the same
thing.

The one duplicate: `GO:0005794` Golgi apparatus appears twice as ISS from GO_REF:0000024 with
the same qualifier, donor and assigner, differing only in DATE (20220103 and 20250130). QuickGO
shows both. Filed as a `DUPLICATE_ASSERTION` / `SUSPECTED` defect with `requested_change: CHECK`
on the newer row, and the review collapses the pair into one verdict. The hedge is deliberate:
the repository has previously found that two identical ISS rows usually reflect one transfer per
donor annotation rather than a curator slip, and the donor does carry two Golgi rows (an IEA from
the subcellular-location vocabulary and an IDA). Against that reading, the 20250130 pass also
added cytoplasm, which the 20220103 pass had not transferred, and the donor's cytoplasm IDA
(20210812) predates its Golgi IDA (20220103), so the dates do not line up with a one-row-per-donor-row
design either.

## 3. The donor: mouse Spag17, UniProtKB:Q5S003

Nine ISS rows and six Ensembl Compara projections name `UniProtKB:Q5S003` (plus
`ensembl:ENSMUSP00000134066`) in WITH/FROM. QuickGO returns 24 annotations for Q5S003. The nine
ISS rows cover **eight distinct terms**, because GO:0005794 appears twice, and every one of those
eight is carried by the donor **experimentally**, which is unusual and makes the transfers
unusually safe. The table adds a ninth row, GO:1990716, which is not in the ISS set but is the
term the IBA and Compara rows carry, so the donor evidence for it belongs here too:

| term | donor evidence | donor reference | assigner (QuickGO `assignedBy`) |
|---|---|---|---|
| GO:0001669 acrosomal vesicle | IDA | PMID:29690537 | UniProt |
| GO:0002177 manchette | IDA | PMID:29690537 | UniProt |
| GO:0005737 cytoplasm | IDA | PMID:29690537 | UniProt |
| GO:0005794 Golgi apparatus | IDA | PMID:29690537 | UniProt |
| GO:0007283 spermatogenesis | IMP | PMID:29690537 | UniProt |
| GO:0044458 motile cilium assembly | IMP | PMID:32988999 | UniProt |
| GO:1905198 manchette assembly | IMP | PMID:29690537 | UniProt |
| GO:1990953 intramanchette transport | IMP | PMID:29690537 | UniProt |
| GO:1990716 axonemal central apparatus (not an ISS term here; IBA and Compara) | IDA and IMP | PMID:15827353 and PMID:23418344 | MGI |

Assigners were read from QuickGO's `assignedBy` field, not assumed: the eight germ-cell rows are
**UniProt**, not MGI, and only the two central-apparatus rows and the four GO:0003351 / one
GO:1904158 IMP rows are MGI. Two donor rows have no experimental backing at all:
`GO:0005856` cytoskeleton (IEA, GO_REF:0000044, from `UniProtKB-SubCell:SL-0090`) and
`GO:0005576` extracellular region (IEA, GO_REF:0000108, inferred from `GO:0003351`) — i.e. the
donor carries the same two machine-made rows the human entry does, which is a clue that both are
pipeline products rather than curated claims.

Because the donor does carry each of the eight ISS terms, ISO would fit those rows as well as
ISS. They are
left as ISS throughout and the point is noted on each row rather than recoded: the whole
GO_REF:0000024 set on this entry is one UniProt curator-judgement transfer from one donor, and
the ISS/ISO choice is bookkeeping, not a claim about the biology.

The donor also carries `GO:0005515` protein binding by IPI with `UniProtKB:Q9JLI7` (mouse Spag6)
from PMID:15827353, assigned by IntAct. That is the SPAG6 interaction (§5.2), and it is recorded
on the mouse protein, not the human one.

**Seed organisms.** Every WITH/FROM identifier on the human rows resolves to mouse or to a
non-organismal source: `MGI:MGI:1921612` (NCBI Gene 74362, *Mus musculus* `Spag17`, resolved
through NCBI eutils), `UniProtKB:Q5S003`, `ensembl:ENSMUSP00000134066`,
`PANTHER:PTN001095059`, `PANTHER:PTN001095061`, three `UniProtKB-SubCell:SL-*` identifiers and
one `GO:0003351`. There is no rat, zebrafish or fly seed, so comparator queries scoped to human
and mouse miss nothing here.

## 4. PANTHER / PAINT

The three IBA rows sit on two PAINT nodes, `PANTHER:PTN001095059` (GO:1904158 and GO:1990716)
and `PANTHER:PTN001095061` (GO:0003351), both seeded by `MGI:MGI:1921612`, the mouse orthologue
of this gene — not a paralogue. `data.pantherdb.org` is blocked in this environment, so
`just phylo` cannot run and there is no `SPAG17-phylo.yaml`; there is also no
`interpro/panther/PTHR21963/` directory in this checkout, so neither a family review, a
`PTHR21963-paint.tsv` seed export nor a `PTHR21963-entries.csv` representative subset could be
read. No IBA row is overruled in this review, so no tree-evidence citation is required and the
`family_gene_crosscheck` FAMILY_GENE_DISAGREEMENT check has no family review to compare against.
What can be said offline is that the seed is the one-to-one mouse orthologue with four IMP rows
of its own, which is a short but strong donor list; donor count is not a proxy for strength.

## 5. The literature

### 5.1 *Chlamydomonas* PF6 — the non-vertebrate orthologue (PMID:11251084, PMID:22278927)

PF6 is the founding member and the source of the structural model, but it is an alga, and
nothing in these two papers is evidence about the human protein except through orthology.
`pf6` mutants lose one specific central-pair projection and stop beating:
[source: PMID:11251084 "pf6-2 flagella twitch ineffectively and lack the 1a projection on the C1 microtubule of the central pair."]
and PF6 itself is what the projection needs:
[source: PMID:11251084 "The PF6 protein appears to be an essential component required for assembly of some of these polypeptides into the C1-1a projection."]
The domain dissection localises the essential part to the C-terminus
[source: PMID:22278927 "Our results demonstrate that domains near the carboxyl-terminus of PF6 are essential for motility and/or assembly of the projection."]
and supplies the mechanistic link from the projection to the motors
[source: PMID:22278927 "Analysis of double mutants lacking the amino terminus of PF6 and outer dynein arms reveal that C1a may play a role in modulating both inner and outer dynein arm activity."].
Note the authors' own hedge (`may play a role`); the dynein-modulation claim is a genetic
inference in an alga and is not asserted as an annotation anywhere in this review.

### 5.2 The mammalian orthologues and the SPAG6 interaction (PMID:15827353)

Abstract-only in the cache (`full_text_available: false`), so everything below is read from the
abstract. This is the paper behind the mouse `GO:1990716` IDA and behind the human entry's
TISSUE SPECIFICITY block. **Species discipline matters here.** The paper characterised both
orthologues, but the localisation it reports is murine:
[source: PMID:15827353 "the PF6 protein is indeed localized to the central apparatus of the sperm flagellar axoneme"]
in a sentence whose subject is the murine gene. The interaction is
[source: PMID:15827353 "We discovered that a portion of PF6 associates with the mammalian orthologue of Chlamydomonas PF16 (sperm-associated antigen 6 (SPAG6)), another central apparatus protein that is localized to the C1 microtubule in algae."]
— the abstract does not say which orthologue's fragment was used in the yeast two-hybrid assay,
and the curated record attaches the interaction to the mouse protein (IntAct IPI on Q5S003 with
mouse Spag6 Q9JLI7). I have not asserted a human SPAG6 interaction anywhere. The human
contribution the UniProt entry records from this paper is the cDNA and the expression survey,
and that one *is* human and experimental (`ECO:0000269|PubMed:15827353`):
[source: file:human/SPAG17/SPAG17-uniprot.txt "Highly expressed in testis. Expressed in organs that contain cilia-bearing cells including brain, oviduct, lung, and uterus."]

### 5.3 Mouse null: motile cilia and neonatal death (PMID:23418344)

Abstract-only. The source of the mouse `GO:0003351` (four rows) and `GO:1904158` IMPs:
[source: PMID:23418344 "The targeting of Spag17 resulted in a severe phenotype characterized by immotile nasal and tracheal cilia, reduced clearance of nasal mucus"]
and the structure behind it
[source: PMID:23418344 "Ultrastructural analysis revealed the loss of one CP microtubule in approximately one quarter of tracheal cilia axonemes, an absence of a C1 microtubule projection, and other less frequent CP structural abnormalities."].
This is the strongest evidence anywhere that loss of this protein stops epithelial cilia beating,
and it is rodent.

### 5.4 Mouse germ cells: manchette, acrosome, Golgi, intramanchette transport (PMID:29690537)

Full text available, so quotes are taken from Results. This single paper is the source of eight
of the nine donor annotations, and reading it changes two verdicts.

Localisation (Results §2.1): SPAG17 co-stains with acetylated tubulin on manchette microtubules
[source: PMID:29690537 "SPAG17 was present in the cytoplasm of germ cells and co-localized with the manchette microtubule structures throughout steps 8 to 14 in elongating spermatids."]
and in sperm
[source: PMID:29690537 "In sperm, SPAG17 decorated the tail and acrosome (Figure 1B)."].
The Golgi and acrosome claims then rest on **one marker, used for both**:
[source: PMID:29690537 "To confirm SPAG17 co-localization with acrosome and Golgi, a Pisum sativum agglutinin (PSA) lectin was used as a marker for these structures."]
[source: PMID:29690537 "Figure 2 shows the co-localization of SPAG17 with Golgi vesicles and acrosome structures."]
PSA lectin is a standard acrosome stain. It is not one of the Golgi markers
`projects/ORGANELLES.md` rule 8 accepts (GM130/GOLGA2, GRASP65, giantin/GOLGB1, TGN46,
golgin-97, mannosidase II, or p58 or beta-COP with a Golgi counterpart), and the paper did not
use brefeldin A. So the acrosome row has a line of its own plus a marker that genuinely marks
it, and the Golgi row has neither — the two rows share one quote and get different verdicts for
that reason.

Manchette structure (Results §2.3):
[source: PMID:29690537 "Figure 6 shows abnormal extension of the manchette in elongating spermatids from Spag17 knockout mice compared to elongating spermatids from wild-type mice."]
[source: PMID:29690537 "However, elongating spermatids from the knockout mice had several defects, including disorganized manchette structure (Figure 7, green arrows) or absence of the manchette in some cells and altered chromatin condensation (blue arrowhead) as well as nuclar shape."]
(the misspelling `nuclar` is the published text, quoted as it stands).

Intramanchette transport (Results §2.4): two cargoes lose their manchette localisation,
[source: PMID:29690537 "However, Pcdp1 localization along the manchette structure in the knockout elongating spermatids was altered compared to the wild-type controls (Figure 8A)."]
and
[source: PMID:29690537 "However, the protein no longer localized to the manchette."]
(of IFT20). The authors hedge the mechanism,
[source: PMID:29690537 "This finding suggests that SPAG17 may recruit Pcdp1 to the manchette microtubule directly or indirectly."]
so the gene's step within intramanchette transport is unknown, and the row is kept on the strength of a direct defect in the process rather than on a
named step.

### 5.5 Mouse skeleton and primary cilia (PMID:26017218)

Full text available.
[source: PMID:26017218 "Primary cilia from chondrocytes, osteoblasts, and embryonic fibroblasts (MEFs) isolated from knockout mice were shorter and fewer cells had primary cilia in comparison to cells from wild-type mice."]
with an siRNA control in wild-type MEFs. **No GOA row on either the human or the mouse gene
covers primary cilia or bone**, so there is nothing here to review; the question of whether to
propose one is answered under §7.

### 5.6 Mouse hypomorph: isoform- and tissue-specific requirements (PMID:32988999)

Full text available. A nonsense allele (K1746*, `Pcdo`) gives PCD-like disease and the paper's
own summary is the cleanest statement of the motile-cilium requirement:
[source: PMID:32988999 "SPAG17 is essential for proper development of the sperm flagellum and is required for either development or stability of the C1 microtubule structure within the central pair apparatus of the respiratory motile cilia, but not the brain ependymal cilia."]
with the ultrastructure
[source: PMID:32988999 "First, mutant respiratory cilia lack one of the central pair microtubule singlets in a subset of the mutant cilia"].
This paper is the donor evidence for `GO:0044458` motile cilium assembly. Two things in it cut
against other parts of the SPAG17 literature and are recorded here rather than smoothed over:
the allele abolishes some SPAG17 species in testis but not in brain (tissue-specific isoform
requirement, which the human entry's lack of isoforms cannot express), and the paper's own conclusion,
[source: PMID:32988999 "Our data indicate that the c.5236A>T Pcdo variant is a hypomorphic allele of Spag17 that causes phenotypes related to motile, but not primary, cilia."]
which sits awkwardly beside §5.5's primary-cilium phenotype in a different allele and different
cell types.

### 5.7 Mouse protamine transport (PMID:37766963)

Full text available. Proximity ligation and IP/MS place SPAG17 with PRM1 and PRM2, knockout
spermatids show a reduced nuclear/cytoplasmic protamine ratio, and — the load-bearing control —
the defect reproduces in mouse embryonic fibroblasts, which have no manchette:
[source: PMID:37766963 "Collectively, our results present compelling evidence that SPAG17 facilitates the transport of protamines from the cytoplasm to the nucleus."]
No GOA row covers this on either gene. Not proposed: see §7.

### 5.8 Fibrosis and TGF-beta (PMID:36116512)

Full text available. SPAG17 is down in systemic sclerosis skin, the mouse null develops
spontaneous skin fibrosis, and
[source: PMID:36116512 "Knockdown of SPAG17 in human and mouse fibroblasts and microvascular endothelial cells was accompanied by spontaneous myofibroblast transformation and markedly heightened sensitivity to profibrotic stimuli."]
Note the paper's wording is `was accompanied by`, not `triggers`: the knockdown experiments are
reported as association in that sentence, and `triggers` is Affinage's word, not the authors'. No GOA row covers this. Not proposed: see §7.

### 5.9 Human genetics — the human experimental evidence on the protein (PMID:28548327, PMID:39686771)

PMID:28548327 is abstract-only: a homozygous `c.G4343A, p.R1448Q` in consanguineous twins with
severe asthenozoospermia, with
[source: PMID:28548327 "Immunostaining and western blot assays showed that the R1448Q mutation may exert a negative effect on the steady-state of the SPAG17 protein."]
UniProt records the same variant as `VAR_085965` with `uncertain significance`.

PMID:39686771 (full text) is the decisive human paper and is **absent from GOA and from the
UniProt entry**. Four infertile men from two consanguineous Pakistani families, two homozygous
loss-of-function variants (`c.829+1G>T, p.Asp212_Glu276del`; `c.2120del, p.Leu707*`), MMAF
phenotype. It gives, for the first time, direct localisation of the **human** protein:
[source: PMID:39686771 "The results showed that the SPAG17 protein signals located along the spermatozoal flagella of a fertile control were absent in the spermatozoal flagella of P2 and P4 (Figure 2d)."]
the ultrastructural consequence,
[source: PMID:39686771 "Transmission electron microscopy of axoneme cross-sections from the patients showed incomplete C1a projection and a higher frequency of missing microtubule doublets 1 and 9 compared with those from fertile controls."]
the molecular consequence for the two other C1a/spring-layer components,
[source: PMID:39686771 "The rachis protein SPATA17 signals in the C1a projections were undetectable in the spermatozoal flagella of P2 and P4 (Figure 3c)."]
[source: PMID:39686771 "These results indicated that the SPAG17 variants in our affected patients led to the structural incompleteness of both the C1a projection and the spring layer in the flagellar axoneme."]
and a negative that bears directly on the IBA airway row,
[source: PMID:39686771 "However, no apparent ciliary-related symptoms or skeletal malformations were observed in the chest X-rays of any of the patients."]

How much weight that negative carries: not much. Four patients, chest X-ray only (no nasal nitric
oxide, no ciliary beat analysis, no high-resolution CT), against a mouse null that dies within
12 hours of birth with immotile tracheal cilia. It is recorded as a secondary observation and a
question, and no row is downgraded on it.

## 6. Comparator queries

Run against QuickGO, 2026-12-31, paginated at `limit=200` until the page count covered
`numberOfHits`, because a single page silently undercuts a distinct-symbol count. Corrected
2026-12-31: `goId=GO:nnnnnnn` with no `goUsage` parameter is **not** exact-term. It is QuickGO's
default, which is descendant-inclusive over the default relationship set — `is_a`, `part_of`,
`occurs_in` and `regulates` — and it is what produced the larger figures in this section. The
exact-term count needs `&goUsage=exact` passed explicitly. Both are given below: the default
figure first, because the cohort descriptions here were read off those result sets, then the
exact-term figure in brackets. The review quotes the exact-term figure for `GO:0036126` and
`GO:0030317`.

**Comparator gene set, enumerated** (reviewed human entries, resolved through EBI dbfetch; the
accession is what QuickGO was queried with):

| gene | accession | role |
|---|---|---|
| SPAG6 | O75602 | PF16 orthologue, spring layer on the C1 microtubule; SPAG17's partner |
| SPAG16 | Q8N0X2 | PF20 orthologue, C1-C2 bridge |
| HYDIN | Q4G0P3 | C2b projection |
| SPEF2 | Q9C093 | central-apparatus / flagellar protein, MMAF gene |
| CFAP54 | Q96N23 | C1d projection, MMAF gene |
| CFAP45 | Q9UL16 | central-apparatus-associated |
| SPATA17 | Q96L03 | C1a projection rachis — the closest same-role comparator |
| DNAH1 | Q9P2D7 | axonemal inner-arm dynein, MMAF gene with human IMP annotations |

CFAP221/PCDP1 (NCBI Gene 200373, aliases CILD55, FAP221, PCDP1) is the other C1a-associated
protein named in the mouse work, but no reviewed human UniProt entry for it could be resolved in
this environment (dbfetch has no `CF221_HUMAN`, and the proteins API returned TrEMBL entries
only), so it is not in the table.

**Molecular function.** SPAG6, SPAG16, HYDIN, SPEF2 and CFAP54 return **zero** molecular-function
annotations each. SPATA17 returns seven annotations in total, six of them molecular function and
all six bare `GO:0005515` protein binding by IPI from IntAct, over three references
(PMID:28514442, PMID:32814053 and PMID:33961781); the seventh is `GO:0005737` cytoplasm by IEA.
CFAP45 is the positive control that shows the query shape works: it returns four
molecular-function annotations, `GO:0016208` AMP binding by IDA from PMID:33139725 and
`GO:0005515` protein binding three times, over two references (PMID:32296183 from IntAct and
PMID:33139725 from GO_Central, the latter twice). So the absence is real and not a malformed query: no component of the
projection has an annotated molecular function of its own, SPATA17's six molecular-function rows
being bare protein binding. See §7 on what follows.

**GO:0005200 structural constituent of cytoskeleton** in human: 422 annotations over
181 distinct symbols (3 pages; 399 over 171 exact-term). The cohort is the polymer-forming proteins themselves — actins
and actin-related proteins, tubulins, keratins, lamins, neurofilaments, spectrins, desmin,
vimentin, plectin, dystrophin — plus a few adaptors (ADD1-3, EPB41*, TLN1/2, ANK1-3). Not one
axonemal projection or accessory protein is in it. The term names what the filament is made of,
not what is docked onto it.

**GO:0036126 sperm flagellum** in human: 948 annotations over 311 distinct symbols (5
pages; 332 over 197 exact-term, the figure the review quotes). Among the comparators it is carried by SPAG16 (IEA, Compara), HYDIN (IDA, PMID:31429579),
SPEF2 (IDA three times, PMID:31048344, PMID:31151990, PMID:31278745) and DNAH1 (IDA four times
plus IBA and IEA). Annotating a central-apparatus protein to this term from sperm
immunofluorescence is settled practice.

**GO:0030317 flagellated sperm motility** in human: 550 annotations over 257 distinct
symbols (3 pages; 384 over 208 exact-term, the figure the review quotes), including the CATSPER family, AKAP3/4, ARMC2, CCDC39, CCDC40 and many CFAPs.
None of SPAG6, SPAG16, HYDIN, SPEF2 or CFAP54 carries it — those genes carry assembly terms
instead (SPEF2 `GO:0007288` sperm axoneme assembly by IMP twice, CFAP54 `GO:0120316` sperm
flagellum assembly by IMP, SPAG16 `GO:0035082` axoneme assembly by IMP). But DNAH1, the
same-role comparator whose human evidence is also patient loss-of-function, carries
`GO:0030317` by IMP twice (PMID:24360805, SYSCILIA_CCNET; PMID:27798045, UniProt) as well as by
IBA. That is the convention this review follows.

**GO:0006606 protein import into nucleus** in human: 548 annotations (405 exact-term); the first page
of 200 gives 29 distinct symbols and they are the import machinery — IPO4/5/9/13, KPNA1-5,
KPNA7, KPNB1, TNPO1-3, RAN, NUTF2, SNUPN, RANBP6 — with HIKESHI as the one non-canonical carrier
and a handful of cargo-adaptors (APPL1/2, GCKR, STK3/4, ZPR1). See §7.

**The GO:0005576 cohort.** SPEF2 carries the identical `GO:0005576` IEA row from GO_REF:0000108,
inferred from its own `GO:0003351`. So the row on SPAG17 is one instance of a systematic
pipeline behaviour across the epithelial-cilium-movement cohort, not a one-off curator slip.
The repository precedent is `genes/human/DNAAF1` on main, which REMOVEs the same `GO:0005576`
row under the same GO_REF, there inferred from `GO:0060287`, with the same `PROPAGATION_BAD`
root cause and the same `COMPARTMENT_OR_COMPLEX_MISMATCH` / `ROLE_CONFLATION` failure modes.

## 7. Terms considered and not proposed

- **An MF term.** There is a real molecular function here — SPAG17 is the largest protein of the
  C1a projection, it is what the projection needs to assemble, and the projection modulates
  dynein activity — and GOA has nothing for it. `GO:0005200` structural constituent of
  cytoskeleton is nonetheless wrong by the corpus convention above: SPAG17 is not part of the
  microtubule polymer. `GO:0005198` structural molecule activity, which Affinage proposes, is
  the honest summary, and is used in `core_functions.molecular_function` by 275 other gene
  reviews in this repository (counted on 2026-12-31 with a YAML parser over the 374 review files
  whose text contains the identifier: 293 `core_functions` entries across 275 files name it as
  `molecular_function`, one names it as `contributes_to_molecular_function`; a plain line-based
  grep for the identifier returns 374 files and would overstate it). It is too unspecific to be
  worth asking GOA to add, and would be the first molecular-function annotation on any component
  of the projection other than SPATA17's bare protein binding. Recorded instead as a BIOLOGY /
  MF_DARK knowledge gap and as a question: how the C1a projection transduces to the dynein arms
  is a genuine unknown, not an uncurated fact.
- **`GO:0060271` cilium assembly** (for the primary-cilium phenotype, §5.5). Blocked outright:
  QuickGO's is_a/part_of ancestor closure for `GO:0044458` motile cilium assembly contains
  `GO:0060271`, so the gene already carries a descendant of it, and CLAUDE.md's bar on an
  ancestor of an existing term is flat. `GO:1905515` non-motile cilium assembly is a sibling of
  `GO:0044458` under `GO:0060271` and so is not structurally blocked, but the evidence does not
  carry it: the knockout cells still build cilia, they are shorter and fewer, the phenotype is
  mouse, PMID:32988999 concludes in the same gene that the `Pcdo` allele gives motile- but not
  primary-cilium phenotypes, and the human patients had no skeletal findings. Left as a question.
- **`GO:0006606` protein import into nucleus** (for the protamine work, §5.7). The participation
  test decides it. The entity that performs nuclear import is an importin, and the comparator
  cohort above is almost entirely import machinery. The paper's own verb is `facilitates`, and
  what the experiments establish is that protamines do not reach the nucleus without SPAG17 —
  necessity, which CLAUDE.md warns is indistinguishable from participation in a GAF row. The MEF
  assay is a good control against the defect being a downstream consequence of the broken
  manchette, and it is the reason this is a close call rather than an easy no. Left as a
  question and a suggested experiment.
- **`GO:0030512` negative regulation of transforming growth factor beta receptor signaling
  pathway** (for §5.8). Not proposed. Cilia are established TGF-beta signalling platforms, so a
  ciliary structural protein's knockout activating the pathway is exactly the shape of a distant
  consequence; no mechanism links SPAG17 to any pathway component; and the paper's own sentence
  is associative. CLAUDE.md puts a screen-hit-with-no-mechanism at MARK_AS_OVER_ANNOTATED for an
  existing row, which is well below the bar for a NEW one.
- **A human SPAG6 interaction.** Not asserted. The interaction is recorded on the mouse protein
  (IntAct, Q5S003-Q9JLI7) and the human entry's SUBUNIT block is `ECO:0000250`; the abstract of
  PMID:15827353 does not say which orthologue's fragment was used. Also, bare protein binding is
  not an informative MF under the repository's policy.

## 8. Ancestry facts used in the verdicts

All fetched from QuickGO `ontology/go/terms/GO%3Annnnnnn/ancestors?relations=is_a,part_of` on
2026-12-31, not asserted from the biology:

- `GO:1990716` axonemal central apparatus → ancestors include `GO:0005737` cytoplasm,
  `GO:0005856` cytoskeleton, `GO:0005929` cilium, `GO:0005930` axoneme, `GO:0097014` ciliary
  cytoplasm, `GO:0042995` cell projection. So it is a descendant of **both** cytoplasm and
  cytoskeleton.
- `GO:0002177` manchette → ancestors include `GO:0005856` cytoskeleton and `GO:0015630`
  microtubule cytoskeleton, but **not** `GO:0005737` cytoplasm.
- `GO:0001669` acrosomal vesicle and `GO:0005794` Golgi apparatus → both descendants of
  `GO:0005737` cytoplasm.
- `GO:0005856` cytoskeleton → **not** a descendant of cytoplasm (it sits under `GO:0005622`
  intracellular anatomical structure), which is why `projects/CYTOPLASM.md` excludes it.
- `GO:0003351` → ancestors include `GO:0003341` cilium movement **and `GO:0006858` extracellular
  transport**, which is the edge the GO_REF:0000108 inference walks to reach extracellular region.
- `GO:0030317` flagellated sperm motility → ancestors include `GO:0003341` cilium movement,
  `GO:0060294`, `GO:0060285`, `GO:0097722`. It shares `GO:0003341` with `GO:0003351` but neither
  term is an is_a/part_of ancestor or descendant of the other: they are siblings.
- `GO:0036126` sperm flagellum → ancestors `GO:0005929` cilium, `GO:0031514` motile cilium,
  `GO:0097729` 9+2 motile cilium, `GO:0042995`, `GO:0120025`. Neither it nor `GO:1990716` is an
  is_a/part_of ancestor or descendant of the other.
- `GO:1905198` manchette assembly and `GO:1990953` intramanchette transport → both have
  `GO:0007283` spermatogenesis among their is_a/part_of ancestors. That is why `GO:0007283` is
  accepted as a row but deliberately left out of `core_functions`, where a parent may not stand
  beside its own descendants.
- `GO:1904158` axonemal central apparatus assembly and `GO:0044458` motile cilium assembly → both
  descendants of `GO:0060271` cilium assembly, neither an ancestor of the other.

None of the 13 GOA terms is obsolete, and neither is either proposed term, nor any of
`GO:0005198`, `GO:0005200`, `GO:0060271`, `GO:1905515` and `GO:0006606`, the five terms weighed
and declined in §7. All fifteen were checked individually against QuickGO's `isObsolete` field on
2026-12-31, not against `cache/go/terms.csv`, which this repository's own channel notes record as
stale in this checkout.

## 9. Verdict summary

| term | rows | action | one-line reason |
|---|---|---|---|
| GO:1990716 axonemal central apparatus | IBA, IEA | ACCEPT | core location; human TEM and mouse IDA both reach it |
| GO:1904158 axonemal central apparatus assembly | IBA | ACCEPT | core process; alga, mouse and human all show the C1a projection fails without it |
| GO:0003351 epithelial cilium movement in extracellular fluid movement | IBA | ACCEPT | mouse immotile tracheal cilia; human airway negative is weak |
| GO:0044458 motile cilium assembly | IEA, ISS | ACCEPT | mouse IMP on sperm flagellum development; human MMAF morphology agrees |
| GO:0002177 manchette | IEA, ISS | ACCEPT | mouse IDA with a microtubule marker, steps 8-14 |
| GO:1905198 manchette assembly | IEA, ISS | ACCEPT | mouse knockout manchettes are elongated, disorganised or absent |
| GO:1990953 intramanchette transport | IEA, ISS | ACCEPT | two cargoes mislocalise in the knockout; the gene's step is unknown |
| GO:0007283 spermatogenesis | IEA, ISS | ACCEPT | mouse arrest at the spermatid stage, human infertility; kept out of core_functions only because its descendants are there |
| GO:0001669 acrosomal vesicle | IEA, ISS | KEEP_AS_NON_CORE | real (two lines, PSA is an acrosome marker) but peripheral |
| GO:0005794 Golgi apparatus | IEA, ISS, ISS | MARK_AS_OVER_ANNOTATED | the only line is PSA lectin, which ORGANELLES.md rule 8 does not accept as a Golgi line |
| GO:0005737 cytoplasm | IEA, ISS | TOO_GENERAL | three asserted descendants, located_in; propagated rows cannot MODIFY |
| GO:0005856 cytoskeleton | IEA | TOO_GENERAL | which cytoskeleton? the axonemal central apparatus and the manchette are both asserted below it |
| GO:0005576 extracellular region | IEA | REMOVE | the inter-ontology inference confuses where the fluid moves with where the protein sits |
| GO:0036126 sperm flagellum | — | NEW (IDA) | human sperm immunofluorescence, PMID:39686771 |
| GO:0030317 flagellated sperm motility | — | NEW (IMP) | human loss-of-function in four patients across two families |

## 10. Open questions carried into the review file

Recorded as `suggested_questions` / `suggested_experiments`: the missing molecular function and
whether GO should have a central-pair-projection structural term; whether the human airway is
really spared; the human entry's missing isoforms; whether the protamine role is participation;
whether primary-cilium involvement is real; and the fact that four of the ten papers Affinage
cites (PMID:26017218, PMID:36116512, PMID:37766963, PMID:39686771) support claims that GOA does
not carry on either the human or the mouse gene, which is a curation gap rather than a knowledge
gap and so belongs here and in the questions, not in `knowledge_gaps`.
