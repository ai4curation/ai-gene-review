# GPR176 (human, UniProtKB:Q14439) — research notes

Reviewer notes for the GO annotation review. Entry version 170 (4 November 2026),
sequence version 1, 515 residues, 56998 Da (read off the SQ line of
`GPR176-uniprot.txt`). HGNC:32370, chromosome 15, three annotated isoforms
(Q14439-1 displayed, -2 VSP_058845, -3 VSP_058846). PANTHER family PTHR22752,
subfamily PTHR22752:SF1.

## 1. What the gene is

GPR176 (originally HB-954) is an orphan class A (rhodopsin-like) G
protein-coupled receptor. It was cloned from a human fetal brain cDNA library by
degenerate PCR against conserved GPCR motifs, using a rat brain clone (RBU-15) as
probe [source: PMID:7893747 "Next, we isolated a full-length cDNA clone, designated as HB-954, from a human fetal brain library, using RBU-15 as a probe."]. That paper established only the
sequence and a two-tissue northern blot
[source: PMID:7893747 "Northern blot analysis revealed that the gene was expressed in the brain and spleen."], and explicitly noted that no close relative existed
[source: PMID:7893747 "The protein products of RBU-15 and HB-954 likely belong to a distinctive subfamily, because no receptors in the superfamily were found to be closely related to them."]. It predicted the features the UniProt entry still
carries: four N-terminal glycosylation sequons, seven transmembrane helices and a
large (~195-residue) cytoplasmic C-terminal tail
[source: PMID:7893747 "The deduced amino acid sequence of HB-954 contained four putative glycosylation sites in the N-terminal part, seven transmembrane domains, and a large cytosolic domain in the C-terminal part."].

The receptor is still formally an orphan. The 2026 IUPHAR review of class A
orphan GPCRs lists it with no agonist and summarises its coupling as contested
[source: PMID:42269381 "Reported to couple constitutively to Gi,80 to Gz in the suprachiasmatic nucleus207 and to Gs in colorectal cancer cells208"].

## 2. The core mechanism (Doi et al. 2016, PMID:26882873) — all mouse

This is the paper behind every functional annotation on the mouse entry, and
therefore behind every transferred row on the human one. **Every construct in it
is mouse Gpr176**: the Methods state "a pcDNA5/FRT vector (Life Technologies)
containing the untagged full-length coding sequence of the mouse Gpr176
(NM_201367)". The human protein is not assayed anywhere in it; Flp-In TREx293 and
293T are human host cells only.

What it shows:

- Gpr176 is the most SCN-enriched of 23 orphan GPCRs screened; knockouts of
  Gpr176, Gpr19 and Calcr were made and only Gpr176 changed the period
  [source: PMID:26882873 "Gpr176-deficient mice exhibited a significantly shorter circadian period compared with wild-type littermate mice"].
- The phenotype is in the SCN oscillator itself, not only in behaviour: Per1-luc
  SCN slices from knockouts run short while lung slices do not
  [source: PMID:26882873 "the short-period phenotype of behaviour is thus ascribable to the SCN"].
- Agonist-independent constitutive repression of cAMP: induction of Gpr176 blunts
  both Vip-stimulated and forskolin-stimulated cAMP, and does so without Vipr2
  [source: PMID:26882873 "Gpr176 exhibited similar basal activity when expressed alone in Flp-In TREx293 cells without concomitant expression of Vipr2"]. No effect on
  IP1 [source: PMID:26882873 "induction of Gpr176 did not bring about any significant change in inositol phosphate IP1 formation"], so the output is cAMP-specific.
- The transducer is Gz, not canonical Gi. Pertussis toxin does not block it
  [source: PMID:26882873 "Gpr176 still had an essentially unimpaired capacity to reduce cAMP accumulation even after PTX treatment"]; two independent Gz siRNA pools
  abolish it [source: PMID:26882873 "both siRNAs against Gz abrogated Gpr176 activity, while negative control (NC) siRNA did not"]; RGSZ1 and dominant-negative Gz
  abolish it; and in Gz-free NIH3T3 cells the activity appears only when Gz is
  reintroduced.
