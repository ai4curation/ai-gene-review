# SLC39A3 (ZIP3, Q9BRY0) — research notes

Working notes for the GO annotation review of human SLC39A3. Dates of database queries are
given where a number or an ancestry fact depends on them. Counts in this file were produced by
the commands named beside them, not from memory.

## 1. What the entry is

- UniProtKB Q9BRY0, `S39A3_HUMAN`, reviewed, 314 residues, 33601 Da, sequence version 2, entry
  version 171 (read from the SQ and DT lines of `SLC39A3-uniprot.txt`, not from a paper).
- ZIP (Zrt- and Irt-like protein) family, SLC39 / TC 2.A.5
  [source: file:human/SLC39A3/SLC39A3-uniprot.txt "SIMILARITY: Belongs to the ZIP transporter (TC 2.A.5) family."].
  Signatures: Pfam PF02535 Zip, InterPro IPR003689, PANTHER PTHR11040 (subfamily SF221).
  `interpro/panther/panther.obo` gives PTHR11040 the name `ZINC/IRON TRANSPORTER` (read by
  `grep -A1 "^id: PANTHER:PTHR11040$" interpro/panther/panther.obo`, printing the field alone).
- Eight predicted TRANSMEM helices, all `ECO:0000255`; first residue extracellular, C-terminus
  extracellular; no signal peptide, no cleavable targeting sequence. The eight-helix topology
  agrees with the mouse literature
  [source: PMID:15964816 "ZIP3 (SLC39A3) gene encodes an eight-transmembrane-domain protein that has been conserved in mammals and can function to transport zinc."].
- Two isoforms. Isoform 2 replaces 71-105 (VSP_029920) and removes 106-314 (VSP_029921), i.e.
  it keeps only the first two of the eight transmembrane helices (TRANSMEM 4-24 and 43-63) and
  loses the other six, including the fourth helix that carries the family's metal-binding
  signature. Coordinates compared against the entry's own TRANSMEM features, as the batch-8
  lesson requires. No GOA row on this entry carries an `isoform:` qualifier, so no row is
  isoform-restricted and the review makes no isoform claim.
- Phosphoserine at 125 (`ECO:0007744`, two phosphoproteomics papers) and at 129
  (`ECO:0000250|UniProtKB:Q5U1X7`). Both sit in the long cytoplasmic loop 107-169. No
  functional consequence is reported for either.
- The entry's FUNCTION, CATALYTIC ACTIVITY and SUBCELLULAR LOCATION comments are *all*
  `ECO:0000250|UniProtKB:Q99K24`, i.e. by similarity from mouse Slc39a3. Nothing in the human
  record is curated from a human experiment. This is the single most important fact about the
  entry and it explains why GOA has no experimental row.
- HPA cross-reference: `Tissue enhanced (testis)`. Bgee: expressed in left testis and 143 other
  cell types or tissues. In mouse, the transcript is
  [source: PMID:15964816 "particularly abundant in the testes and less so in the brain and ovaries"],
  so the human testis bias mirrors the mouse pattern rather than contradicting the brain work.
  Treated as secondary context throughout, not as an argument against any row.

## 2. GOA as it stands (2026-12 snapshot in `SLC39A3-goa.tsv`)

21 rows (`tail -n +2 SLC39A3-goa.tsv | wc -l`). QuickGO returned the same 21 for
`UniProtKB:Q9BRY0` on 2027-01-01 with the same per-term distribution, so the file is current.

By evidence code (`cut -f9 | sort | uniq -c`): IEA 9, ISS 6, IBA 3, TAS 3. **No experimental
row of any kind, and no ND row.**

By reference (`grep -c`): GO_REF:0000024 (UniProt ISS) 6, GO_REF:0000002 (InterPro2GO) 4,
GO_REF:0000033 (PANTHER IBA) 3, GO_REF:0000120 (UniProt combined automatic) 3,
GO_REF:0000107 (Ensembl Compara) 2, Reactome 3 (R-HSA-442422 twice, R-HSA-442380 once).
6+4+3+3+2+3 = 21.

By term (`cut -f5 | sort | uniq -c`): GO:0005886 5, GO:0005385 4, GO:0071577 3, GO:0016324 2,
GO:0098686 2, and one each of GO:0046873, GO:0030001, GO:0055085, GO:0071578, GO:0016020.
5+4+3+2+2+1+1+1+1+1 = 21.

