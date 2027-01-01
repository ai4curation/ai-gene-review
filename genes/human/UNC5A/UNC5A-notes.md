# UNC5A (netrin receptor UNC5A; UniProt Q6ZN44) — review notes

## Sources used

- `UNC5A-goa.tsv`: **20 rows, no experimental evidence code at all**. Counted from the file
  (`tail -n +2 UNC5A-goa.tsv | cut -f9 | sort | uniq -c`, 2027-01-01): 3 IBA
  (GO_REF:0000033, GO_Central/PAINT), 7 IEA (4 InterPro2GO GO_REF:0000002 + 3 UniProt
  SubCell GO_REF:0000044), 7 ISS (GO_REF:0000024, UniProt, **every one from rat Unc5a
  UniProtKB:O08721**) and 3 Reactome TAS. Eleven distinct GO terms; `GO:0005886` plasma
  membrane is on 7 of the 20 rows (1 IBA, 1 IEA, 2 ISS, 3 TAS).
- `UNC5A-uniprot.txt` (entry version 193, 04-NOV-2026; SQ line: 842 AA, 92932 MW).
  Essentially every functional, subunit, location, domain and PTM statement is
  `ECO:0000250` transferred from **rat** Unc5a (O08721) or **mouse** Unc5a (Q8K1S4). The file
  holds exactly three `ECO:0000269` tags (`grep -c ECO:0000269 UNC5A-uniprot.txt` gives 3):
  the FLRT2 clause of SUBUNIT, from PMID:25374360; INDUCTION by p53 (mis-referenced, see
  Defects); and down-regulation in cancer, from PMID:12655055. The Asn-218 glycosylation and
  the disulfide bonds from the same structural paper are `ECO:0007744|PDB:4V2A`, and the
  signal peptide and transmembrane helix are `ECO:0000255`.
- `UNC5A-deep-research-affinage.md` (14 PMIDs; audited below — accurate on this gene).
- Reactome cache: `reactome/R-HSA-373713.md` and `reactome/R-HSA-373751.md` read and quoted.
  `reactome/R-HSA-593685.md` is **not cached** and reactome.org is blocked here, so nothing
  is quoted for that row.
- Literature and database queries: Europe PMC / PubMed caching via `just fetch-pmid`;
  QuickGO for every ancestry closure, every donor annotation set and every comparator;
  EBI proteins API and EBI dbfetch for accessions; NCBI eutils (db=gene) for the MGI and
  RGD seed ids. PANTHER (`data.pantherdb.org`), `rest.uniprot.org`,
  `current.geneontology.org` and reactome.org are blocked, so there is **no**
  `UNC5A-phylo.yaml` extract; no IBA row is overruled here, so none is needed.
- No family review exists for this gene's PANTHER family: `interpro/panther/PTHR12582/`
  does not exist in this checkout, so there is no `-paint.tsv`, no `-entries.csv` and no
  family/gene cross-check to run.

## Identity checks

- The Affinage record's `uniprot_accession` field names the same accession as this folder's
  UniProt entry, and its narrative is about UNC5A/UNC5H1 throughout — the provider record is
  about the right gene. (Value not quoted: it is YAML front matter.)
- UniProt: `DR   PANTHER; PTHR12582; NETRIN RECEPTOR UNC5; 1.` and
  `DR   PANTHER; PTHR12582:SF4; NETRIN RECEPTOR UNC5A; 1.`
- Seed ids in the WITH/FROM columns, each resolved at its source, never guessed:
  - `UniProtKB:O08721` = **rat** Unc5a (EBI proteins API: Rattus norvegicus, netrin
    receptor UNC5A). **Not mouse** — every ISS row on this entry is a rat transfer.
  - `UniProtKB:Q8K1S4` = mouse Unc5a (EBI proteins API). Cited by UniProt for FLRT3 and
    C-mannosylation, and it is `MGI:MGI:894682`.
  - `UniProtKB:O95185` = human UNC5C, `UniProtKB:Q6UXZ4` = human UNC5D,
    `UniProtKB:Q8IZJ1` = human UNC5B (EBI proteins API).
  - `MGI:MGI:894682` Unc5a, `MGI:MGI:894703` Unc5b, `MGI:MGI:1095412` Unc5c,
    `MGI:MGI:2389364` Unc5d (NCBI eutils esearch+esummary on db=gene).
  - `RGD:621755` Unc5a, `RGD:621756` Unc5b, `RGD:1309245` Unc5d (same method).
  - `WB:WBGene00006745` is the *C. elegans* seed in the netrin-receptor-activity node;
    rest.wormbase.org is blocked here and QuickGO rejects the bare WB id in a
    geneProductId query, so its symbol was **not** resolved and is not asserted.