- The DRYxxV motif is required: mouse V145R expresses normally but is inactive
  [source: PMID:26882873 "mutant Gpr176 did not yield any noticeable reduction of cAMP"].
  **Numbering**: mouse Q80WT4 is D140-R141-Y142-Y143-S144-**V145**; the same
  valine in human Q14439 is **V146** (D141-R142-Y143-Y144-S145-V146), checked
  against both SQ sequences. Both proteins are 515 residues but the motif sits one
  position apart. Recorded as a structured `residue_mappings` entry on the finding.
- In vivo confirmation: SCN cAMP content rises in the knockout
  [source: PMID:26882873 "we observed that the deletion of Gpr176 leads to increased cAMP content in the SCN"].
- Localisation (mouse protein in human cells): [source: PMID:26882873 "Confocal microscopy revealed markedly increased plasma membrane-localized immunofluorescence of Gpr176 in induced cells."]
- The Discussion ties the mouse work back to the human clone
  [source: PMID:26882873 "Gpr176 is an evolutionally conserved, vertebrate class A orphan GPCR, initially cloned by Hata et al.37 from a human brain cDNA library."]

Gpr176 is **not** a light-input receptor: phase resetting is normal in the
knockout (Supplementary Fig. 1), which the follow-up paper restates
[source: PMID:35908898 "Gpr176-/- animals display a shortened circadian period in constant darkness but their phase-resetting responses to light are normal"]. A triple
Nmu/Nms/Gpr176 knockout does show enhanced light resetting, so the receptor sits
in a circuit with those neuropeptides, but the effect needs all three genes gone.

## 3. The one paper with human-protein data (PMID:32157140)

This matters for the review because it is the only study that assays **human**
GPR176, and nothing in GOA records it. Its main body is mouse (N4, N11, N17, N26
mapped individually; non-glycosylated mutants retained in the ER; PNGase F
treatment of intact cells leaves activity intact, so glycosylation is needed for
expression, not for the intrinsic activity
[source: PMID:32157140 "deglycosylated Gpr176 still had an essentially unimpaired ability to reduce cAMP accumulation"]). Figure 6 then repeats the key experiments on
hGPR176:

- Human GPR176 is N-glycosylated
  [source: PMID:32157140 "recombinant hGPR176 protein expressed in Flp-In T-REx 293 cells displayed an apparent molecular mass of ~75 kDa and was downshifted to ~50 kDa after PNGase F treatment"].
- Human sequons are N4, N11, N17, **N27** (not N26, which is the mouse position),
  and there is no ECL3 sequon in human
  [source: PMID:32157140 "Human GPR176 (hGPR176) has four conserved triplet sequences (N-X-S, X ≠ P) at its N-terminal extracellular region, but not in ECL3"]. This
  matches the four CARBOHYD features at 4, 11, 17 and 27 in `GPR176-uniprot.txt`.
- **Human GPR176 has constitutive cAMP-repressive activity in cells**
  [source: PMID:32157140 "simultaneous mutation of the four conserved asparagine residues (N4Q;N11Q;N17Q;N27Q), i.e., the human version of N-ter mut, led to an attenuation of protein expression (Fig. 6C,E) as well as reduced total cAMP-repressive activity in the cells"]. Figure 6D/F are GloSensor traces of doxycycline-induced
  versus uninduced WT hGPR176 cells, i.e. the human receptor lowers
  forskolin-stimulated cAMP.
- Five rare non-synonymous SNPs at the sequons (N4D, N4S, S13G, N17T, N17K) were
  made; N4S and S13G reduce both expression and activity, N4D reduces activity.

Per the batch policy this is cited on the **existing** GO:0007193 and GO:0004930
rows rather than added as new rows. Note that the ER retention is a property of
the non-glycosylated mutants, not of wild-type receptor, so no ER annotation
follows (projects/ORGANELLES.md: transit or retention of a mutant is not
residence).

## 4. The cAMP-direction conflict

Two human cancer papers report the **opposite** sign.