No byte-identical duplicate rows (`tail -n +2 ... | sort | uniq -d | wc -l` returns 0), so no
DUPLICATE_ASSERTION defect is filed.

### Ancestry (QuickGO, `relations=is_a,part_of`, fetched 2027-01-01)

QuickGO, not OLS, per the standing instruction. None of the ten terms is obsolete.

- `GO:0046873` is an ancestor of `GO:0005385`.
- `GO:0055085` and `GO:0030001` are ancestors of `GO:0071577`, which is itself an ancestor of
  `GO:0071578`.
- `GO:0016020` is an ancestor of `GO:0005886`, which is an ancestor of `GO:0016324`.
- `GO:0098686` is **not** under `GO:0005886`: its is_a/part_of closure is
  GO:0005575, GO:0030054, GO:0045202, GO:0098984, GO:0110165. It sits under neuron-to-neuron
  synapse, beside (not beneath) the membrane terms. Checked explicitly because batch 6 shipped
  a false parentage claim about this exact term.

### IBA seeds, resolved rather than assumed

PANTHER node `PTN000113377` for all three IBA rows. Seeds, each looked up at its own source
(NCBI eutils for MGI, FB and ZFIN ids; the EBI proteins API or dbfetch for UniProt accessions):

| Seed | Identity |
|---|---|
| MGI:MGI:1353474 | mouse *Slc39a1* |
| MGI:MGI:2147269 | mouse *Slc39a3* — the gene's own orthologue |
| MGI:MGI:2684326 | mouse *Slc39a2* |
| UniProtKB:Q9NY26 | human SLC39A1 / ZIP1, 324 aa |
| UniProtKB:Q9NP94 | human SLC39A2 / ZIP2 (via dbfetch uniprotxml; the proteins API returned no record) |
| FB:FBgn0033096 | *Drosophila* Zip42C.1 |
| FB:FBgn0033097 | *Drosophila* Zip42C.2 |
| FB:FBgn0038312 | *Drosophila* Zip88E |
| FB:FBgn0038412 | *Drosophila* Zip89B |
| ZFIN:ZDB-GENE-030131-9917 | zebrafish *slc39a1* |

The `GO:0005385` row carries 8 WITH/FROM items, the `GO:0005886` row 10 and the
`GO:0071578` row 3, each count including the `PANTHER:PTN000113377` node, which the table
above does not list; as seed counts those are 7, 9 and 2 (for `GO:0071578`, the two
*Zip42C* genes). Mouse *Slc39a3* appearing among the seeds of its own
human orthologue's IBA is the expected, non-circular pattern CLAUDE.md describes: it marks
experimental grounding on the clade the assertion was placed for.

`data.pantherdb.org` is blocked here, `interpro/panther/PTHR11040/` holds only
`PTHR11040-entries.csv` and `PTHR11040-metadata.yaml` (no `-paint.tsv`, no `-review.yaml`), and
`just phylo` cannot run, so the tree itself was never inspected. No IBA row is overruled in this
review, so no `GENE-phylo.yaml` quote is required. `PTHR11040-metadata.yaml` carries
`is_llm: true` and `is_reviewed_llm: false`, and `PTHR11040-entries.csv` is a representative
subset, not a PAINT extract; neither is cited as evidence. No family review exists for
PTHR11040, so there is no FAMILY_GENE_DISAGREEMENT risk and nothing to agree or disagree with.

### Mouse donor Q99K24, row by row (QuickGO, 2027-01-01, assignedBy read off the field)

Every ISS row and both Ensembl IEA rows transfer from mouse Slc39a3 (Q99K24, `S39A3_MOUSE`,
317 aa, MGI:MGI:2147269). The donor carries **every** term the transfers assert, each under an
experimental code:

| Term | Donor evidence | Reference | assignedBy |
|---|---|---|---|
| GO:0005385 | IDA | PMID:14525987 | MGI |
| GO:0005385 | IMP | PMID:35169020 | UniProt |
| GO:0071577 | IMP | PMID:35169020 | UniProt |
| GO:0005886 | IMP | PMID:15634741 | UniProt |
| GO:0016324 | IDA | PMID:19458277 | UniProt |
| GO:0098686 | IDA | PMID:35169020 | UniProt |