## Summary of biology

UNC5A is a single-pass type I transmembrane receptor of the unc-5 family, 842 residues,
with a signal peptide (1-25), an extracellular region (26-306) built from two Ig-like
domains and one thrombospondin type-1 repeat, one transmembrane helix (307-327) and a large
cytoplasmic region (328-842) containing a ZU5 domain (441-584), a UPA region and a
C-terminal death domain (761-841). It binds netrin-1 through its Ig domains and mediates
the repulsive arm of netrin signalling, alone or with DCC. It is also a dependence
receptor: unbound by netrin it is cleaved by caspase-3 at the juxtamembrane site (340-341)
and the released cytoplasmic region drives apoptosis through the ZU5-bound MAGE protein
MAGED1/NRAGE. Surface availability is controlled by a PICK1/PKC-dependent removal from the
growth cone. The extracellular Ig1 region is also engaged in trans by the FLRT leucine-rich
repeat proteins, a netrin-independent repulsive cue. The gene is a direct p53 target and is
down-regulated in several epithelial cancers. HPA records the entry as tissue enriched
(brain).

Almost all mechanism is from rodent proteins or from the family as a whole. The human
protein itself has been crystallised (PDB 4V2A, Ig1-Ig2-TSP ectodomain), assayed by surface
plasmon resonance against FLRT LRR domains, and shown to induce caspase-3-dependent
apoptosis when expressed in human tumour lines.

## Key papers

- **PMID:9126742** (Leonardo 1997, *Nature*; abstract only). The founding netrin-receptor
  paper: [source: PMID:9126742 "We provide evidence that these two UNC-5 homologues, as well as the rcm gene product, are netrin-binding proteins"]. RGD curated it onto **rat** Unc5a as
  `GO:0005042` IDA and `GO:0007411` IDA (QuickGO, 2027-01-01). The abstract does not state
  the species of the binding assay, so none is asserted here beyond what RGD's row says.
  This is the experimental floor under the human `GO:0005042` IBA row.
- **PMID:18479186** (Powell 2008, *PLoS Biol*; **full text cached**). Mouse. The seed behind
  the human `GO:0033564` IBA. Results: [source: PMID:18479186 "These results suggest that Unc5A/C receptors are required for the repulsion of DTC axons away from the rostral Netrin-1–rich domain of the VTel but do not play any role in the attraction of DTR axons towards the same region."]
  The topography is along the rostro-caudal axis, which is what `GO:0033564` names. Important
  caveat, also from the Results: the blockade used one antibody that the authors themselves
  show cross-reacts — [source: PMID:18479186 "Our results show that anti-rat Unc5H1 binds to mouse Unc5A and Unc5C, but not Unc5B, and that its relative affinity for Unc5C when standardized to anti-myc immunoreactivity is about a third of its affinity for Unc5A (Figure S12)."]
  So the loss-of-function step cannot separate Unc5A from Unc5C; the Unc5A attribution rests
  on that plus the in-situ expression data, and the authors assert it in their own figure
  title. MGI curated the row as IMP `acts_upstream_of_or_within` (twice, both dated
  20130129 — a duplicate at MGI, not on this gene).
- **PMID:19755150** (Picard 2009, *Cell Signal*; abstract only). Source of five of the seven
  ISS rows. [source: PMID:19755150 "We found that UNC5a induced neurite outgrowth in N1E-115 neuroblastoma cells in a netrin-1- and Rac1-dependent manner"]
  UniProt curated it onto rat Unc5a as `GO:0031175` IMP, `GO:0038007` IMP, `GO:0005886` IDA,
  `GO:0032589` IMP and `GO:0032809` IMP (QuickGO, 2027-01-01). The cached abstract reports
  neurite outgrowth and FRET imaging of Rac1/RhoA; it does not report any sub-membrane
  localisation experiment, so the two sub-plasma-membrane CC rows rest on full text not
  available here, and they carry IMP, an unusual code for a location.