- [source: PMID:36905238 "cAMP levels were significantly decreased by GPR176 depletion but increased by GPR176 upregulation"] in colorectal cancer cells, with GNAS (Gs
  alpha) as the transducer [source: PMID:36905238 "A Co‐IP assay confirmed the interaction between GPR176 and GNAS in CRC cells"], plus tagged co-IP in 293T and a homology
  model placing the contact in TM3–ICL2. The paper's own Introduction states the
  opposite direction as established background
  [source: PMID:36905238 "GPR176 has agonist‐independent constitutive activity, which allows it to reduce the synthesis of cAMP without ligand involvement."], and it
  never reconciles the two.
- PMID:40578589 (abstract only) extends the same GPR176/GNAS axis to
  pre-metastatic niche formation in CRC liver metastasis.

Against this: the SCN work is mechanistically far tighter (PTX insensitivity, two
siRNA pools, RGSZ1, dominant-negative Gz, a Gz-null cell line reconstituted with
Gz, in vivo SCN cAMP), and the human-protein assay in PMID:32157140 also gives
cAMP **repression**. IUPHAR records the conflict without resolving it (quoted in
§1). The localisation reported in the CRC paper is not a surface pool either
[source: PMID:36905238 "Immunofluorescence (IF) colocalization analysis indicated a fair uniformity of protein distribution in CRC cells"].

Curation consequence: GO:0007193 (adenylate cyclase-inhibiting) is kept and
GO:0007189 (adenylate cyclase-activating) is **not** proposed. PAINT has already
separated the two: in `interpro/panther/PTHR22752/PTHR22752-paint.tsv`,
GO:0007189 sits at PTN004562730 (taxon:7711) seeded by mouse Gpr161, human GPR161
and a zebrafish gpr161, while GO:0007193 sits at PTN008581110 seeded by mouse
Gpr176. GPR176 is not under the GO:0007189 node and should not be.

I also decided **not** to propose GO:0001965 G-protein alpha-subunit binding from
the GNAS co-IPs. The binding is real as measured, but the only MF this review
asserts (GO:0004930) already means the receptor couples to a heterotrimeric G
protein, and naming GNAS specifically would import the contested arm of the
conflict above as a curated fact. Raised as a `suggested_questions` entry instead.

## 5. Ligand status

The receptor remains an orphan, but an activating activity now exists. The
published GzESTY paper (PMID:40374633, which supersedes the bioRxiv preprint the
Affinage record cites) detects receptor-dependent activation from mouse brain
extract [source: PMID:40374633 "we detected a consistent activation of orphan receptors GPR37 and GPR176 suggesting a significant presence of their endogenous ligands in the mouse brain"], and states the coupling framing
[source: PMID:40374633 "Both these orphan GPCRs are expressed in the brain, and they are reported to couple to heterotrimeric G proteins of the Gi/o/z family, but their endogenous ligands have not been identified or agreed upon"]. The species of the
GPR176 construct is **not stated** in that paper's DNA-constructs section (GPR176
is not in its listed plasmid provenance), so I have not attributed it to either
species. The signal needed a microwaved supernatant fraction, which suggests a
small or heat-stable molecule.

This matters for the ontology: GO:0007193's own definition does not require a
ligand, but its parent GO:0007186 defines the pathway as "initiated by a ligand
binding to its receptor" (QuickGO). A constitutively active orphan receptor sits
awkwardly under that definition. Raised as a question.

## 6. Other contexts (none annotated)

- Fibrosis: Gpr176 is induced in activated hepatic stellate cells and knockdown
  reduces fibrogenic markers (PMID:38694958, mouse HSCs and precision-cut liver
  slices, plus Gpr176 knockout mice in CCl4 and BDL models); and GPR176 promotes
  fibroblast-to-myofibroblast transition across lung, kidney, liver and heart,
  with siRNA knockdown in **rat** renal fibroblasts reducing TGFβ1-induced αSMA,
  fibronectin and collagen (PMID:39047914, abstract only).