So for each of these transfers ISO would fit as well as ISS, and the settled repo convention is
to leave the code as the source pipeline emitted it. The donor does **not** carry
`GO:0006882` (intracellular zinc ion homeostasis) or `GO:0005794` (Golgi apparatus); the first
is a curation gap noted below, and it is why the NEW homeostasis row proposed here rests on
human data rather than on a transfer.

### Reactome rows

Both cached. `reactome/R-HSA-442380.md` is the pathway *Zinc influx into cells by the SLC39
gene family*; `reactome/R-HSA-442422.md` is the reaction *SLC39A1-4 transports Zn2+ from
extracellular region to cytosol*, whose title names SLC39A3's subfamily block and whose summary
discusses hZIP1-3 together
[source: Reactome:R-HSA-442422 "Silencing of the genes that express hZIP1-3 transporters is a required event for malignancy"].
Neither summary describes hZIP3's own experiments, which is normal for a Reactome event summary;
the participant list, not the summary, is what carries the gene. Both are author statements
(TAS) consistent with the other rows for their terms, so neither is faulted.

## 3. The literature

No paper assays the *human* ZIP3 protein's transport directly. The functional work is on mouse
Slc39a3; the human work is protein detection in tissue (four studies: prostate twice, pancreas,
and retina plus hippocampus) plus one human cell-line study in which ZIP3 is required for zinc
accumulation (the abstract does not state the perturbation used). That asymmetry is
stated on every row it affects.

### Founding functional work (mouse protein, human cells)

[source: PMID:14525987 "All three of these mouse ZIP proteins function to specifically increase the uptake of zinc in transfected cultured cells"].
This 2003 JBC paper (Dufner-Beattie et al.) is the source of the mouse donor's `GO:0005385` IDA
and establishes both that ZIP3 moves zinc and that it does so selectively. It also records that
[source: PMID:14525987 "No ZIP3 orthologs have been previously studied."] and concludes
[source: PMID:14525987 "These studies suggest that all three of these ZIP proteins may play cell-specific roles in zinc homeostasis rather than primary roles in the acquisition of dietary zinc."].
Cached abstract-only (`full_text_available: false`), so only the abstract is quoted. The
transport assay's host cells are named second-hand by a later paper:
[source: PMID:21209194 "When assayed in cultured HEK293 cells, both Zip-1 and Zip-3 have an apparent K m of ∼1.7 μ m"].
**The protein assayed was mouse ZIP3**, even though the host cells
were human; this is not a human-protein transport assay. *Affinage does not cite PMID:14525987
at all* — see the defects section.

### Mouse knockout: an ancillary, stress-revealed role

[source: PMID:15964816 "Deletion of ZIP3 did not alter zinc homeostasis at the molecular level as assessed by essential metal levels and the expression of zinc-responsive genes."]
Homozygous knockouts are viable and fertile with no obvious phenotype under zinc-replete
conditions; a subtle sensitivity appears under dietary zinc restriction in pregnancy. The
*Zip1/Zip3* double knockout is much more severe (PMID:16652366, abstract-only). This is the
strongest single piece of evidence **against** over-reading any organismal process term, and it
is answered explicitly on the NEW homeostasis row rather than left out.

### Mammary gland (mouse)

In the HC11 mouse mammary line, Zip3 is at the cell surface basally and relocates to an
intracellular compartment in secretory cells; silencing it lowers 65Zn uptake and kills the
cells (PMID:15634741, abstract-only; this is the donor paper for the mouse `GO:0005886` IMP).
In lactating mouse gland,
[source: PMID:19458277 "Zip3 was largely detected proximal to the luminal (apical) membrane, while little Zip3 could be detected at the serosal membrane."],
and the function is
[source: PMID:19458277 "reuptake and thus cellular retention of Zn from the secreted milk pool."]
— the donor paper for the mouse `GO:0016324` IDA. Rodent in vivo; said so on the rows.

### Hippocampus and dorsal cochlear nucleus (mouse)

[source: PMID:35169020 "ZIP3 primarily localized to the stratum lucidum"] in adult mouse
hippocampus, and
[source: PMID:35169020 "ZIP3 silencing reduced Zn2+ influx into dentate gyrus (DG) granule cells in acute hippocampal slices"],
so
[source: PMID:35169020 "ZIP3 is responsible for zinc re-uptake from this synapse into dentate granule cells"].
The paper calls ZIP1 and ZIP3
[source: PMID:35169020 "the plasma membrane ZIP1 and ZIP3 zinc transporters are expressed on distinct neuronal populations in the CA3 region of the hippocampus"].
Cached abstract-only, so only the abstract is quoted — checked with
`grep full_text_available: publications/PMID_35169020.md`, which returns false.