- **PMID:18582460** (Maisse 2008, *Exp Cell Res*; abstract only). Source of the membrane-raft
  rows. [source: PMID:18582460 "We show here that UNC5H receptors are localized to cholesterol-and sphingolipid-enriched membrane domains called lipid rafts"]
  (the run-together "cholesterol-and" is in the source). The raft claim is made for the
  UNC5H receptors as a set; the mechanistic follow-up (raft residency and palmitoylation
  required for killing, and for the DAPk interaction) is on UNC5H2. UniProt curated it onto
  rat Unc5a as `GO:0045121` EXP.
- **PMID:25374360** (Seiradake 2014, *Neuron*; **full text cached**). The only structural and
  biophysical work on the human protein. Results:
  [source: PMID:25374360 "The crystallized construct corresponds to the complete human Unc5A isoform 1 ectodomain"]
  and [source: PMID:25374360 "We performed surface plasmon resonance (SPR) measurements using purified ectodomains of Unc5A, Unc5B, and Unc5D (Unc5Aecto, Unc5Becto, Unc5Decto) and the LRR domains of their ligands FLRT2 and FLRT3 (FLRT2LRR, FLRT3LRR)."]
  The individual UNC5A dissociation constant sits in Table S1, which is not in our cached
  copy, so no affinity is stated here. A structural observation specific to this paralogue:
  [source: PMID:25374360 "All human Unc5A isoforms and mouse Unc5A isoform 2 lack the first of the two TSP domains that are present in other Unc5 homologs"]
  — consistent with the entry's single `DOMAIN 242..294 TSP type-1`. The FLRT2 and FLRT3 LRR
  domains that were crystallised are stated to be mouse; the cached text does not state the
  species of the FLRT constructs used in the SPR.
- **PMID:26633812** (Visser 2015, *eLife*; **full text cached**). Mouse retinal cDNA clones.
  [source: PMID:26633812 "Using the cell aggregation assay, we tested every combination of FLRTs and Unc5s and found that all pairs interact between opposing cells as evidenced by cell aggregation (Figure 2D)."]
  Also a clean negative for this paralogue: Unc5A stripes elicited no attraction or repulsion
  from retinal neurons, unlike Unc5C and Unc5D.
- **PMID:12598531** (Williams 2003, *J Biol Chem*; abstract only).
  [source: PMID:12598531 "We mapped the NRAGE binding domain of UNC5H1 to its ZU-5 domain"]
  and [source: PMID:12598531 "Together, these results demonstrate a mechanism for UNC5H1-mediated apoptosis that requires an interaction with the MAGE protein NRAGE"].
  The assays are in PC12 cells; the abstract does not state the species of the UNC5H1
  construct. UniProt curated this paper onto rat Unc5a (`GO:0005886` EXP), so the curated
  source reads it as the rat protein.
- **PMID:14672991** (Williams 2003, *J Neurosci*; abstract only).
  [source: PMID:14672991 "immunohistochemistry shows that UNC5H1, PICK1, and PKC are all present in growth cones"]
  and [source: PMID:14672991 "PKC activation induces the formation of UNC5H1/PICK1/PKC complexes and leads to the specific removal of UNC5H1, but not DCC, from the surface of neurons and growth cones"].
  This is the evidence that the receptor pool that matters sits on the growth cone surface,
  and the basis of the UniProt note about PRKCABP regulating surface expression.
- **PMID:16829956** (Williams 2006, *Nat Neurosci*; abstract only). The only in vivo
  loss-of-function study of this gene in any species:
  [source: PMID:16829956 "we generated Unc5a (formerly Unc5h1) knockout mice and found that this deletion decreased apoptosis and increased the number of neurons in the spinal cord"],
  with the ligand control [source: PMID:16829956 "loss of netrin-1 (Ntn1) did not affect the amount of apoptosis"].
  **This paper is cited by zero GOA annotations on any gene** (QuickGO annotation search by
  reference, 2027-01-01, 0 hits) — a curation gap, not a knowledge gap.
