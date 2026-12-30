# MAEL (human, UniProtKB:Q96JY0) — research notes

Review written 2026-12-25 for the "human genes with no experimental GO annotation" campaign.
Every one of the 29 GOA rows on this entry is non-experimental: 7 IBA (`GO_REF:0000033`),
10 Ensembl Compara IEA (`GO_REF:0000107`), 2 UniProt combined-method IEA (`GO_REF:0000120`),
1 InterPro2GO IEA (`GO_REF:0000002`) and 9 UniProt ISS (`GO_REF:0000024`); 7+10+2+1+9 = 29,
which is every row in `MAEL-goa.tsv`. Counted with
`grep -c GO_REF:0000033 genes/human/MAEL/MAEL-goa.tsv` and the same for each reference.
QuickGO on `Q96JY0` (2026-12-25) returns the same 29 rows, so the cached file is current.

## The entry itself

- `SQ   SEQUENCE   434 AA;  49219 MW;` — 434 residues, 49,219 Da, read off the entry's own
  SQ line, not from a paper.
- `FT   DNA_BIND        4..73  /note="HMG box"`. The HMG box is the only annotated feature
  besides a MobiDB-lite disordered region at 357-385. Pfam matches `PF09011` (HMG_box_2)
  and `PF13017` (Maelstrom); InterPro `IPR024970` (Maelstrom) and `IPR039259`
  (Protein_maelstrom); PANTHER `PTHR21358:SF4` PROTEIN MAELSTROM HOMOLOG.
- PDB `2CTO` is an NMR structure of residues 1-80 of the **human** protein, deposited by
  the RIKEN structural genomics initiative and never published. It is the only structural
  work on the human protein, and both mouse and Bombyx papers below use it as the HMG-box
  model for their composite structures.
- `PE   1: Evidence at protein level` — mass-spectrometry identification only; it is not
  evidence of function.
- Three isoforms. `VSP_036661` removes residues 45-75 in isoform 2 (Q96JY0-2), which takes out
  residues 45-73 of the HMG box at 4-73 - 29 of its 70 residues - including the long helix the
  PDB entry places at 48-67. `VSP_036660` removes residues 1-278 in isoform 3 (Q96JY0-3), which deletes the HMG
  box entirely. Coordinates compared directly against the `FT DNA_BIND` line in
  `MAEL-uniprot.txt`. This matters because PMID:27926513 reports that "A specific Mael
  isoform was distinctively overexpressed in diverse human cancer cell lines" without saying
  which, and no GOA row on this entry carries an `isoform:` qualifier.
- Every FUNCTION, SUBUNIT and SUBCELLULAR LOCATION statement on the entry is tagged
  `{ECO:0000250|UniProtKB:Q8BVN9}` — transferred by similarity from mouse Mael. The entry
  records no experimental function for the human protein.
- `DR   Reactome; R-HSA-5601884; PIWI-interacting RNA (piRNA) biogenesis.` is cross-referenced
  from UniProt but produces **no GOA row** on this entry (QuickGO 2026-12-25 confirms: no
  Reactome TAS row on Q96JY0), and `reactome/R-HSA-5601884.md` is not in this checkout, so
  there is nothing from the local Reactome cache to judge or quote.

## The orthologues the rows come from