A 2026 follow-up corroborates the mossy-fibre placement and sharpens the division of labour:
[source: PMID:41779239 "expressed on the postsynaptic CA3 pyramidal cells that are adjacent to the ZnT-3 and ZIP3 expressing mossy fiber terminals"],
and in the CA3 region
[source: PMID:41779239 "ZIP1, but not ZIP3, is found in proximity to GluN2A in the CA3 region"].
The same paper adds a *second* synaptic site, where ZIP3 is postsynaptic rather than
presynaptic:
[source: PMID:41779239 "we found that the Zn2+ influx transporter ZIP3, but not ZIP1, is highly expressed and colocalized with GluN2A and CaMKII"]
in dorsal cochlear nucleus cartwheel cells, and silencing ZIP3 lowers Zn2+ influx into them.
It also reports a ZIP3-ZnT1 physical complex and faster ZnT1-dependent efflux in SH-SY5Y cells
co-expressing both. The immunofluorescence and slice work are mouse; the SH-SY5Y and HEK293
co-expression work is in human cell lines but **the paper does not state the species of the ZIP3
construct**, so no human-protein claim is drawn from it. No GO term is proposed for the ZnT1
interaction: bare protein binding is uninformative under CLAUDE.md, and nothing in the paper
pins a more specific activity on ZIP3 itself.

The CA1 work (PMID:21209194) is a *Zip1/Zip3 double* knockout —
[source: PMID:21209194 "Zip-1 and Zip-3 transporters account for"] about 50% of passive Zn
uptake in those cells — so it cannot attribute anything to ZIP3 alone. Useful only for the
statement that both are
[source: PMID:21209194 "the plasma membrane Zn transporters Zip-1 and Zip-3"].

### Human tissue and human cells

This is the whole of the human evidence and it is load-bearing for the localisation rows. A
first draft of these notes said that no human study had looked at ZIP3 in brain; a targeted
search found PMID:41045626, which does, so that claim was wrong and is corrected here and
everywhere it appeared in the review.

- **Prostate, apical.**
  [source: PMID:17550612 "The glandular epithelium of the normal and BPH glands exhibits immuno-positive Zip2 and Zip3, both of which exhibit staining that is localized predominantly at the apical cell membrane of the secretory epithelium."]
  Immunohistochemistry on human prostate tissue sections; the paper states this is the first
  report of ZIP3 protein in human prostate. Corroborated by
  independent human biopsies in PMID:35049094 (104 prostate cores plus three mouse models),
  which places ZIP1, ZIP2 and ZIP3 in the membranes of normal prostate cells and finds them low
  to negligible in malignant ones.
- **Pancreas, basolateral.** The same group reports the opposite polarity in a different human
  tissue:
  [source: PMID:21613827 "The dominant localization in situ of ZIP3 transporter specifically at the basilar membrane of normal ductal and acinar epithelium of the human pancreas is compelling evidence that it functions as a zinc transporter for the uptake of zinc from ISF in these cells."],
  and they say so explicitly:
  [source: PMID:21613827 "ZIP1 is a basolateral zinc uptake transporter in prostate glandular epithelial cells; whereas ZIP2 and ZIP3 are apical membrane transporters."]
  So in human tissue the plasma-membrane claim holds everywhere the protein has been looked for,
  while *which* face of the plasma membrane depends on the cell type. That is the reason the
  apical term is kept as non-core rather than accepted as core, and the reason plasma membrane
  rather than apical plasma membrane is the core location.
- **Brain, tissue level only.** ZIP3 protein is detectable in human post-mortem hippocampus and
  retina:
  [source: PMID:41045626 "Immunofluorescence and Western blotting were used to assess ZnT3 and ZIP3 expression in the retina and hippocampus of APP/PS1 and WT mice (9 and 18 months), as well as in human post-mortem tissues (9 AD and 6 control cases)."],
  and
  [source: PMID:41045626 "ZnT3 and ZIP3 levels were significantly higher in the retina and hippocampus of healthy controls compared to AD cases across both mouse and human samples."].
  Nine Alzheimer's and six control cases; abstract-only in our cache. It establishes that the
  human protein is present in the structure the mossy fiber term sits in, and nothing finer: no
  cell type, no synapse, no membrane face, and the disease comparison is correlative. It is
  cited on both GO:0098686 rows for exactly that much.