- **PMID:20372800** (Miyamoto 2010, *Int J Oncol*; abstract only). Human UNC5A as a p53
  target: [source: PMID:20372800 "Chromatin immunoprecipitation (ChIP) revealed that p53 binds to a sequence in the promoter region of the UNC5A gene"]
  and [source: PMID:20372800 "UNC5A dramatically induced apoptosis through the activation of caspase-3 in various cancer cell lines"].
  Human gene, human cell lines, but gain-of-function throughout.
- **PMID:12655055** (Thiebault 2003, *PNAS*; **full text cached**). Human UNC5A in cancer:
  [source: PMID:12655055 "We show here that the expression of the human UNC5A, UNC5B, or UNC5C is down-regulated in multiple cancers"].
  The array behind it used a probe recognising all three transcripts, so the down-regulation
  is not UNC5A-resolved in that figure. The functional Results are family-level, with UNC5H1
  among the transfected constructs, and they turn on the ligand:
  [source: PMID:12655055 "Interestingly, when netrin-1 was added, both growth in soft agar and invasion were restored"].
- **PMID:12598906** (Tanikawa 2003, *Nat Cell Biol*; abstract only). **This paper is about
  UNC5B, not UNC5A**: [source: PMID:12598906 "designated p53RDL1 (p53-regulated receptor for death and life; also termed UNC5B)"]. See Defects.
- **PMID:37829513** (Zang 2023, *Front Mol Neurosci*; **full text cached**). The UNC5A-specific
  result is a co-immunoprecipitation only:
  [source: PMID:37829513 "co-transfecting UNC5A-myc or UNC5C-myc with Stx1A-EGFP revealed that Stx1 also co-associates with UNC5A and UNC5C receptors"].
  The macropinocytosis and chemorepulsion work is in mouse cerebellar granule cells and does
  not separate the paralogues. Too thin for a row here; recorded as a lead.

## How each GOA row is grounded

QuickGO for the rat donor `UniProtKB:O08721` (22 annotations on that gene product in all, not
a term-filtered count, 2027-01-01) shows that **the donor itself carries every term the seven ISS rows
transfer**, each with its own experimental row:

| human ISS row | rat donor row | rat source |
|---|---|---|
| GO:0005886 (×2, dated 20240110 and 20150909) | EXP and IDA | PMID:12598531, PMID:19755150 |
| GO:0045121 | EXP | PMID:18582460 |
| GO:0031175 | IMP | PMID:19755150 |
| GO:0032589 | IMP | PMID:19755150 |
| GO:0032809 | IMP | PMID:19755150 |
| GO:0038007 | IMP | PMID:19755150 |

Five of the seven human ISS rows are dated 20150909 (counted in the gene's own GOA file:
`awk -F'\t' '$9=="ISS" && $16=="20150909"' UNC5A-goa.tsv | wc -l` gives 5), and each matches a
rat row from PMID:19755150 carrying the same date. So
ISO (ECO:0000266) would also fit each of these rows; they are left as ISS because that is
what UniProt asserted and because the inference is a curator's reading of the donor's
experimental data. The two plasma-membrane ISS rows differ only in their date column and
correspond to two separate donor annotations, so they are one transfer per donor
annotation, not a curator slip; this review collapses them into one row and files the pair
as a SUSPECTED duplicate with `requested_change: CHECK`, not a deletion request.

IBA rows (GO_REF:0000033):
- `GO:0005042` netrin receptor activity, node `PANTHER:PTN000971453`, seeds mouse Unc5c,
  rat Unc5a, rat Unc5b and *C. elegans* unc-5. Rat Unc5a's own IDA from PMID:9126742 is in
  that seed set, so the node has direct experimental grounding in this gene's one-to-one
  rat orthologue.
- `GO:0005886` plasma membrane, same node, ten WITH/FROM ids of which nine are seeds and one
  is the node itself; the nine span mouse Unc5a-d, rat Unc5a and
  Unc5d, and human UNC5B, UNC5C and UNC5D. Human UNC5A is not itself a seed.
- `GO:0033564` anterior/posterior axon guidance, node `PANTHER:PTN002650035`, single seed
  mouse Unc5a (`MGI:MGI:894682`), whose IMP comes from PMID:18479186. A single-seed node is
  not weak: the seed is the one-to-one mouse orthologue of this gene.

