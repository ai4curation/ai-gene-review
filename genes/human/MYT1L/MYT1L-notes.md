# MYT1L (human, UniProtKB:Q9UL68) — curation notes

Reviewer notes for `MYT1L-ai-review.yaml`. Provenance convention:
`[PMID:nnnn "<verbatim text>"]`. Dates of live queries are given because the
annotation state moves.

## 1. What the entry says about itself

- `Q9UL68`, MYT1L_HUMAN, **1186 aa, 133,043 Da**, read off the SQ line of
  `MYT1L-uniprot.txt` (`SQ   SEQUENCE   1186 AA;  133043 MW;`) and not from any
  paper. Entry version 173, 04-NOV-2026; sequence version 3.
- Architecture: **six CCHHC-type (C2HC) zinc fingers** at 22..65, 497..540,
  541..584, 896..939, 945..988 and 998..1041, each with four PROSITE-ProRule
  Zn(2+) ligands (e.g. `BINDING 506 /ligand="Zn(2+)"` … 511, 524, 530 for finger
  2). A predicted coiled coil at 1056..1130. Seven MobiDB-lite disordered
  regions covering most of the protein between the finger clusters, with an
  acidic stretch at 86..169. No transmembrane segment, no signal peptide, no
  catalytic domain. Pfam PF08474 (MYT1) plus six copies of PF01530 (zf-C2HC);
  InterPro IPR002515/IPR036060 (zinc finger, C2H2C-type and its superfamily) and
  IPR013681 (Myelin transcription factor 1 domain).
- The fingers fall into **three clusters** (1; 2-3; 4-6), which is how the
  literature numbers them. A "bona fide DNA target has only been identified for
  the cluster of NZF-1 made up of ZF domains #2 and #3" [PMID:24820620].
- **Every functional statement in the record is `ECO:0000250|UniProtKB:P97500`**,
  i.e. inferred from mouse Myt1l: the FUNCTION paragraph, the SUBUNIT line
  (`SUBUNIT: Interacts with SIN3B.`), the SUBCELLULAR LOCATION
  (`Nucleus … Chromosome …`) and even the phosphoserine at 250. The only
  `ECO:0000269` statements in the whole record are the two MRD39 disease papers
  [PMID:23033978, PMID:23160955]. `PE   1: Evidence at protein level` rests on
  proteomics, not on function.
- Three isoforms. **VSP_015722 removes residues 1..1004 in isoform 3**, which
  deletes zinc fingers 1-5 entirely and the first seven residues of finger 6
  (998..1041), leaving a fragment that keeps only the tail end of finger 6 and
  the coiled coil; VSP_015725 inserts VT at 1092 in the same isoform.
  VSP_015724 removes just two residues (493..494) in isoform 4. Coordinates
  compared against the entry's own FT block. MANE-Select is
  ENST00000647738.2 / NP_001289981.1, which is isoform 1 (the displayed
  sequence); CCDS46222.1 is isoform 4 and CCDS77378.1 isoform 1.
- `DR   PAN-GO; Q9UL68; 0 GO annotations based on evolutionary models.` — see
  §5: this is not an accident.

## 2. Annotation state (the point of the exercise)

QuickGO, 2026-12-25, `geneProductId=Q9UL68`: **32 rows, none experimental** —
21 IEA, 9 ISS, 2 ISA. That matches the 32 data rows of `MYT1L-goa.tsv` exactly
(`tail -n +2 MYT1L-goa.tsv | wc -l` = 32). Counted by reference in the gene's
own GOA file (`cut -f10 | sort | uniq -c`): **17 GO_REF:0000107** (Ensembl
Compara), **9 GO_REF:0000024** (manual ortholog transfer, ISS), **2
GO_REF:0000113** (TFClass2GO, ISA), **1 GO_REF:0000002** (InterPro2GO), **1
GO_REF:0000044** (UniProtKB-SubCell) and **2 GO_REF:0000120** (combined IEA).
GO_REF labels are taken from this repository's own mapping tables
(`src/ai_gene_review/export/browser_payload.py`,
`src/ai_gene_review/export/propagation_rows.py`), not from memory;
`current.geneontology.org` is blocked here. By aspect: 16 BP, 12 MF, 4 CC. By
assigner: 17 Ensembl, 12 UniProt, 2 NTNU_SB, 1 InterPro. **No duplicate rows**
(`sort | uniq -d` returns nothing), **no IBA row, no ND row, no Reactome TAS,
no NOT row, no isoform-scoped row.**