- Cancer: colorectal (PMID:36905238, PMID:40578589), esophageal via E2F4 and
  ferroptosis resistance (PMID:42253509), and, outside the Affinage set, gastric
  (PMID:41574720, PMID:40689396), ovarian (PMID:38835234) and osteosarcoma
  (PMID:41969458). All are expression/knockdown phenotypes in transformed cells.
- Cortex: Gpr176 is expressed mainly in PV+ interneurons of the mouse
  orbitofrontal/prefrontal cortex and constrains their firing output
  (PMID:41188983).

None of these yields a process term for this review. The fibrosis and tumour
phenotypes are downstream consequences of altered cAMP tone in a particular cell
type; the participation test in CLAUDE.md is not met (GPR176 does not carry out a
step of collagen deposition, mitophagy or ferroptosis), and the evidence is
rodent or transformed-cell knockdown.

## 7. Evidence directly against the chemical-synaptic-transmission annotation

GOA carries `GO:0007268 chemical synaptic transmission` as a TAS from
PMID:7893747 (assigned_by PINC, 2003-09-04), and `GO:0045202 synapse` as an
ECO:0000364 logical inference from it (GO_REF:0000108, WITH/FROM `GO:0007268`;
ECO:0000364 is "evidence based on logical inference from manual annotation used
in automatic assertion", checked in OLS).

PMID:7893747 contains no synaptic experiment and no synaptic claim in its
abstract — it is a cDNA cloning note whose only functional data is a two-tissue
northern blot. The cached record has `full_text_available: false`, so a
`full_text_request` is attached rather than asserting that no author statement
exists anywhere in the five pages.

Corroborating, in mouse: [source: PMID:41188983 "We found knockdown of Gpr176 change neither excitatory"] nor inhibitory spontaneous synaptic currents in PV+
interneurons, and the E/I ratio was unchanged; the phenotype was purely in
intrinsic membrane properties. No synaptic localisation of GPR176 has been
reported in any species.

Both rows are therefore `MARK_AS_OVER_ANNOTATED` rather than `REMOVE`: CLAUDE.md
is explicit that a TAS faulted because the paper "does not assay" the process is
a query at most when the full text has not been read.

## 8. Propagation: the three IBA rows

`interpro/panther/PTHR22752/PTHR22752-paint.tsv` (committed seed export; PANTHER
is unreachable here, so `just phylo` could not be run and no `GPR176-phylo.yaml`
exists). Compared item by item against the GOA rows:

| Row | Node | Extract seeds | GOA WITH/FROM (minus node id) | Extract date | Row DATE |
|---|---|---|---|---|---|
| GO:0004930 | PTN002733799 | MGI:MGI:2685054, MGI:MGI:2685858, UniProtKB:Q8N6U8 | identical | 20260529 | 20260529 |
| GO:0005886 | PTN002733834 | MGI:MGI:2685858 | identical | 20201016 | 20201016 |
| GO:0007193 | PTN008581110 | MGI:MGI:2685858 | identical | 20250627 | 20250627 |

So the extract neither adds nor drops a seed and does not post-date any of the
three rows.

Seed identities, resolved rather than assumed:

- MGI:MGI:2685858 = mouse **Gpr176** (NCBI Gene 381413, esummary) — the gene's
  one-to-one orthologue, 515 residues, same PANTHER subfamily SF1
  (`PTHR22752-entries.csv`). It carries GO:0004930 IDA, GO:0005886 IDA,
  GO:0007186 IMP, GO:0048512 IMP and GO:0007193 IMP/IBA in QuickGO, all from
  PMID:26882873. Its appearance in its own clade's WITH/FROM is the expected
  marker of experimental grounding, not circularity.
- MGI:MGI:2685054 = mouse **Gpr161** (NCBI Gene 240888) — a **paralogue**
  (PTHR22752:SF10).
- UniProtKB:Q8N6U8 = human **GPR161** (EBI proteins API) — also a **paralogue**.
- MGI:MGI:3525078 = mouse **Gpr62** (NCBI Gene 436090) — a paralogue; it appears
  only in the extract's GO:0007186 seed list, which has no corresponding IBA row
  on this entry.

Two observations worth passing upstream rather than acting on:

1. The extract carries a GO:0007186 IBD at PTN002733799 dated 20260828 with seven
   seeds. There is no GO:0007186 IBA row on this entry; the newest row in
   `GPR176-goa.tsv` is dated 20260727, so the extract post-dates this GOA
   snapshot. Not a defect.
2. The extract records PTN008581110's taxon as `taxon:6072` (Eumetazoa, checked
   in NCBI Taxonomy). If that is the clade below the node, a single mouse seed is
   propagating an adenylate-cyclase-inhibiting pathway term across the whole of
   PTHR22752, which would reach the invertebrate aminergic receptors sitting under
   PTN002798190. This review does **not** dispute the human row — human GPR176
   descends directly from the mouse orthologue that seeds the node — but the node's
   depth is a question for PAINT, recorded in `suggested_questions`. There is no
   family review under `interpro/panther/PTHR22752/`, so there is no
   FAMILY_GENE_DISAGREEMENT risk and no family-scoped verdict to contradict.