IEA rows. The InterPro2GO lines that produced the four GO_REF:0000002 rows are in this
checkout at `rules/arba/_interpro2go.txt` (version date 2025/09/01): IPR037936 maps to
`GO:0005042`, `GO:0038007` and `GO:0016020`, and IPR000488 (Death domain) maps to
`GO:0007165` and to `GO:0005515` (the latter is not in this gene's GOA). The three
GO_REF:0000044 rows are mappings of the entry's own SUBCELLULAR LOCATION lines
(SL-0039 cell membrane, SL-0518 neuron projection, SL-0370 membrane raft), all of which are
`ECO:0000250|UniProtKB:O08721` in the record — that is, rat transfers one step further back.

## Ancestry facts used in the verdicts

All fetched from QuickGO
(`ontology/go/terms/GO%3Annnnnnn/ancestors?relations=is_a,part_of`), 2027-01-01. OLS was
not used for ancestry.

- `GO:0032589` neuron projection membrane — ancestors include `GO:0005886`, `GO:0016020`
  and `GO:0043005`. So it is a descendant of three terms this gene also carries.
- `GO:0032809` neuronal cell body membrane — ancestors include `GO:0005886` and `GO:0016020`.
- `GO:0045121` membrane raft — ancestors are `GO:0016020` and `GO:0098857` only, under the
  `GO:0005575` and `GO:0110165` roots. It is
  **not** a descendant of `GO:0005886`, so it is not redundant with the plasma-membrane rows.
- `GO:0033564` — ancestors include `GO:0007411` and `GO:0031175`, so it is a descendant of
  the `GO:0031175` row on this gene.
- `GO:0038007` — ancestors include `GO:0007165`.
- `GO:0005042` — ancestors include `GO:0038007`, `GO:0007165` and `GO:0007166`; the MF term
  is `part_of` the netrin pathway term. This is why `GO:0007165` has two asserted
  descendants on this gene, not one.
- `GO:0097192` extrinsic apoptotic signaling pathway in absence of ligand — ancestors
  include `GO:0007165`, a term this gene already carries. Under the flat redundancy bar in
  CLAUDE.md this term cannot be proposed here, which is why the apoptosis row uses the
  regulation branch instead (see below).
- `GO:0043525` positive regulation of neuron apoptotic process — ancestors are `GO:0008150`,
  `GO:0042981`, `GO:0043065`, `GO:0043067`, `GO:0043068`, `GO:0043523`, `GO:0048518`,
  `GO:0048522`, `GO:0050789`, `GO:0050794`, `GO:0065007`. None is on this gene. Note that
  `GO:0051402` neuron apoptotic process is **not** in the is_a/part_of closure; it is
  reached only through `regulates`.
- `GO:0050839` cell adhesion molecule binding — ancestors are `GO:0003674`, `GO:0005488` and
  `GO:0005515`. None is on this gene (UNC5A carries no protein-binding row).
- Neither proposed term is an is_a/part_of ancestor or descendant of the other, nor of any
  term in this gene's GOA. Checked by fetching both closures, not inferred.
- Both proposed terms return 0 annotations on `UniProtKB:Q6ZN44` in QuickGO with
  `goUsage=descendants&goUsageRelationships=is_a,part_of`, so neither the term nor any
  is_a/part_of descendant is already on the gene under any evidence code.
- None of the eleven GOA terms, and neither proposed term, is obsolete (QuickGO
  `ontology/go/terms/...`, 2027-01-01). `cache/go/terms.csv` was not used: it is stale in
  this checkout.

## Comparator check for the two proposed rows

Run by term id against QuickGO, not by filtering a term-name field, and confirmed able to
return a positive before any negative was trusted.

Apoptosis, among netrin dependence receptors in the same role:
- human DCC `UniProtKB:P43146` carries `GO:0006915` apoptotic process (TAS, PMID:9796814,
  PINC) — the query returns positives for this cohort.
- human UNC5B `UniProtKB:Q8IZJ1` carries `GO:0043524` negative regulation of neuron
  apoptotic process and `GO:2001240` negative regulation of extrinsic apoptotic signaling
  pathway in absence of ligand, both IMP from PMID:18469807 — so the regulation-of-neuron-
  apoptosis branch is in active use on this very family, in the opposite direction, in that
  paper's context.
- human UNC5C `UniProtKB:O95185` and human UNC5D `UniProtKB:Q6UXZ4` carry no apoptosis term;
  nor do rat Unc5a or mouse Unc5a. The numbers beside each of these in the review are the
  total annotation count QuickGO returns for that gene product with no term filter (UNC5C 37,
  UNC5D 12, rat Unc5a 22, mouse Unc5a 31), not a count for any one term; every row of each
  set was read, which is how the absence was established.

So the absence on UNC5A is not a family-wide convention: two same-role comparators carry
apoptosis terms. Combined with PMID:16829956 having never been curated anywhere, this reads
as a gap.

FLRT binding:
- human UNC5D carries `GO:0098609` cell-cell adhesion (IDA) and human UNC5B carries
  `GO:0005515` with `UniProtKB:Q9NZU0` (human FLRT3, EBI proteins API), both from
  PMID:26235030 (QuickGO annotation search by reference, 17 hits, 2027-01-01). Human FLRT3
  and ADGRL3 also pick up `GO:0098609` from the same paper.
- So the FLRT-Unc5 interaction is curated for this family, and human UNC5A — the paralogue
  whose ectodomain was actually crystallised and SPR-tested against FLRT LRR domains — has
  nothing. `GO:0005515` is not an option here (the repo's protein-binding policy), so
  `GO:0050839` is the informative term for the same claim. Human FLRT2 is `UniProtKB:O43155`
  (EBI dbfetch, uniprotxml for FLRT2_HUMAN).

## Defects found

1. **UniProt, wrong reference on the INDUCTION line (filed, CONFIRMED).** Q6ZN44's
   `CC -!- INDUCTION: By p53/TP53. {ECO:0000269|PubMed:12598906}` is keyed to a paper whose
   own abstract defines its subject as another protein:
   [source: PMID:12598906 "designated p53RDL1 (p53-regulated receptor for death and life; also termed UNC5B)"].
   The same PMID is also on the human UNC5B entry Q8IZJ1, where it belongs (EBI proteins
   API reference list for both accessions, 2027-01-01). The statement itself is true of
   UNC5A, so this is a reference fault, not a statement fault; the candidate replacement,
   named as a candidate, is PMID:20372800, which is the paper that establishes it for this
   gene and which Q6ZN44 does not cite.
2. **Duplicated ISS plasma-membrane row (filed, SUSPECTED, CHECK).** Two rows identical
   except for their date (20240110, 20150909). Probably one transfer per donor annotation;
   no deletion requested.
3. **Not filed, recorded here only.** The rat donor's `GO:0032589` and `GO:0032809` rows
   carry **IMP** on cellular-component terms, from a paper whose cached abstract reports no
   sub-membrane localisation assay. That is a defect in the donor's rows, not in this gene's,
   and the full text that would settle it is not available here, so it is a question for
   UniProt rather than a correction request. `projects/IEP.md` covers the IEP-on-CC cohort,
   which is a different code and a different mechanism, so it does not apply.

## Curation gaps (not knowledge gaps)

- PMID:16829956, the *Unc5a* knockout, is uncurated in GOA for every gene. Curating it on
  mouse Unc5a would propagate to this entry and make the proposed `GO:0043525` row an ISO.
- PMID:20372800 is not cited by the human UNC5A UniProt entry at all, although it is the
  paper behind the INDUCTION statement.
- Neither rat Unc5a nor mouse Unc5a carries any apoptosis term, despite being the orthologues
  through which the dependence-receptor literature reaches this entry.
- PMID:25374360 gives human UNC5A a curated UniProt interaction but no GO annotation.

## Open questions

- Should the two `GO:0005042` rows be refined to `GO:0005043` netrin receptor activity
  involved in chemorepulsion? The family is canonically repulsive, but neither row's own
  evidence reaches the chemorepulsion half: the IBA's seed evidence is netrin *binding*
  (PMID:9126742) and the IEA stops at the IPR037936 signature. Left at `GO:0005042`.
- Does PMID:18582460 assay a human or a rodent UNC5H1? If human, there is direct human
  evidence for the membrane-raft location that is currently only reachable by transfer.
- Can the Unc5A contribution to thalamocortical repulsion in PMID:18479186 be separated
  from Unc5C, given that the blocking antibody binds both?