There are **no Reactome rows on this gene**, so no `reactome/R-*.md` entry is
quoted against any row. (The three Reactome ids the Affinage file names are
cached — `reactome/R-HSA-74160.md`, `R-HSA-1266738.md`, `R-HSA-4839726.md` —
but those cache files hold only a pathway summary, no participant list, so they
cannot confirm or refute MYT1L's participation; none of the three mentions
MYT1L.) There is **no `MYT1L-phylo.yaml`**: `just phylo` needs
`data.pantherdb.org`, which is blocked. There is **no family directory
`interpro/panther/PTHR10816/`** (nor `PTHR48147/`), so there is no family
review, no `-paint.tsv` and no `-entries.csv` for this family, and
`family_gene_crosscheck` has nothing to run against.

The seventeen Ensembl Compara rows split by donor **nine from mouse and eight
from rat** (9 + 8 = 17; counted by taking the first WITH/FROM field of each
GO_REF:0000107 row). Mouse supplies GO:0000122, GO:0001227, GO:0003700,
GO:0006357, GO:0007399, GO:0030182, GO:0048663, GO:0048665 and GO:0048666; rat
supplies GO:0000977, GO:0001228, GO:0003677, GO:0003713, GO:0044323, GO:0045944,
GO:0050897 and GO:0140487. So the whole GO record for human MYT1L is a
projection from two rodent orthologues plus two domain/classification mappings,
with the repressive and neural-development half coming from mouse and the
activator, metal and retinoic-acid half from rat. The donors:

| WITH/FROM id | what it is | checked how |
|---|---|---|
| `UniProtKB:P97500` | **mouse Myt1l** (MYT1L_MOUSE, 1187 aa; synonyms Kiaa1106, Nzf1, Png1) | EBI proteins API, 2026-12-25 |
| `ensembl:ENSMUSP00000151588` | a protein isoform **of that same mouse entry** (gene ENSMUSG00000061911) | UniProt cross-references for P97500 |
| `UniProtKB:P70475` | **rat Myt1l** (MYT1L_RAT, 1187 aa; synonym Nzf1) | EBI proteins API, 2026-12-25 |
| `ensembl:ENSRNOP00000109546` | a protein isoform **of that same rat entry** (gene ENSRNOG00000004269) | UniProt cross-references for P70475 |
| `InterPro:IPR002515`, `IPR036060` | zinc finger C2H2C-type / superfamily; the InterPro2GO mapping for both lists GO:0008270, GO:0006355 and GO:0005634 | InterPro API, 2026-12-25 |
| `UniProtKB-SubCell:SL-0191`, `SL-0468` | the Nucleus and Chromosome subcellular-location keywords | the entry's own SUBCELLULAR LOCATION line |
| `tfclass:2.7.1` | a TFClass family node (the ISA rows, assigned by NTNU_SB) | not resolvable offline; see §7 |

Both Ensembl ids therefore name the *same two proteins* as the two UniProt
donors, so the WITH/FROM columns list two donors, not four. **Nzf1 is a
synonym of Myt1l in both rodent records**, which settles a nomenclature question
the literature raises constantly: NZF-1 *is* MYT1L, not a paralogue.

## 3. What the donors actually carry (QuickGO, 2026-12-25)