- **Human cell line, requirement for zinc accumulation.**
  [source: PMID:25050557 "The study further shows that ZIP3 is the important transporter required for the accumulation of zinc and its inhibition of proliferation."]
  Panc1 is a human pancreatic cell line, so this is the only result of its kind on the human
  gene; the abstract does not state the perturbation used. Cached abstract-only. Companion papers PMID:22427155 and PMID:21613827 put RREB1
  upstream of ZIP3 expression in human pancreatic cells and tissue.

### Golgi (mouse, ectopic expression)

[source: PMID:41547159 "The staining pattern of ZIP3 did, however, closely resemble that of the cis-Golgi marker GM130."]
and
[source: PMID:41547159 "ZIP3 signals did not colocalize with the PM marker wheat germ agglutinin (WGA)"],
with Manders coefficients of 0.58 and 0.79, in NIH 3T3 cells retrovirally expressing V5-tagged
mouse ZIP3 (the construct is `Slc39a3`, RefSeq NM_001358898). In the same paper, deleting
Slc39a3 in mouse pathogenic Th17 cells lowers cytosolic labile zinc from about 0.9 nM to about
0.5 nM:
[source: PMID:41547159 "these findings indicate that ZIP3 regulates cytosolic Zn2+ levels in CD4+ T cells and specifically in pTh17 cells"].

**Why no NEW `GO:0005794` row.** `projects/ORGANELLES.md` rule 8 states the test:
a Golgi claim needs a Golgi marker, which GM130 is, so the *marker* half is met; but the same
rule's non-resident-pool bullet says a biosynthetic transit pool
[source: file:projects/ORGANELLES.md "A transit pool counts only with direct evidence on the gene or the endogenous protein in its native cell (SUN5)"],
and this is a tagged mouse protein in a mouse fibroblast line that does not natively express it
— neither the gene under review nor the endogenous protein in its native cell. Rule 4's
threshold is not met either: it says that with one line of evidence, or lines that disagree,
stay at the root, and here there is one line, which disagrees with the human tissue IHC and with
the mouse mammary and hippocampal in vivo data. Note also that UniProt's own perinuclear note
for HC11 cells is not a Golgi line:
rule 8 says that perinuclear or juxtanuclear alone is not the Golgi. The gene has no Golgi
row at all in GOA, so there is no root row to add a sub-compartment beside. Recorded as a
knowledge gap and a suggested question instead.

### Transcriptional regulation — and a species trap

PMID:32858813 is **not** about human or mammalian ZIP3. It cloned
[source: PMID:32858813 "the promoter regions of ZIP3 and ZIP8, two members of ZIP family, from a freshwater teleost yellow catfish Pelteobagrus fulvidraco"].
The MTF-1 site at -1327/-1343 bp and the RREB1 site at -248/-267 bp are coordinates on the
*catfish* ZIP3 promoter. The Affinage record presents this as an input on ZIP3 transcription
without naming the species; two source defects are filed for it. RREB1 control of *human* ZIP3
is real but rests on the pancreatic papers (PMID:22427155, PMID:25050557), not on this one.
None of this is annotated: regulation of a gene's transcription is not a function of its
product.

## 4. Evidence for and against each annotation

- **GO:0005385 zinc ion transmembrane transporter activity** (4 rows: IBA, IEA, ISS, TAS).
  For: mouse ZIP3 raises zinc uptake selectively in transfected cells (the donor IDA); mouse
  ZIP3 silencing lowers neuronal zinc influx (the donor IMP); human ZIP3 is required for zinc
  accumulation in Panc1 cells; the family signature and TC 2.A.5 assignment. Against: nothing.
  No reconstituted or electrophysiological assay exists in any species, so selectivity rests on
  a cell-uptake comparison rather than on a purified-protein measurement; said on the row.
  All four ACCEPT.
- **GO:0046873 metal ion transmembrane transporter activity** (1 InterPro2GO row). True, and an
  is_a ancestor of the accepted zinc term. The row's own evidence is a pan-ZIP signature that
  cannot name the metal, so MODIFY is barred by the 2026-11-14 ruling. TOO_GENERAL.
- **GO:0071578 zinc ion import across plasma membrane** (1 IBA row). The sharpest true statement
  on the entry: mouse in vivo silencing reduces zinc influx into DG granule cells, mouse
  mammary silencing reduces 65Zn uptake, human ZIP3 is required for zinc accumulation in Panc1
  cells (the abstract does not state the perturbation used), and
  the protein is at the plasma membrane in human prostate and pancreas. ACCEPT, core.