## 9. The ISS rows and their donor

Five ISS rows, all GO_REF:0000024 with WITH/FROM `UniProtKB:Q80WT4`:
GO:0005886 ×2 (20170311, 20170209), GO:0004930, GO:0007186, GO:0048512. Queried
in QuickGO, **the donor carries every one of these terms**, each experimentally
from PMID:26882873. ISO (ECO:0000266) would therefore fit these rows as well as
ISS (ECO:0000250); ISS is kept because GO_REF:0000024 is UniProt's own
curator-judged similarity transfer and recoding it is a resource-level decision,
not a defect in the claim.

The two GO:0005886 ISS rows differ only in date. The donor does have two
plasma-membrane rows (an IDA from PMID:26882873 and an IEA from the SL-0039
keyword), so one transfer per donor annotation is the likely explanation rather
than a curator slip; filed as a SUSPECTED DUPLICATE_ASSERTION with
`requested_change: CHECK`, and collapsed in this review by giving both rows the
same verdict.

## 10. Reactome

Three plasma-membrane TAS rows cite R-HSA-379044, R-HSA-744886 and R-HSA-744887.
All three cached entries were read. Each is an event of the Gs branch:
"Liganded Gs-activating GPCR acts as a GEF for Gs", "The Ligand:GPCR:Gs complex
dissociates" and "Liganded Gs-activating GPCRs bind inactive heterotrimeric Gs",
the last of which says [source: Reactome:R-HSA-744887 "The role of the guanine nucleotide-binding protein G alpha-s subunit (G alpha-s) (Kozasa T et al, 1988) is to activate adenylate cyclase"]. The UniProt entry's cross-reference confirms
the placement: `DR Reactome; R-HSA-418555; G alpha (s) signalling events.`

The plasma-membrane claim these rows carry is right, so the rows stand. The
**placement** is the problem: GPR176 is a constitutively active, Gz-coupled
receptor that lowers cAMP, which is the opposite of the pathway it has been filed
under. Filed as a SUSPECTED defect against Reactome with `requested_change:
CHECK` on each of the three events, because one human paper does report Gs
coupling in colorectal cancer and the cached Reactome entries are
summary-only — they carry no participant list, so whether GPR176 is a declared
participant of each event could not be verified here (reactome.org is blocked).
R-HSA-418555 has no cached file and nothing is quoted from it.

## 11. The Affinage record

`uniprot_accession: Q14439` in its front matter, and all nine resolvable PMIDs
resolve to papers about GPR176 (titles checked individually in Europe PMC), so
the record is genuinely about this gene — the accession mix-up seen elsewhere in
this batch does not apply here. Its narrative is a fair precis of the corpus and
its dated findings are individually accurate. Nothing in it carries a claim that
the primary sources do not, so **it is cited nowhere in the review**; that is a
deliberate outcome, recorded in its `reference_review`. Four defects filed:

1. `PMID:bio_10.1101_2024.07.26.605282` is a malformed identifier for a preprint
   that has since been published as PMID:40374633 (Nat Commun 2025).
2. `molecular_activity` grounding includes `GO:0098772 molecular function
   regulator activity`, which is the wrong branch: QuickGO defines a molecular
   function regulator as acting on a target "via non-covalent binding that does
   not result in covalent modification to the target", and GO:0098772 is not an
   is_a/part_of ancestor of GO:0004930 (checked in QuickGO), whereas GO:0060089
   is.
3. The narrative presents cAMP repression via Gz and cAMP/PKA activation via GNAS
   as one coherent model, without noting that they are opposite directions of the
   same output.
4. `partners` lists GNAS only, omitting GNAZ, for which the evidence is far
   stronger.

It also says "prefrontal cortex" where PMID:41188983's title says orbitofrontal
cortex; the paper's own abstract says prefrontal cortex too, so this is not filed.

## 12. Comparator check before declining a circadian regulation term

Mouse Gpr176 carries `GO:0048512 circadian behavior` (IMP), which transfers to the
human entry by ISS and by Ensembl orthology. The SCN-slice result is a property of
the molecular oscillator rather than of behaviour, so `GO:0042752 regulation of
circadian rhythm` looked like a gap. The comparator check settles it the other
way. GO:0042752 returns 713 annotations for taxa 9606 and 10090 (exact term, not
descendant-inclusive), so the query can return positives. The three closest
same-role comparators were then queried by accession: mouse Vipr2 (P41588, the
receptor whose knockout disrupts the same clock and the genetic partner in the
Gpr176 paper), mouse Adcyap1r1 (P70205) and mouse Gnaz (O70443, the transducer
GPR176 acts through), plus human VIPR2 (P41587). Each one's complete annotation
set came back on a single page — 23, 37, 33 and 28 rows against a limit of 200,
so the lists are complete and not truncated — and the check was made against the
whole 46-term is_a/part_of descendant closure of GO:0048511 rhythmic process,
not only against the nine circadian terms by name. **None of the four carries any
rhythmic-process descendant at all.** Run the same way, mouse Gpr176 (Q80WT4, 14
rows) carries GO:0048512. The absence is a convention, not an oversight: GO
annotates the clock components and not the SCN receptors and transducers that
tune them. No new term proposed.

I also considered and declined `GO:0030818 negative regulation of cAMP
biosynthetic process`. It is neither an is_a/part_of ancestor nor a descendant of
GO:0007193 (QuickGO), so the flat redundancy bar does not forbid it, but
GO:0007193's definition already contains "a subsequent decrease in the
intracellular concentration of cyclic AMP (cAMP)", so a second row would
double-count one measurement.

## 13. Curation gaps (not knowledge gaps)

- No human experimental row exists anywhere in GOA for GPR176, although
  PMID:32157140 assayed the human protein. A human IDA for GO:0007193 and
  GO:0004930 is warranted. Per batch policy this review cites the paper on the
  existing rows rather than adding duplicate NEW rows.
- The UniProt entry cites no functional paper at all: its six references are
  sequencing submissions. PMID:32157140 and PMID:26882873 are both absent. Filed
  as a MISSING_STATEMENT defect against UniProt.
- The mouse entry Q80WT4 has no `GO:0042752`-type row and no glycosylation
  annotation from PMID:32157140 either.

## 14. Genuine knowledge gaps

- The endogenous ligand. An activating activity is present in microwaved mouse
  brain extract (PMID:40374633) and nothing more is known: not its chemical
  class, not its source, not whether the same activity exists in human tissue.
- The transducer in non-neuronal cells. Gz is brain-enriched; GPR176 is expressed
  in blood vessel and brain (UniProt HPA cross-reference: "Tissue enhanced (blood
  vessel, brain)") and is induced in fibroblasts and tumours, where the reported
  coupling is to Gs. Whether the receptor switches transducer by cell type, or
  whether one of the two reports is an artefact of overexpression, is open.
- The 195-residue cytoplasmic tail (residues 321-515) has no assigned function and
  no identified partner.