Mouse **P97500**: 48 rows. The terms the ISS rows transfer are all there and
all experimental on the mouse protein — `GO:0001227` IDA and `GO:0000122` IDA
from PMID:28379941; `GO:0006357`, `GO:0007399`, `GO:0030182`, `GO:0048663`,
`GO:0048665`, `GO:0048666` and `GO:0005634` IDA from PMID:24243019 (Wapinski
et al., *Cell* 2013, "Hierarchical mechanisms for direct reprogramming of
fibroblasts to neurons") and, for several of them, a second IDA from
PMID:28379941. `GO:0005634` also carries a third, older IDA, from PMID:9373037
(Kim et al., *J Neurosci Res* 1997, the paper that cloned Myt1l), assignedBy MGI,
and `GO:0005694` chromosome EXP from PMID:28379941.
**So the ISS donor does carry every term transferred to human.** Under the
repo's settled convention ISO would also fit those rows; they are left as ISS
and the point is made row by row.

Rat **P70475**: 53 rows. Two papers carry everything experimental:

- **PMID:8631881** (Jiang et al., *J Biol Chem* 1996 — the NZF-1 cloning paper,
  **rat**): seven rows over five terms — `GO:0000977` IMP and `GO:0001228` IDA and
  IMP (NTNU_SB), `GO:0003713` IDA, `GO:0044323` IDA and `GO:0045944` IDA (RGD),
  plus a second `GO:0045944` IDA (NTNU_SB). The paired rows are two groups
  annotating one paper, not duplicates inside one source, so no
  DUPLICATE_ASSERTION defect is filed. All five terms reach human through
  GO_REF:0000107. Abstract only in the cache.
  `[source: PMID:8631881 "A screen designed to identify proteins that specifically bind to retinoic acid response elements resulted in the identification of a rat cDNA encoding a novel protein containing six Cys-Cys, His-Cys zinc fingers."]`, `[source: PMID:8631881 "In heterologous cells, NZF-1 activates transcription from promoters containing specific binding sequences and can synergize with other factors, such as Pit-1, to regulate gene expression."]`
- **PMID:10606515** (Berkovits & Berg, *Biochemistry* 1999, a two-finger
  peptide): `GO:0008270` EXP+IDA+IMP, `GO:0003677` IDA, `GO:0140487` EXP+IDA
  (DisProt), `GO:0050897` IMP and a second `GO:0044323` IMP (CAFA). Abstract
  only. `[source: PMID:10606515 "The metal binding site was probed via cobalt(II) substitution."]`

The split matters for the review: **the "repressor" half of the human record
comes from mouse and the "activator" half from rat**, and the rat half comes
from one 1996 paper plus one 1999 biophysics paper. The assigners were read
from QuickGO's `assignedBy` field, not assumed: RGD, NTNU_SB, DisProt and CAFA
all appear, and `just export-source-defects` routes by that field.

## 4. The biology, from the primary literature

**Mechanism.** MYT1L is a pan-neuronal CCHHC zinc-finger transcription factor
that binds an AAGTT/AAAGTT core motif and represses transcription, recruiting a
Sin3/HDAC complex. In mouse: `[source: PMID:28379941 "De novo motif discovery identified an AAGTT-motif significantly enriched in all Myt1l ChIP-seq experiments"]`, `[source: PMID:28379941 "the chromatin at Myt1l targets is preferentially open (nucleosomal-free) in fibroblasts"]`, `[source: PMID:28379941 "Thus, transcriptional repression is the predominant function of Myt1l during neuronal reprogramming."]`, `[source: PMID:28379941 "We found that both full length and minimal Myt1l 200–623, but not Ascl1 or Brn2, could enrich Sin3b by immunoprecipitation"]`. In adult mouse cortex the partners were confirmed in
vivo: `[source: PMID:37100461 "We found MYT1L interacts with SIN3B as well as HDAC2 in the mouse cortex, whereas no direct interaction between MYT1L and HDAC1, HDAC3, HDAC4, or MEF2A was observed (Fig. 4E)."]`

**The one direct experiment on the human protein.** Marcum & Radhakrishnan
mapped the Sin3-interaction domain (SID) using **human** MYT1L constructs:
`[source: PMID:32391601 "Human Myt1L constructs spanning amino acid residues 193 to 340 and 193 to 214 were generated as maltose-binding protein (MBP) fusion proteins"]`, `[source: PMID:32391601 "Non-linear least squares regression yielded an equilibrium dissociation constant (Kd) of 6.0 ± 0.9 μM from three independent measurements, implying a moderate affinity interaction."]`, and the
residue-level test `[source: PMID:32391601 "In the pulldown assay, an I211E mutant, like L205E, failed to bind GST-Sin3A PAH1 efficiently (Figure 4A), implicating I211 as a key affinity determinant"]`. **Their numbering is the canonical human
sequence's**: residue 205 is Leu and 211 is Ile in `MYT1L-uniprot.txt`, checked
by indexing the SQ block, and 193..214 reads EYDNYDELVAKSLLNLGKIAED. The Sin3A
PAH1 partner protein in that work is mouse, so the measurement is
human MYT1L SID against mouse Sin3A PAH1. **UniProt does not record this**: the
SUBUNIT line is still `ECO:0000250|UniProtKB:P97500` and there is no FT REGION
for the SID. Filed as a UniProt `MISSING_STATEMENT` defect on the GO:0001227
ISS row.

**Human loss-of-function.** Two independent human stem-cell models exist and
neither has reached GOA.

- hESC conditional heterozygous deletion of *MYT1L* exon 7, differentiated to
  neurons: `[source: PMID:36782060 "Cre-mediated MYT1L (+/−) deletion resulted in ~50% protein reduction, mimicking MYT1L haploinsufficiency found in patients"]`,
  `[source: PMID:36782060 "Overall, MYT1L depletion resulted in stronger gene activation early (week 1) and late (week 6) after neuronal induction"]`, `[source: PMID:36782060 "The MYT1L DNA-binding motif (AAAGTT) was enriched at genes upregulated upon MYT1L depletion (Fig. 4E and Supplementary Fig. S7D, E)."]` — derepression at
  motif-containing genes is exactly the claim `GO:0001227`/`GO:0000122` make, in
  human cells.
- Patient-derived and variant-knockin hPSC cortical interneurons carrying
  S707QfsX56, plus two CRISPRi knockdowns: `[source: PMID:40020682 "both KD models exhibited significantly reduced expression of markers of neuronal and cIN identity"]`, and the first genome-wide occupancy map of the human protein:
  `[source: PMID:40020682 "we used cleavage under targets and release using nuclease (CUT&RUN) to assess MYT1L genome-wide occupancy in cINs"]`, `[source: PMID:40020682 "found that most sites were in gene promoters, distal intergenic regions, or introns, all sites often associated with regulatory element functions"]`,
  `[source: PMID:40020682 "we found that MYT1L binding sites were primarily (60%) associated with active (H3K27ac and H3K4me3) marked chromatin"]`. That paper
  reports **no motif analysis** (grep for "motif" returns nothing), so
  sequence-specificity in human rests on PMID:36782060's motif enrichment, not
  on this occupancy map.

**Notch.** MYT1L represses Notch-pathway genes, and this is the one
well-supported claim with **no term at all** in the gene's GO record. Mouse:
`[source: PMID:28379941 "demonstrating that Myt1l-mediated Notch-inactivation is primarily caused by direct repression of Hes1 transcription"]`, `[source: PMID:28379941 "RNA-seq of cultured hippocampal neurons upon shRNA-mediated Myt1l depletion led to a striking de-repression of Myt1l target genes like Notch and Wnt pathway members"]`. Human: `[source: PMID:36782060 "Here, we observed increased expression of these genes in MYT1L-deficient human neurons during neuronal induction (Fig. 4F)."]` (the genes being Id3 plus WNT and NOTCH pathway members) and the rescue
`[source: PMID:36782060 "Combined application of chemical inhibitors targeting the WNT and NOTCH pathways restored TUJ1 protein to control levels and partially normalised gene expression changes in MYT1L mutants based on RNA-Seq measurements"]`. Proposed as the review's single NEW row, `GO:0045746`, IMP
from PMID:36782060.

Comparator check for that term, run **before** choosing it and confirmed able
to return positives (QuickGO, 2026-12-25, `goId=GO:0045746&goUsage=exact`,
`taxonId=9606,10090`: 160 annotations, so not a malformed query). Sequence-
specific transcriptional repressors in the same role do carry it: human GATA2
(IDA) and mouse Gata2 (ISO); ZBTB7A (IEA, ISS) and mouse Zbtb7a (IMP); mouse
Bcl6 (IGI); CBFA2T2 (IEA) and mouse Cbfa2t2 (IMP); BEND6/Bend6 (IDA, IMP);
mouse Dlx1 and Dlx2 (IGI); mouse Ovol2 (ISO, ISS). The convention exists and
MYT1L is missing from it.

**Dosage and direction.** Repression dominates but activation is real:
`[source: PMID:39604385 "While MYT1L can both activate and repress gene expression, the repressive effects are most sensitive to haploinsufficiency, likely mediating MYT1L syndrome."]` and `[source: PMID:34614421 "During brain development we discovered disrupted gene expression, mediated in part by loss of Myt1l gene-target activation, and identified precocious neuronal differentiation as the mechanism for microcephaly."]` (both mouse). The cleanest activation experiment is
PMID:29291346 (abstract only): Myt1l activates from multimerised consensus
sites while Myt1 represses, and an activation function maps to a poorly
conserved N-terminal region — but the same paper's genome-wide result is that
the two proteins behave alike on endogenous genes and that the consensus site
tracks with repression. Its constructs are **mouse** Myt1l (Addgene #27152,
Tet-O-FUW-Myt1l, from the Wernig laboratory) expressed in **human**
glioblastoma lines, which is also true of its companion paper PMID:30312684;
neither is human-protein evidence.

**In vivo requirement (mouse).** `[source: PMID:28379941 "Myt1l depletion led to a substantial reduction of electroporated cells in the cortical plate two days later, with a corresponding increase in GFP-positive cells in the ventricular and subventricular zones"]`; haploinsufficient mice show microcephaly,
precocious differentiation and failure of transcriptional maturation
[PMID:34614421], disrupted cortical neuron proportions [PMID:39604385], and
homozygous null postnatal lethality [PMID:36782060].

**Human disease.** MRD39 (MIM:616521), de novo loss-of-function variants
[PMID:23033978, PMID:23160955]; `DR Orphanet; 647799; MYT1L-related
developmental delay-intellectual disability-obesity syndrome.` Disease
involvement is not a GO function and nothing here is annotated from it.

## 5. Why the gene has no IBA row (a real finding, not an absence)

Mouse and rat Myt1l each carry four IBA rows from PAINT node
`PANTHER:PTN000088032` (`GO:0000978`, `GO:0000981`, `GO:0006357`, `GO:0005634`;
QuickGO, 2026-12-25). Human MYT1L carries none, and UniProt's own PAN-GO line
says so. This repository already records the reason: in
`projects/paint/human-no-IBA.tsv` the row for this gene reads
`Q9UL68 / MYT1L / PTHR48147 / protein cbg23787 pthr48147 / … /
"IGNORE - Lost in Panther19" / "Will be done by Marc" / PTHR48147`. In other
words **PANTHER 19 placed human MYT1L in PTHR48147 rather than in the MYT1
family**, which detaches it from the node its orthologues inherit from.
`interpro/panther/panther.obo` names the two families: `PANTHER:PTHR10816` is
"MYELIN TRANSCRIPTION FACTOR 1-RELATED" and `PANTHER:PTHR48147` is "PROTEIN
CBG23787", a family named after a *C. briggsae* protein. UniProt's current
cross-reference still reads `DR   PANTHER; PTHR10816:SF11; MYELIN TRANSCRIPTION
FACTOR 1-LIKE PROTEIN; 1.`, so the two sources disagree. This is a curation gap
with an identified mechanism, recorded in `suggested_questions`; it is **not**
filed as a source defect because the repository's own tracking sheet already
owns it and because PANTHER's current classification cannot be checked here
(`data.pantherdb.org` is blocked).

## 6. Rows this review does not keep, and why

1. **`GO:0140487` metal ion sequestering activity — REMOVE.** The term means
   `Binding to a metal ion to prevent it from interacting with other partners or
   to inhibit its localization to the area of the cell or complex where it is
   active.` (QuickGO, 2026-12-25). PMID:10606515, DisProt's only source, is a
   two-finger peptide folding on zinc: `[source: PMID:10606515 "The domains fold upon the addition of zinc, as observed by (1)H NMR."]` A structural zinc site is
   the opposite of a sequestering one — the metal is used, not withheld.
   QuickGO places GO:0140487 under GO:0140313 molecular sequestering activity,
   with no is_a/part_of relation to GO:0008270, so removing it leaves zinc ion
   binding untouched. Defect filed against **DisProt** (the assigner on the rat
   rows), PROBABLE, as a query rather than a deletion because only the abstract
   could be read.
2. **`GO:0050897` cobalt ion binding — MARK_AS_OVER_ANNOTATED.** Cobalt(II) is
   the standard spectroscopic surrogate for Zn(II) in this field; the same paper
   measures both, and zinc binds about 3,000-fold more tightly
   (4 x 10^-7 M against 1.4 x 10^-10 M): `[source: PMID:10606515 "The two domains appear to have similar affinities for metal and bind cobalt(II) and zinc(II) with dissociation constants of 4 (+/- 2) x 10(-)(7) M and 1.4 (+/- 0.8) x 10(-)(10) M, respectively."]` The binding is real in vitro, so
   the term is not false; propagating it to human as a function is the
   over-reach. Deliberately **no** source defect: the rat IDA/IMP rows record a
   measurement that was made, and GO_REF:0000107 projects experimental rodent
   rows by design, so there is nothing upstream to correct — the judgement is
   about what the human row claims.
3. **`GO:0044323` retinoic acid-responsive element binding —
   MARK_AS_OVER_ANNOTATED.** The term is defined as `Binding to a retinoic
   acid-responsive element, a variable direct repeat of the sequence PuGGTCA
   spaced by five nucleotides (DR5) found in the promoters of retinoic acid-
   responsive genes, to which retinoic acid receptors bind.` MYT1L's established
   consensus is AAGTT/AAAGTT, which is not a DR5. The rat evidence is a
   RARE-baited screen that recovered `[source: PMID:8631881 "NZF-1 binds specifically to a cis-regulatory element of the beta-retinoic acid receptor (RAR beta) gene, as well as to other related DNA elements, including two in the upstream enhancer region of the mouse Pit-1 gene."]` — an element *in* the RARβ gene,
   which is not the same claim as a DR5 RARE. The follow-up biophysics calls the
   same probe "βRAR DNA" and reports `[source: PMID:10606515 "Both domains were required for specific DNA binding to the beta-retinoic acid receptor element, producing a DNase I footprint covering predominantly one strand."]` Neither
   abstract gives the sequence, so the identity of the element is genuinely
   unresolved here: defect filed SUSPECTED / CHECK against RGD, naming the CAFA
   row on the same paper as sharing the failure. Note that QuickGO places
   GO:0044323 among the descendants of GO:0000977, so marking it over-annotated
   while accepting GO:0000977 is consistent.
4. **`GO:0003713` transcription coactivator activity —
   MARK_AS_OVER_ANNOTATED.** A coactivator by definition `activates or
   increases the transcription of specific gene sets via binding to a
   DNA-binding transcription factor at a specific genomic locus`. MYT1L *is*
   the DNA-binding transcription factor, and the rat paper's activation is from
   its own binding sites. Its Pit-1 synergy is the only hook for a coregulator
   reading, and the full text could not be read, so this is CHECK and not
   DELETE_ROW. QuickGO puts GO:0003713 under GO:0003712 transcription
   coregulator activity and not under GO:0003700, confirming the two are
   different kinds of claim rather than general and specific.
   **Distinction from the row above it:** the same paper supports activation
   *from MYT1L's own sites* (`GO:0001228`, `GO:0045944`, both kept as non-core)
   but not activation *while tethered by another factor*, which is what
   `GO:0003713` asserts.

Terms judged true but uninformative once a more specific asserted term entails
them (all checked in QuickGO on 2026-12-25 with `relations=is_a,part_of`, which
this repository's lesson list prefers over OLS): `GO:0003677` (ancestor of
`GO:0000977`), `GO:0003700` and `GO:0000981` (ancestors of `GO:0001227` and
`GO:0001228`), `GO:0006355` and `GO:0006357` (ancestors of `GO:0000122` and
`GO:0045944`), `GO:0007399` (ancestor of `GO:0030182`, `GO:0048663`,
`GO:0048665`, `GO:0048666`) and `GO:0005694` (chromatin, `GO:0000785`, is a
part_of descendant of chromosome). None of these is MODIFYed: every one of them
sits on an InterPro2GO, Ensembl-Compara, TFClass or ortholog-transfer row whose
own evidence stops at the general term, and batch policy forbids MODIFYing such
a row to a deeper term.

## 7. Open questions and smaller observations

- **TFClass 2.7.1.** The two ISA rows (`GO:0000785`, `GO:0000981`) come from
  NTNU_SB via GO_REF:0000113 with `tfclass:2.7.1` as the source. TFClass is not
  resolvable from this environment, so the class itself was not inspected; both
  claims are independently supported, so nothing turns on it. MYT1L is in both
  the GOA and the GREEKC curated dbTF sets used by
  `projects/TRANSCRIPTION_FACTORS.md` (`greekc-dbTF-ids.txt:1391`,
  `goa-dbTF-ids.txt:1386`, `comparison-both.txt:1327`), i.e. the two sources
  agree that this is a genuine DNA-binding transcription factor — the project's
  false-positive concern does not apply here.
- **Human Protein Atlas disagrees with the nucleus.**
  `projects/HUMAN_PROTEIN_ATLAS/data/subcellular_location.tsv` line 11386 gives
  MYT1L (ENSG00000186487) reliability "Approved" with a single location,
  **Vesicles**, and no nuclear location at all. For a protein with a functional
  NLS (a mouse isoform lacking it fails to enter the nucleus, `[source: PMID:36782060 "This isoform failed to translocate to the nucleus due to lack of the nuclear localisation signal and therefore is expected to be non-functional"]`) and a
  CUT&RUN cistrome in human neurons, that is almost certainly antibody
  background in a cell line that does not express the gene — HPA's own tissue
  call is `Tissue enhanced (brain, pituitary gland)`. Recorded here and as a
  question rather than as a source defect: HPA assigns no GOA row on this gene,
  so there is no row to correct, and the raw images were not inspected.
- **Oligodendrocytes.** PMID:29397565 (abstract only) reports that Myt1L binds
  the Olig1 promoter and promotes OPC differentiation and remyelination. No
  `GO:0048709` row is proposed, because Mall et al.'s marker panel in adult
  mouse cortex points the other way: `[source: PMID:28379941 "Note that Myt1l only overlaps with neuronal markers."]` (immunofluorescence against OLIG2 and APC
  among others), and so does the paper that cloned the gene: `[source: PMID:9373037 "Unlike Myt1, Myt1l has not been detected in the glial lineage."]` The conflict
  is left as a question.
- **No GO term for the central claim.** The finding Mall et al. are known for
  is *maintenance* of neuronal identity — continued repression of non-neuronal
  programs in postmitotic neurons. GO has maintenance-of-identity terms for
  plant meristems, kidney and animal organs (`GO:0010074`, `GO:0072005`,
  `GO:0048496`) and `GO:0043697` cell dedifferentiation with regulation terms
  only for vascular smooth muscle, but nothing for maintenance of a
  differentiated neuron's identity (QuickGO term search, 2026-12-25). Raised in
  `suggested_questions`; no term is proposed here.
- **Fate specification versus maturation.** `GO:0048663` and `GO:0048665` are
  kept as non-core rather than accepted: the donor evidence behind them is
  reprogramming of fibroblasts (PMID:24243019, PMID:28379941), an ectopic
  assay, while the endogenous protein peaks in **postmitotic** neurons
  (PMID:40020682 cites Kepa, Chen and Kim for this) and the human phenotypes are
  maturation phenotypes. They rest on identical evidence and are given identical
  verdicts.
- **Errata.** PMID:28379941 has `Erratum in Nature. 2024 Jun;630(8017):E11` and
  PMID:34614421 has `Erratum in Neuron. 2024 Jul 3;112(13):2257`, both recorded
  in the cached entries. Neither erratum's content was retrievable here, so
  neither paper is treated as retracted or corrected in any specific respect;
  noted in their `reference_review` entries.
- **Affinage record.** Assessed in `references`; two defects filed (a molecular
  activity grounding of `GO:0060089` molecular transducer activity for a
  transcription factor, and a narrative sentence that credits consensus-site
  binding with activation where the cited paper concludes the opposite). All
  fifteen of its PMIDs were resolved through NCBI eutils on 2026-12-25 and every
  one is the paper the table describes, including the two 2025 entries; its
  identification of NZF-1 with MYT1L is correct, as the rodent UniProt synonym
  lists confirm.