- **GO:0071577 zinc ion transmembrane transport** (3 rows: Ensembl IEA, ISS, Reactome TAS).
  True but entailed by the accepted `GO:0071578`. All three rows' own evidence concerns import
  from the extracellular space, so none of them is about the intracellular-membrane transport
  that would make the broader term do extra work. TOO_GENERAL on all three.
- **GO:0030001 metal ion transport, GO:0055085 transmembrane transport** (InterPro2GO).
  TOO_GENERAL, ancestors of `GO:0071577` and hence of the accepted `GO:0071578`.
- **GO:0005886 plasma membrane** (5 rows: IBA is_active_in, UniProt IEA, two ISS, Reactome TAS).
  Direct human IHC in two tissues, mouse in vivo and in vitro localisation, eight predicted TM
  helices with a multi-pass topology. ACCEPT on all five; the core location.
- **GO:0016020 membrane** (1 InterPro2GO row). The textbook TOO_GENERAL case named in
  CLAUDE.md. Ancestor of the accepted `GO:0005886`.
- **GO:0016324 apical plasma membrane** (UniProt IEA via SL-0015, and ISS). Real: mouse mammary
  IDA and human prostate IHC. Not core: the polarity is cell-type-specific and is basolateral in
  human pancreas. As precise as the claim, so KEEP_AS_NON_CORE, not MODIFY or TOO_GENERAL.
- **GO:0098686 hippocampal mossy fiber to CA3 synapse** (Ensembl IEA and ISS). The donor carries
  it by IDA (PMID:35169020, assignedBy UniProt), and a second paper corroborates it. Every
  experiment that resolves the terminal is **rodent**; the only human evidence goes as far as the
  tissue (PMID:41045626 detects the protein in human hippocampus) and resolves no synapse. One
  tissue context out of several, so KEEP_AS_NON_CORE on both rows.

## 5. The one NEW row, and what argues against it

`GO:0006882` intracellular zinc ion homeostasis, IMP, PMID:25050557, involved_in.

- Absent from Q9BRY0 under every evidence code (QuickGO, 2027-01-01); the term has no
  descendants, so nothing deeper is hiding on the entry.
- Not an is_a/part_of ancestor or descendant of any carried term: its closure (GO:0006873,
  GO:0019725, GO:0030003, GO:0042592, GO:0048878, GO:0050801, GO:0055080, GO:0055082,
  GO:0098771) and the transport closures meet only at GO:0008150.
- `GO:0055069` zinc ion homeostasis, the obvious broader alternative, is **obsolete** (QuickGO,
  2027-01-01), which is why the intracellular term is the one proposed. Checked at the live
  service, not against the stale `cache/go/terms.csv`.
- Comparator check, run by term id so a false absence cannot hide: 79 human annotations to the
  exact term, 79 again descendant-inclusive over is_a/part_of (no descendants), 38 distinct
  symbols, returned on a single 200-row page so no pagination was needed. Seven ZIP paralogues
  carry it — SLC39A4 (ISS/IEA), SLC39A6 (IDA), SLC39A7 (IBA/IMP), SLC39A8 (IEA/IDA), SLC39A9
  (IDA), SLC39A13 (IBA/IEA/ISS/IDA), SLC39A14 (IEA/IDA) — as do SLC30A1, SLC30A2, SLC30A5,
  SLC30A7, SLC30A8, SLC30A9 and SLC30A10. The query returns positives, so it is a real absence.
- Participation test: ZIP3 performs the transport step that sets the cytosolic level; it is the
  carrier, not a substrate of someone else's process.