- **Mouse Mael, UniProtKB:Q8BVN9, MGI:MGI:2138453.** The MGI id resolves through NCBI eutils
  (`esearch` db=gene for `MGI:MGI:2138453` → GeneID 98558 → `Mael`, "maelstrom spermatogenic
  transposon silencer", *Mus musculus*), so it is not UNRESOLVED.
- **Drosophila mael, FB:FBgn0016034.** The EBI proteins API for Q9VNS0 gives
  `FlyBase FBgn0016034 (gene designation: mael)` and the same PANTHER family and subfamily,
  `PTHR21358:SF4`, as the human protein.
- **PANTHER:PTN000482813** is the PAINT node behind all seven IBA rows. It could not be
  inspected: `data.pantherdb.org` is blocked in this environment, so `just phylo` cannot run
  and there is no `MAEL-phylo.yaml`; this checkout holds no `interpro/panther/PTHR21358/`
  directory at all, so neither `PTHR21358-paint.tsv` nor `PTHR21358-entries.csv` exists and
  there is no family review to cross-check (`family_gene_crosscheck` has nothing to run
  against, and a FAMILY_GENE_DISAGREEMENT CI failure is therefore not possible here).
  The node is recorded as UNRESOLVED in every `propagation_review` below.

### What the donors actually carry (QuickGO, 2026-12-25)

Mouse Q8BVN9 has 62 annotations including descendants. The experimental ones all come from
three papers:

| Term | Code | Reference | Assigned by |
|---|---|---|---|
| GO:0005634 nucleus | IDA | PMID:16787967, PMID:18694567 | MGI |
| GO:0005737 cytoplasm | IDA ×3, EXP | PMID:16787967 ×2, PMID:18694567, PMID:20011505 | MGI, UniProt |
| GO:0043186 P granule | IDA ×2 | PMID:16787967, PMID:18694567 | MGI |
| GO:0033391 chromatoid body | IDA | PMID:16787967 | MGI |
| GO:0000785 chromatin | IDA | PMID:16787967 | MGI |
| GO:0030849 autosome | IDA | PMID:16787967 | MGI |
| GO:0001741 XY body | IDA | PMID:16787967 | UniProt |
| **GO:0001741 XY body** | **NOT\|located_in, IDA** | **PMID:18694567** | **UniProt** |
| GO:0048471 perinuclear region of cytoplasm | IDA | PMID:18694567 | MGI |
| GO:0071547 piP-body | IDA | PMID:20011505 | UniProt |
| GO:0031047, GO:0034587 | IMP | PMID:18694567 | UniProt |
| GO:0034587, GO:0141196 | IMP | PMID:20011505 | UniProt |
| GO:0000122, GO:0000902, GO:0006974, GO:0007129 ×2, GO:0007140, GO:0007283, GO:0008630, GO:0009566, GO:0010629, GO:0043066, GO:0046620 | IMP, `acts_upstream_of_or_within` | PMID:18694567 | MGI |

Assigners were read off the QuickGO `assignedBy` field for each row, not assumed: the
`GO:0001741` pair and the two `involved_in` IMP rows are **UniProt**, the location rows and the
whole `acts_upstream_of_or_within` block are **MGI**. The donor has **no molecular-function
annotation at all** apart from an IBA `GO:0000976` row and sixteen bare `GO:0005515`
protein-binding IPI rows (PMID:16787967, PMID:28254886). It carries no `GO:0003723` RNA
binding row and no descendant of it, and no `GO:0005739` mitochondrion row — checked by
querying those term ids against `Q8BVN9` and `Q9VNS0` together, which returned zero hits
including descendants. Those are curation gaps on the mouse entry, not evidence of absence
(see the suggested questions in the review).

Drosophila Q9VNS0 has 51 annotations including descendants, with experimental rows for
`GO:0000976` (IDA, PMID:19758565), `GO:0045892` (IDA, PMID:19758565), `GO:0000122` (IMP,
PMID:30527661), `GO:0141006` (IMP, PMID:23159368 and PMID:30527661), `GO:0007283` and
`GO:0030718` (IMP, PMID:19758565), `GO:0034587` and `GO:0031047` (IMP, PMID:17428915),
`GO:0005634`, `GO:0005737`, `GO:0043186` and `GO:0048471` (IDA/EXP from several papers), and
a block of oogenesis and oocyte-axis rows from PMID:9409682 that are fly-specific.

## Key papers

### Mouse: the knockout that everything rests on

**PMID:18694567** (Soper et al. 2008, *Dev Cell*, full text cached). Mouse *Mael* null.
Results:

- Localisation re-examined by immunofluorescence on frozen sections, fibrin-clot
  three-dimensional preparations and immunoelectron microscopy: "The combination of these
  approaches established that MAEL is a predominantly cytoplasmic protein that localizes to
  perinuclear nuage." "Round spermatids contained MAEL in the chromatoid body and in a second
  smaller nuage". "IEM revealed cytoplasmic (Figure 1M; 1N) and nuclear clusters of MAEL
  (Figure S1A)."
- **The sex-body claim is withdrawn here.** "However, MAEL was not found in the sex body
  using our or commercial anti-MAEL antibodies (Figure S4A, C)." "Furthermore, we determined
  that the anti-MAEL antibody used in the original report (Costa et al, 2006) is not specific
  to MAEL." "Collectively, these results rule out a direct role of MAEL in MSCI." This is the
  basis of the donor's `NOT|located_in GO:0001741` row, and it undermines every localisation
  in PMID:16787967, which used that antibody.
- Phenotype: no *Mael*−/− male sired progeny; post-meiotic germ cells completely absent;
  "Collectively, these findings identify abnormal chromosome synapsis as a common meiotic
  defect in Mael−/− spermatocytes and suggest a role for MAEL downstream of partner
  recognition but prior or during the initiation of synapsis."
- Transposons: "In the adult mutant testes, we observed a 100-fold increase in the levels of
  L1 expression over the wild-type (Figure 5C)." "However, digests of Mael−/− testis samples
  revealed a loss of DNA methylation in the mutant germ cells (−/− sample, Figure 5D)." "This
  result is consistent with the MAEL role in transcriptional repression of TEs by a mechanism
  that involves DNA methylation."
- The authors themselves caveat the piRNA result: "Given that Mael-deficient spermatocytes do
  not progress past mid-pachynema, lack of pachytene piRNAs could be explained by the failure
  of Mael-deficient spermatocytes to reach a pachytene-piRNA-producing stage of
  spermatogenesis." Pre-pachytene piRNAs were still made. PMID:25063675 answers this caveat
  with an allele that does reach the spermatid stage.

**PMID:20011505** (Aravin et al. 2009, *PLoS Genet*, full text cached). Defines the two
fetal germ granules and puts MAEL in one of them: "The second type of granules, piP-bodies,
harbors the MIWI2-TDRD9-MAEL module of the piRNA pathway and signature components of
P-bodies, GW182, DCP1a, DDX6/p54, and XRN1 proteins." "In contrast, MILI and MAEL failed to
co-localize (Figure 1E)" — so MAEL is **not** in the pi-body / intermitochondrial cement in
fetal gonocytes, which is why `GO:0071546` pi-body is absent from the entry and should stay
absent. Function: "Further analysis revealed that MAEL appears to specifically facilitate
MIWI2-dependent aspects of the piRNA pathway including biogenesis of secondary piRNAs, de
novo DNA methylation, and efficient downregulation of TEs." This is the donor row behind the
human `GO:0141196` and `GO:0071547` projections. The GO definition of `GO:0071547` is "A P
granule that contains the PIWIL4-TDRD9 module, a set of proteins that act in the secondary
piRNA pathway" (QuickGO, verbatim) — PIWIL4 is MIWI2, so the term was written for exactly
this granule.

**PMID:25063675** (Castañeda et al. 2014, *EMBO J*, full text cached). A 129-strain *Mael*
null that reaches spermiogenesis, so it escapes the stage-arrest confound: "We report that
immunopurified complexes of a conserved piRNA pathway protein Maelstrom (MAEL) are enriched
in MIWI (Piwi partner of pachytene piRNAs), Tudor-domain proteins and processing intermediates
of pachytene piRNA primary transcripts." "Mael 129 -null mutant testes possess low levels of
piRNAs derived from MAEL-associated piRNA precursors". The MAEL-associated proteome contains
MIWI/PIWIL1, TDRD6, TDRD4/RNF17, TDRD1, STK31/TDRD8, TDRD9 and MILI, and notably **not**
MVH/DDX4, PRMT5 or WDR77. The translation defect in spermatids is explicitly called indirect.

### Biochemistry: what the two domains do

**PMID:25807393** (Genzor & Bortvin 2015, *PLoS One*, full text cached; `full_text_available:
true`, so Results are quoted below rather than the abstract). Recombinant mouse and
*Drosophila* MAEL HMG-box domains, gel shifts with K_D determination:

- "The MAEL HMG-box domains do not bind to single stranded (ss) (S3B Fig.-mouse), dsDNA
  (Fig. 2C—mouse, S3C Fig.—Drosophila), or dsDNA methylated at CpGs (S3D Fig.—mouse)."
- "We have tested the mouse and Drosophila MAEL HMG-boxes with multiple dsDNA substrates
  containing canonical HMG-box motifs and non-canonical sequences, however we failed to
  detect complex formation under our conditions (S2 Table)."
- "Therefore, it is highly probable that the structural characteristics of the MAEL HMG-box
  domain will prevent any significant interactions in a sequence-specific manner."
- What it does bind: a single strong complex with a DNA four-way junction (K_D ≈ 14 nM) and
  structured RNA — "while we did not observe any binding of the MAEL HMG-box domain to ssRNA
  (Fig. 3A), we did detect a weak complex formation with dsRNA (Fig. 3B)", and RNA 4WJ with
  K_D 0.638 µM.
- The mouse model was built on the human NMR structure: "The predicted structure of mouse
  MAEL HMG-box domain is based on a previously obtained H-NMR structure of HMG-box domain of
  human MAEL protein (PDBID: 2cto)", and the paper's own alignment groups mouse and human
  together as the "mammalian MAEL HMG-box domain". That is the link that lets this
  biochemistry speak to the human protein.

This is the single most consequential finding for the review: `GO:0000976` transcription
cis-regulatory region binding is, in QuickGO's is_a/part_of closure, a descendant of
`GO:0003690` double-stranded DNA binding and `GO:1990837` sequence-specific double-stranded
DNA binding, and its definition is "Binding to a specific sequence of DNA that is part of a
regulatory region that controls transcription of that section of the DNA" (QuickGO, verbatim).
The only direct test of that entailment on a MAEL protein — on the mouse orthologue that is
the ISS donor for this entry, and on the fly orthologue that is the IBA seed — is negative.

**PMID:25778731** (Chen et al. 2015, *RNA*, full text cached). Crystal structure of the
Bombyx MAEL domain: a DEDD-nuclease fold with a structural Zn²⁺ held by an ECHC motif.
"Strikingly, metazoan Maelstrom orthologs across the animal kingdom lack the catalytic DEDD
residues, and as we show for Bombyx Maelstrom are inactive as nucleases." The alignment in
Fig. 2C includes human. "Finally, we show that the MAEL domain of Bombyx Maelstrom displays a
strong affinity for single-stranded RNAs. Our studies suggest that the ancient MAEL nuclease
domain evolved to function as an RNA-binding module in metazoan Maelstrom." Their composite
model again uses the human HMG box: "A composite structural model of Maelstrom created using
the MAEL domain of Bombyx Mael and the HMG box domain of human Mael (PDB: 2CTO)."

Taken with the HMG-box RNA data, this is the basis for the one NEW molecular-function row in
the review (`GO:0003723` RNA binding) and for *not* proposing any nuclease term.

### Drosophila: the source of the two transcription terms

**PMID:19758565** (Pek, Lim & Kai 2009, *Dev Cell*, abstract only). "Mael binds the miR-7
promoter and is required for the local accumulation of HP1 and H3K9me3." This in-vivo
promoter association is the `GO:0000976` IDA on fly mael and the sole seed of the human IBA
row, and it is also the observation the InterPro2GO mapping `IPR024970 → GO:0060964` encodes.
Note it is an association assay in cells, not a demonstration of direct sequence-specific
dsDNA binding, which is what PMID:25807393 tested and did not find.

**PMID:23159368** (Sienski et al. 2012, full text cached) and **PMID:30527661**
(Chang et al. 2019): fly Mael acts in the nucleus on transposon chromatin and represses
canonical Pol II transcription within bidirectional piRNA clusters. PMID:25778731 notes that
ECHC point mutants of fly Mael "fail to enter the nucleus, pointing to a structural collapse
of the protein (Sienski et al. 2012)".

### Silkworm

**PMID:35243263** (Namba et al. 2022, *iScience*, full text cached). Bombyx germ cells, cited
in the review only as cross-species corroboration on the piRNA processing row. "Here, we show
that Mael interconnects Spindle-E (Spn-E), a key piRISC biogenesis factor, with unloaded Siwi,
one of two silkworm PIWI members. Mael also assembles a subset of nuage, a non-membranous
organelle involved in piRISC biogenesis. Loss of Mael abrogated the Spn-E-Siwi interaction and
Ago3-piRISC biogenesis, but Siwi-piRISC was produced." This is the most precise statement of
where in the pathway a Maelstrom protein acts, and the bridging activity it describes has no
GO molecular-function term proposed on this family.

### Rat

**PMID:23412502** (Takebe, Onohara & Yokota 2013, abstract only). **Rat**, not human or
mouse: "Immunofluorescence staining showed that MAEL was localized in intermitochondrial
cement, irregularly-shaped perinuclear granules and satellite bodies of pachytene
spermatocytes, and in chromatoid bodies of spermatids." Also "MAEL is colocalized with MIWI
in nuage and non-nuage", and MAEL-positive granules in the neck region of late spermatids and
sperm that the authors class as non-nuage (mitochondria-associated granules, reticulated body,
granulated body). The intermitochondrial-cement result is in apparent tension with Aravin's
fetal-gonocyte finding that MAEL and MILI granules are distinct; the two are at different
stages, so they need not conflict, but it means "which nuage" is stage-dependent.

### Human

All human work is on cancer cell lines or on sperm; none of it is on germ cells in testis
under normal conditions, and none of it is in GOA.

- **PMID:19693694** (Xiao et al. 2010, abstract only) — the paper UniProt cites for tissue
  specificity. "among human tissues, MAEL is only expressed in the testis, but it is also
  expressed in various cancer cell lines"; a CpG island at −295 to +148; "Treatment with the
  demethylating agent 5'-Aza-2-Deoxycytidine significantly upregulated MAEL expression."
- **PMID:29095993** (Cheng et al. 2017, *Hum Reprod*, abstract only) — human, and the closest
  thing to germline evidence. "Experimental hypermethylation of a specific region (−131 to
  +177) of the MAEL promoter leads to decreased expression of MAEL with increased expression
  of the transposable element LINE-1 (L1)", and in 26 men with hypospermatogenesis the MAEL
  promoter methylation level tracked the severity of spermatogenic failure. This is human
  evidence that losing MAEL de-represses L1, i.e. for the transposon-silencing claim; it is
  not evidence for the DNA-methylation *mechanism* in human.