- **Against, and this is the serious objection.** Within ZIP subfamily II the absence is
  systematic, not accidental. None of the six entries for ZIP1, ZIP2 and ZIP3 in human and mouse
  carries GO:0006882, and none is thin enough for oversight to be the obvious reading (QuickGO,
  2027-01-01): human Q9NY26 32 rows over 13 distinct terms, human Q9NP94 76 over 13, human
  Q9BRY0 21 over 10, mouse Q9QZ03 28 over 14, mouse G3X943 26 over 13, mouse Q99K24 22 over 16.
  ZIP1 and ZIP2 both carry GO:0005385 and GO:0071577 under experimental codes, so they are
  curated; they simply do not carry this term. CLAUDE.md says to read such an absence as a
  convention not yet identified. The likeliest convention is visible in what the positive cohort
  shares: SLC39A4, SLC39A6, SLC39A8, SLC39A13, SLC39A14 and the SLC30A exporters all have
  experiments measuring a steady-state zinc level in a cell or compartment, while subfamily II's
  curated experiments are uptake and flux assays. On that reading the rule selects ZIP3 rather
  than excluding it, because ZIP3 is the subfamily II member that now has level measurements
  (human Panc1 accumulation; cytosolic sensor in mouse pTh17 cells). The counter-example is
  ZIP1: overexpression in human PC-3 prostate cells raises intracellular zinc accumulation and
  antisense knockdown lowers uptake
  [source: PMID:12888280 "Along with the increased intracellular accumulation of zinc, the overexpression of hZIP1 also results in the inhibition of growth of PC-3 cells."],
  and the term still was never added. A QuickGO query by reference (2027-01-01) returns one
  annotation from PMID:12888280: SLC39A1 GO:0071577 by IMP, assigned by UniProt. The paper was
  therefore curated, and the curator chose a transport term rather than GO:0006882, which
  strengthens the convention reading rather than leaving it open. The row is proposed on that
  reading and the absence is raised with GO as a question.
- **Also against:** the mouse knockout shows no change in essential metal levels or
  zinc-responsive gene expression. Answered on the row: the knockout readouts are organismal and
  whole-tissue in an animal where the transcript is restricted to scattered cell types, whereas
  the term is cell-level, and the two measurements that do address the cell level — cytosolic
  labile zinc in mouse pTh17 cells, zinc accumulation in human Panc1 cells — both move when the
  gene is lost.

## 6. Curation gaps (not knowledge gaps)

- Mouse Slc39a3 (Q99K24) carries no `GO:0006882` row, although PMID:41547159's direct
  measurement of cytosolic zinc in Slc39a3-deficient cells is mouse work. Annotating the donor
  would let the human row become a projection.
- None of the four studies that detect ZIP3 protein in human tissue — PMID:17550612 and
  PMID:35049094 in prostate, PMID:21613827 in pancreas, PMID:41045626 in retina and hippocampus
  — is cited by any annotation on Q9BRY0, in GOA or in UniProt. The human entry therefore has no
  human-derived localisation support in the record, even though it exists.
- The UniProt FUNCTION comment's "Controls Zn(2+) accumulation into dentate gyrus granule cells
  in the hippocampus" and the apical/milk sentences are tagged `ECO:0000250|UniProtKB:Q99K24`
  and are accurate restatements of the mouse work; no defect is filed against them.

## 7. Defects filed

Against AFFINAGE, on the deep-research record:

1. `WRONG_STATEMENT`, slot `current_model`: the narrative asserts MTF-1 and RREB1 promoter
   inputs on ZIP3 transcription citing PMID:32858813, which studied the yellow catfish promoter.
2. `WRONG_STATEMENT`, slot `dated_findings`: the 2020 row states the same claim, with catfish
   promoter coordinates, and names no species.
3. `MISSING_STATEMENT`, slot `citations`: the record omits PMID:14525987 (the paper establishing
   that ZIP3 transports zinc, and the source of the mouse donor's IDA), PMID:17550612 (the first
   report of ZIP3 protein in human prostate and the only study that resolves the protein to a
   face of the human plasma membrane) and PMID:41779239 (the 2026 corroboration of the
   mossy-fibre placement plus a second synaptic site).

Not filed, but recorded: the record's 2005 row calls ZIP3 "the primary zinc importer in this
cell type" where PMID:15634741's own title and abstract say a major role and a unique
requirement; and the record's `localization` grounding lists GO:0005794 Golgi apparatus on the
strength of one ectopic-expression experiment in a mouse cell line. Both are over-readings
within paraphrase range rather than misattributions, and neither is used in this review.

## 8. Open questions for experts

Carried into `suggested_questions`: whether a Golgi row is warranted for ZIP3 and what would
satisfy rule 8's endogenous-protein half of the test; whether `GO:0098686` should be transferred
to human when the human evidence stops at the tissue and resolves no synapse; whether GO wants a
dorsal-cochlear-nucleus synaptic term now that a second, postsynaptic site has been reported;
and whether UniProt should curate the human tissue studies, none of which the entry cites.