- **PMID:27926513** (Kim et al. 2017, *Oncotarget*, full text cached) — siRNA knockdown in
  human cancer lines. "We found that Mael depletion caused an increase in the expression of
  HERV-K and LINE-1 retrotransposons, LTR, ORF1 and ORF2 in all three cell lines examined,
  including HeLa, HT1080, and 293T (Supplementary Figure S3)." The mechanism they propose is
  **post-transcriptional**: "These findings suggest that Mael inhibits the activation of
  retrotransposons in cancer cells by promoting the degradation of mRNA for retrotransposable
  elements." That is a different mechanism from the germline piRNA-directed DNA methylation
  the `GO:0141196` row asserts, so it supports the general silencing claim and not that term.
- **PMID:24189637** (Yuan et al. 2014, abstract only) — human breast and colorectal lines.
  14 stress-granule components co-precipitate with MAEL, 8 confirmed by anti-tag IP;
  "Immunofluorescence analysis showed that MAEL co-localizes with the SG marker PABPC1 in SGs
  during oxidative stress." The entry carries a `CD-CODE; DEE660B4; Stress granule.` cross
  reference. **No row was added for `GO:0010494` cytoplasmic stress granule**: the only
  localisation experiment is in cell lines where this cancer/testis gene is ectopically
  expressed, part of the interaction work used tagged protein, and the paper's own framing of
  a silencing role in granules is a suggestion ("It is, therefore, suggested that MAEL may be
  involved in miRNA-mediated gene silencing in SGs"). Recorded as a suggested question
  instead, following the treatment of the ectopic Cajal-body data in `genes/human/TDRD1`.
- **PMID:36779514** (Cheng et al. 2023, *Andrology*, abstract only) — the one human result in
  the native cell type. "Abundant MAEL was expressed in spermatid and spermatozoa of the human
  testis. Remarkably, MAEL was located in the mitochondria of ejaculated sperm", by
  immunohistochemistry and immunogold staining, with knockdown in H358 cells reducing
  mitochondrial function and ATP. This is the basis of the NEW `GO:0005739` row. Caveat
  carried into the row's reason: in rat, MAEL sits in the intermitochondrial cement and in
  mitochondria-associated granules — *between* and *on* mitochondria — and the protein has no
  mitochondrial targeting sequence, so "located_in mitochondrion" from immunogold could be a
  surface pool. GPX4 and UBL4B were identified "by bioinformatics analysis" as downstream
  targets and correlate with MAEL in sperm; the abstract does not report a binding assay.
- Cancer-cell activities not annotated: lysosomal degradation of ILKAP (PMID:29371914),
  chaperone-mediated-autophagy degradation of citrate synthase and fumarate hydratase
  (PMID:36866961), transcriptional activation of PTGS2 (PMID:35740546), EMT via Snail
  (PMID:27537253 — **retracted**, see below), drug-resistance and immune-checkpoint
  phenotypes (PMID:35488386, PMID:36476246). All are in somatic tumour cells in which a
  testis-restricted gene is ectopically expressed after promoter demethylation; none has been
  shown in germ cells, and none is in GOA for any species. They are recorded as questions and
  experiments, not as annotations.

### Retraction

**PMID:27537253** (Li et al. 2016, *Int J Cancer* 139:2502-2511, "MAEL Expression Links
Epithelial-Mesenchymal Transition and Stem Cell Properties in Colorectal Cancer") was
**retracted** in 2026; the notice is PMID:42765852, DOI 10.1002/ijc.70739, published in
*Int J Cancer* 160(1):220. The notice cites image re-use reported on PubPeer, re-used GAPDH
bands relabelled as beta-actin in another paper, and "evidence of duplication and splicing in
Figures 2a and 3a", concluding that "the concerns over data handling, coupled with evidence
that the authors have re-used data in a later article, fundamentally compromises the editors'
confidence in the results in this article." The Affinage record relies on this paper twice —
in its current-model narrative ("MAEL further interacts with Snail to repress the E-cadherin
promoter and promote EMT") and as its 2016 dated finding — without flagging the retraction
(the record was generated 2026-06-10, before the notice appeared in PubMed, which explains it
but does not change what a reader of the file would conclude today). The review marks that
reference `is_invalid: true` with `correctness: DISPUTED`, and files it as an
`OUTDATED_STATEMENT` source defect against the Affinage record.

## Row-by-row reasoning (summary of the verdicts)

| Term | Rows | Verdict | Why |
|---|---|---|---|
| GO:0000976 cis-regulatory region binding | 1 IBA | REMOVE | Term entails sequence-specific dsDNA binding; mouse and fly HMG boxes tested negative (PMID:25807393). Only seed is the fly in-vivo ChIP. |
| GO:0000122 neg. reg. of Pol II transcription | 1 IBA | KEEP_AS_NON_CORE | True of the family (fly IMP; mouse L1 de-repression), but in mammals the repression runs through piRNA-directed DNA methylation, which `GO:0141196` states; MAEL is not shown to act on the Pol II machinery. |
| GO:0060964 reg. of miRNA-mediated silencing | 1 IEA (InterPro2GO) | MARK_AS_OVER_ANNOTATED | `IPR024970 → GO:0060964` encodes one fly result (miR-7). Nothing in mammals. Defect filed against INTERPRO. |
| GO:0031047 ncRNA-mediated gene silencing | 1 IEA + 1 ISS | TOO_GENERAL | `GO:0034587` and `GO:0141196` are both asserted here and both are is_a/part_of descendants of it in QuickGO. |
| GO:0034587 piRNA processing | 1 IBA + 1 IEA + 1 ISS | ACCEPT | Core. Two mouse IMPs plus the precursor-processing complexes of PMID:25063675. |
| GO:0141196 TE silencing by piRNA-directed DNAme | 1 IEA | ACCEPT | Core. Mouse IMP from PMID:20011505, with the methylation loss shown in PMID:18694567. |
| GO:0007283 spermatogenesis | 1 IBA + 1 ISS | ACCEPT | Core. Mouse null males sterile, no post-meiotic cells. |
| GO:0007140 male meiotic nuclear division | 1 IBA | KEEP_AS_NON_CORE | Required, not performed: the asynapsis follows from L1 de-repression and DNA damage; the mouse donor row is `acts_upstream_of_or_within`, the human row `involved_in`. |
| GO:0005634 nucleus | 1 IBA + 1 IEA + 2 ISS | KEEP_AS_NON_CORE | A nuclear pool is real (mouse IEM; fly IDA/EXP), but mammalian MAEL is "predominantly cytoplasmic" and no nuclear activity is shown outside fly. |
| GO:0005737 cytoplasm | 1 IEA + 2 ISS | TOO_GENERAL | `projects/CYTOPLASM.md`; piP-body, chromatoid body, P granule and perinuclear region are all asserted, all `located_in`, all QuickGO descendants of cytoplasm. |
| GO:0071547 piP-body | 1 IBA + 1 IEA + 1 ISS | ACCEPT | Core location. Mouse IDA; the term's definition names the module MAEL belongs to. |
| GO:0033391 chromatoid body | 1 IEA | ACCEPT | Core location. Independent of the discredited antibody: PMID:18694567 and rat PMID:23412502 both see it. |
| GO:0043186 P granule | 1 IEA + 1 ISS | ACCEPT | True and informative — a named germ granule, not a vague class — but kept out of `core_functions.locations` because piP-body, its QuickGO descendant, is there. |
| GO:0048471 perinuclear region of cytoplasm | 1 IEA | KEEP_AS_NON_CORE | Positional descriptor; true (mouse IDA) and as precise as the assay, but the granule terms carry the claim. |
| GO:0001741 XY body | 1 IEA | REMOVE | The donor carries a `NOT` row for this very term from PMID:18694567, which also shows the antibody behind the positive row was non-specific. |
| GO:0000785 chromatin | 1 IEA | MARK_AS_OVER_ANNOTATED | Rests only on PMID:16787967, i.e. the non-specific antibody. |
| GO:0030849 autosome | 1 IEA | MARK_AS_OVER_ANNOTATED | Same. |
| GO:0003723 RNA binding | — | NEW (ISS) | Mouse HMG box binds structured RNA, Bombyx MAEL domain binds ssRNA strongly, and the entry would otherwise have no MF at all. |
| GO:0005739 mitochondrion | — | NEW (IDA) | Immunogold on human ejaculated sperm, PMID:36779514. Non-core. |

### Duplicate ISS rows — collapsed, not filed as a defect

`MAEL-goa.tsv` has two `located_in GO:0005634` ISS rows (dated 20191110 and 20090216) and two
`located_in GO:0005737` ISS rows (same two dates), all from `UniProtKB:Q8BVN9` under
`GO_REF:0000024`. They are not byte-identical (the DATE column differs), and the donor holds
two independent IDA rows for nucleus (PMID:16787967, PMID:18694567) and four experimental rows
for cytoplasm (three IDA, one EXP), so
each pair is most simply read as one transfer per donor annotation rather than a curator slip.
Following the batch-3 ruling, the review gives each pair one verdict, says so in the second
row's reason, and files **no** `DUPLICATE_ASSERTION` defect.

## Curation gaps (not knowledge gaps — nobody needs an experiment for these)

- Mouse Mael (UniProtKB:Q8BVN9) has no molecular-function annotation other than an IBA
  `GO:0000976` row and sixteen bare protein-binding IPI rows, although PMID:25807393 measured
  nucleic-acid binding of its HMG box directly. The NEW `GO:0003723` row here is therefore an
  ISS inference from the donor's experimental data rather than a transfer of an annotation the
  donor holds, which is the settled convention for this case.
- The donor's positive `GO:0001741` row (IDA, PMID:16787967, UniProt) still stands beside its
  own `NOT` row from PMID:18694567. Resolving that pair at UniProt would stop the Ensembl
  projection regenerating the human row.
- No human MAEL paper is cited by any GOA row, although the nine cited in this review exist,
  and more besides. `GO_REF:0000107`
  regenerated the Ensembl block on 2026-07-24 and `GO_REF:0000120` on 2026-07-27, both after
  every paper above was published.

## Open questions

Written up as `suggested_questions` and `suggested_experiments` in the review. In short:
does human MAEL bind RNA; is the sperm-mitochondrial pool inside the organelle or on its
surface; which isoform is the one overexpressed in tumours and does it still have an HMG box;
are the tumour-cell activities (CMA cargo loading, PTGS2 activation, stress granules) a second
genuine function of the same protein or an artefact of ectopic expression; and should the
fly-derived `IPR024970 → GO:0060964` mapping be narrowed to Diptera.
