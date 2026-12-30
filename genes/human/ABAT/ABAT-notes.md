# ABAT (GABT_HUMAN, UniProtKB:P80404) review notes

Human 4-aminobutyrate aminotransferase (GABA transaminase / GABA-T). (First pass, 2026-07; superseded where the 2026-11 section below differs.) Grounded in the UniProt entry, GOA TSV,
and cached publications.

## Core biology (verified)

- **Enzyme**: 4-aminobutyrate aminotransferase, mitochondrial (EC 2.6.1.19), a
  pyridoxal-5'-phosphate (PLP)-dependent, class-III aminotransferase. It catalyses the
  first step of GABA degradation (the GABA shunt): transamination of GABA
  (4-aminobutanoate) with 2-oxoglutarate to succinate semialdehyde + L-glutamate
  [UniProt P80404 CATALYTIC ACTIVITY, Rhea:RHEA:23352, EC 2.6.1.19; Reactome R-HSA-916855].
- **Second activity**: also acts as (S)-3-amino-2-methylpropionate:2-oxoglutarate
  transaminase (EC 2.6.1.22; L-beta-aminoisobutyrate -> methylmalonate semialdehyde),
  linking to pyrimidine/thymine catabolism. In human this is by-similarity/ISS
  (ECO:0000250|UniProtKB:P50554), not directly assayed in the cached human papers.
  UniProt FUNCTION: "Catalyzes the conversion of gamma-aminobutyrate and
  L-beta-aminoisobutyrate to succinate semialdehyde and methylmalonate semialdehyde,
  respectively." Can also convert delta-aminovalerate and beta-alanine (By similarity).
- **Cofactor**: PLP covalently bound at Lys357 (Schiff base); also binds a [2Fe-2S]
  cluster per homodimer (UniProt COFACTOR; BINDING 163/166; metal-binding & iron-sulfur
  keywords).
- **Subunit**: homodimer, disulfide-linked via Cys321 [PMID:15528998].
- **Localisation**: mitochondrion / mitochondrial matrix (UniProt SUBCELLULAR LOCATION;
  Reactome R-HSA-916855 "The reaction takes place in the mitochondrial matrix").
- **Tissue**: liver > pancreas > brain > kidney > heart > placenta [PMID:7851425].
- **Disease**: GABA-transaminase deficiency (GABATD, MIM:613163), autosomal recessive
  epileptic encephalopathy: psychomotor retardation, hypotonia, hyperreflexia, lethargy,
  refractory seizures, EEG abnormalities; elevated GABA. Variant R220K reduces Vmax to
  ~25% of WT [PMID:10407778].

## Evidence per cited publication

- **PMID:10407778** (Medina-Kauwe 1999, review) — IDA GO:0034386 (transaminase activity)
  + GABATD R220K variant. Abstract: "an inborn error of GABA degradation"; recombinant
  R220K enzyme "Vmax was reduced to 25% of wild-type activity." Supports MF (transaminase
  activity) and disease.
- **PMID:15528998** (Yoon 2004) — IDA. Cys321 disulfide crosslink; WT active, mutants
  inactive. Abstract: "converts the major inhibitory neurotransmitter GABA to succinic
  semialdehyde"; homodimer disulfide-linked. Supports MF (contributes_to transaminase
  activity, dimer), GABA shunt (GO:0006540), and the 4-aminobutyrate transaminase complex
  (GO:0032144, part_of).
- **PMID:15650327** (Kim 2004) — IDA GO:0030170 (PLP binding). Lys357 essential for
  catalysis and PLP binding; mutants lacked 330/415 nm PLP absorption bands. Supports PLP
  binding.
- **PMID:34800366** (Morgen/MitoCoP 2021) — HTP GO:0005739 (mitochondrion). High-confidence
  human mitochondrial proteome; ABAT is one of the MitoCoP proteins (supplementary tables;
  not named in body text). Supports mitochondrial localisation.
- **Reactome:R-HSA-916855** — TAS GO:0005759 (mitochondrial matrix). "GABA and
  2-oxoglutarate (2OG) are converted to succinate semialdehyde (SUCCSA) and L-glutamate
  (L-Glu) by 4 aminobutyrate aminotransferase (ABAT). The reaction takes place in the
  mitochondrial matrix."

## GOA review disposition summary

Core: MF transaminase activity (GO:0034386, IDA x2 + IEA), PLP binding (GO:0030170, IDA +
IEA + IBA), GABA catabolic process (GO:0009450 IBA) / GABA shunt (GO:0006540 IDA),
mitochondrion/matrix localisation (multiple), 4-aminobutyrate transaminase complex
(GO:0032144, part_of, IDA). Secondary MF (S)-3-amino-2-methylpropionate transaminase
(GO:0047298) kept (real EC 2.6.1.22 activity), not core in human.

Over-annotation / non-core: the large Ensembl-Compara (GO_REF:0000107, ECO:0000265) block
of rodent-ortholog phenotype/behaviour BP terms (response to hypoxia/iron/nicotine/
cocaine/ethanol/xenobiotic, copulation, locomotory/exploration behaviour, cerebellum
development, regulation of insulin/dopamine/prolactin/aspartate secretion, blood pressure,
uterine contraction, heat generation, inhibitory postsynaptic potential, dopamine
metabolic process, nervous system process). These are downstream physiological/behavioural
consequences of GABA metabolism transferred from mouse/rat orthologs, not molecular
functions of the human protein — MARK_AS_OVER_ANNOTATED (kept, not removed, per policy on
IEA orthology transfer that is biologically plausible but too indirect). "nervous system
process" (GO:0050877) ISS + IEA is the least indirect but still a high-level BP consequence
-> KEEP_AS_NON_CORE.

GO:0032145 succinate-semialdehyde dehydrogenase binding (ISS) — GABA-T and SSADH act
sequentially in the GABA shunt and are reported to interact; keep as non-core supporting
MF (bare-binding-avoidance does not apply: this is a specific named binding partner, not
generic "protein binding").

## 2026-11 full re-review (session journal)

Scope: complete re-review of every GOA row from a freshly fetched GOA/UniProt record, a
literature search of my own, a reproducible variant-on-structure analysis
(`ABAT-bioinformatics/`), review of the two mouse GO-CAMs that contain Abat, an update of the
PTHR43206 family review and of `modules/gaba_shunt.yaml`.

Deep research: Falcon and Perplexity are not installed in this environment ("Provider 'falcon'
not available. Available: asta, openscientist, claude_code"). `ABAT-deep-research-asta.md` was
generated but returned unrelated papers and is not used. OpenScientist deep research and two
OpenScientist hypothesis jobs were launched (see the end of this file for their status).

### Conclusions that changed or were added

1. **Mechanism of disease is loss of function.** Patient alleles are null (nonsense, frameshift,
   splice, exon and gene deletions) or hypomorphic missense; inheritance is recessive; gnomAD shows
   that heterozygous loss is tolerated (pLI ~0, LoF o/e 0.70, about 1 carrier in 5,455, no LoF
   homozygotes). Nothing supports gain of function or a dominant-negative class.
2. **Three structural classes of missense variant** (pig GABA-AT 1OHV projected on human
   numbering): active site (Arg220Lys, Gln296His), dimer interface (Arg377Trp, and ClinVar
   Asp237Asn on the other side of the same inter-subunit salt bridge) and buried fold positions
   (Pro152Ser, Leu211Phe, Phe213Cys, Gly465Arg/Asp, Leu478Pro). Arg92Gln fits none.
3. **Cys321 does not form an interchain disulfide** in the dimer structure (SG-SG 37.6 A, buried).
   The subunits are bridged by a [2Fe-2S] cluster on Cys163/Cys166. Recorded as a UniProt source
   defect (PROBABLE, CHECK) on the GO:0032144 row; the homodimer annotation itself is accepted.
4. **"Arg497His" (PMID:30644311, the first adult survivors) is p.Thr477= on the canonical
   protein** (c.1431G>A on MANE ENST00000268251; missense only on ENST00000569156). No GABA was
   measured in that family. The adult-survival phenotype should not be attributed to ABAT
   deficiency on present evidence.
5. **The mtDNA / nucleoside-salvage role is not established.** No direct assay; one laboratory;
   patient fibroblast mtDNA 44-82% of control (not in the diagnostic depletion range). Recorded as
   a knowledge gap, not as an annotation. GOA does not carry it either.
6. **Numbering.** Pig structures use mature numbering (human = pig + 28). The exon 4 deletion is
   c.199_316del, p.Asn67Valfs*8; "c.199-231del" in the text of PMID:27903293 is a slip.
8. **Corrections after cross-checking with the dismech curation session (2026-11-28).**
   (a) Gly106Ser (c.316G>A, PMID:33768830) changes the last base of coding exon 4 and the paper
   itself says it "alters the wildtype splice donor"; it is classed with the splice alleles, not as
   a fold missense. (b) The c.1431G>A change is in gnomAD v4 (allele count 158, no homozygotes),
   listed under the non-canonical transcript as p.Arg497His; my first pass wrongly reported it
   absent because the lookup was restricted to the MANE transcript. (c) UniProt VAR_008883 says
   Arg220Lys gives a "25% reduction"; the paper says Vmax was reduced to 25% of wild type
   (source defect recorded). (d) UniProt marks PLP-binding residues 164-165 as "in other chain";
   relative to the Schiff-base Lys357 they are in the same subunit and 380-381 come from the
   partner (source defect recorded, CHECK).
9. Phe480Cys (c.1439T>G), homozygous in one family of a consanguineous-family cohort
   [source: PMID:39281811 "ABAT (c.1439 T > G; p.Phe480Cys)"], added to the variant inputs: fully buried
   (accessibility 0.01), no GABA or enzyme confirmation, so of uncertain significance.
7. A T-cell-specific Abat deletion exists in mouse (PMID:36192601; the paper behind the mouse
   GO-CAM IMP rows): GABA is diverted into the TCA cycle through ABAT in TH17 cells. No germline
   knockout phenotype paper was found.

### Annotation dispositions

- ACCEPT: GO:0034386 (IDA x2, IEA), GO:0030170 (IDA, IBA, IEA), GO:0009450 (IBA), GO:0006540
  (IDA, IEA), GO:0005759 (IEA, TAS), GO:0005739 (IBA, IDA x2, HTP, ISS; root organelle term kept
  beside the matrix rows), GO:0032144 (IDA).
- KEEP_AS_NON_CORE: GO:0047298 (IEA, ISS), GO:0032145 (ISS from pig, PMID:6470007), GO:0050877
  (ISS, IEA; mouse antisense study PMID:10850552).
- MARK_AS_OVER_ANNOTATED: the 20 Ensembl Compara rows transferred from rat Abat (RGD:620948);
  each rat source reference was traced in QuickGO and is named in the row. The rat papers were
  not read, so nothing is removed.
- NEW: GO:0051537 2 iron, 2 sulfur cluster binding (pig structures + conserved Cys163/Cys166).
- Not proposed: any mtDNA or nucleotide-metabolism term; beta-alanine catabolic process (raised
  as a question).

## Literature evidence file (compiled 2026-11-26)

Compiled 2026-11-26, read-only against `publications/PMID_<n>.md`.
Information on papers not in the cache was retrieved from PubMed (PubMed MCP) and, for three papers, from the PMC web page via a summarising fetch tool; DOIs are given in section 6.

**How to read the quotes (section 2).** Every quote was extracted programmatically from the cached file and re-checked as an exact substring of a single line of that file (247/247 pass). Consequences:
- Quotes contain the file's own characters, including non-breaking spaces (U+00A0), thin spaces (U+2009), non-breaking hyphens (U+2011, in PMID:41573381), curly quotes and en dashes. Copy them from this file, do not retype.
- Abstract-only files are hard-wrapped at ~80 columns, so quotes from them are single-line fragments (three are 6–7 words; all others 8–40).
- The text after the em dash is my note, not the paper's wording.

**Source depth.**
- Full text read (cache): 25738457, 27903293, 30644311, 41573381, 20052547, 31133775; 25485164 (GABA-T sections), 43028239 and 35216295 (abstract + all ABAT/mtDNA passages).
- Abstract only (cache): 40414180, 27376954, 28411234, 29480352, 29478219, 27596361, 9746906, 10407778, 6148708, 15528998, 15650327, 14534310, 10393538, 10447691, 8133261, 40239387, 35850019.
- Full text NOT obtainable through the PubMed MCP: 28411234 (PMC5444310), 29480352 (PMC6323032), 29478219 (PMC6323023) — PMC returned empty full text ("publisher does not let PMC give out XML"); 40414180, 27596361, 27376954 have no PMCID. For 28411234 I obtained a model-generated summary of the PMC web page (its Table 1 is an image and was not readable). Anything in this file marked **[web summary, not verifiable against cache]** comes from such a summary and must not be quoted as `supporting_text`.

---

### 1. Variant table (all ABAT variants reported in patients)

Protein numbering in all patient papers is the precursor (NP_000654.2, 500 aa; cDNA NM_000663.3/.4). "Activity" and "mtDNA" columns are % of control for the single allele expressed in T98G glioblastoma cells with endogenous ABAT knocked down by shRNA (PMID:27903293), unless stated.

| # | cDNA (as written) | Protein | Zygosity / in trans with | Patient / family | Paper(s) | Severity / outcome | Functional data | Stated mechanism |
|---|---|---|---|---|---|---|---|---|
| 1 | "A-to-G transition at nucleotide 754" (10407778); `c.659G>A` NM_000663.3 (20052547, 27903293) | p.Arg220Lys (R220K) | Compound het with #2 per 20052547, written `c.[659G>A (+) 1433T>C]`, i.e. phase not established in that notation; paternal (10407778) | Index Flemish family (Jaeken 1984): girl died 25 months, brother died ~12 months | 6148708, 9746906, 10407778, 20052547, 25485164, 27903293, 40414180 | Severe; early death | E. coli recombinant Vmax 25% of WT (10407778). T98G: 20% activity / 43% mtDNA. Liver GABA-T 0.07 vs 0.31–0.69 (6148708); "15% of normal" (25485164). HEK-293: "mainly strong catalytic defect" (40414180) | Invariant Arg; PLP binding destabilised (25485164); catalytic defect (40414180). UniProt annotates residue 220 as a binding-site residue |
| 2 | `c.1433T>C` | p.Leu478Pro (L478P) | With #1 (found later, 20052547) | Same index patient | 20052547, 25485164, 27903293, 40414180 | Severe | T98G: 27% / 47%. R220K+L478P double construct 16% / 39% | "Strong structural and catalytic defects" (40414180) |
| 3 | `c.275G>A` | p.Arg92Gln (R92Q) | (a) Compound het with #4 (Tsuji patient). (b) Homozygous in two adult sisters, 25 and 32 y **[web summary of PMID:30617166, not in cache]** | (a) Japanese girl, onset 7 months, alive at 28 months (20052547), followed to ~10 y (29478219). (b) consanguineous sisters | 20052547, 29478219, 27903293, 40414180, 30617166 | (a) Severe but long-term survivor. (b) Mild: read/write, absence seizures, fever-triggered paroxysmal chorea with drowsiness, thalamic lesions **[web summary]** | T98G: 63% / 73% (mildest allele tested). White-cell/lymphoblast GABA-T 2 vs 23–64 pmol/min/mg in the compound het (20052547). HEK-293: "moderate ... substantial transaminase activity" (40414180). MD simulation ranks it among the most destabilising (37446113 abstract) | Hypomorph |
| 4 | `c.[199–?_316+?]` (20052547); `c.199-?_316+?del` (27903293 Table 1); "c.199-231del" (27903293 text); "deletion of nucleotides 199 to 316" (25485164); construct "Q66del" / "p.Q66del" (25738457, 27903293) | `p.[?]` (20052547); `p.Asn67ValfsTer8` (27903293 Table 1) | With #3; detected by MLPA; maternal origin implied for R92Q, deletion not seen in father by sequencing | Tsuji patient | 20052547, 25485164, 25738457, 27903293 | — | T98G: 15% / 36% — "essentially the same" as shRNA knock-down | Called "null allele" (27903293). **Nomenclature conflict, see flags** |
| 5 | `c.631C>T` NM_000663.3 | p.Leu211Phe (L211F) | Homozygous; parents carriers | Mexican-origin family, distant consanguinity; 3 affected sibs (Besse S1/S2; third sib added in 27903293); = Kennedy Patient 2 | 25738457, 27903293, 31133775, 40414180 | Severe: infantile spasms at 3 months, refractory, no milestones; deaths at 1 y and 7–9 y reported (sources disagree) | T98G: 31% / 51%. Patient fibroblasts: ABAT mRNA and protein "similar to control"; mtDNA 69% and 82% (cycling), 44% and 55% (quiescent) of control. Brain GABA by MRS 2.9 and 3.1 mmol/l (normal 1.1 ± 0.3). Muscle (S1): RC complexes I–IV < 35% of control | 40414180: "strong structural and catalytic defects" — at odds with normal protein level in patient fibroblasts |
| 6 | `c.454C>T` NM_000663.4 | p.Pro152Ser (P152S) | Compound het with #7; maternal | Besse 2016 Subject 1 = Kennedy Patient 1 = Koenig patient 2 (flumazenil responder) | 27903293, 31133775, 28411234 (abstract does not name variants), 40414180 | Mildest infantile case: onset 6 months, hypersomnolence 20–22 h/day, chorea, no seizures at 18 months, some milestones | T98G: 61% / 75%; P152S+G465R construct 39% / 60%. CSF free GABA 247 nmol/L (17–67). Fibroblasts: mtDNA 65% of control in low serum; ATP production ~50% | 40414180: "strong structural and catalytic defects" (disagrees with 61% activity in T98G) |
| 7 | `c.1393G>C` | p.Gly465Arg (G465R) | With #6; paternal | Same | 27903293, 31133775, 40414180 | — | T98G: 46% / 65% | 40414180: moderate defects, substantial activity |
| 8 | `c.888G > T` | p.Gln296His (Q296H) | Homozygous | Boy reported from Coimbra, Portugal; died at 12 months; diagnosed post-mortem | 27376954 (abstract), 40414180 | Severe; early death | "In vitro analysis concluded that this variant is pathogenic" (no numbers in abstract). HEK-293: "mainly strong catalytic defect" | Catalytic |
| 9 | `c.168+1G > A` | splice donor | In trans with #10 | Kennedy Patient 3: male, 4 y | 31133775 | Mild: walked at 3 y, 20–30 words, ataxia, autistic features, no seizures | None | "Likely pathogenic" (presumed splice LoF) |
| 10 | `c.638T > G` | p.Phe213Cys (F213C) | In trans with #9 | Same | 31133775, 40414180 | — | HEK-293: moderate defects, substantial activity | Hypomorph |
| 11 | `c.1394G > A` | p.Gly465Asp (G465D) | Homozygous; close consanguinity | Kennedy Patient 4: female, 7 y | 31133775, 40414180 | Severe developmental delay, generalised chorea, no clinical seizures; also homozygous LRRC7 p.R980X | CSF free GABA 272 nM (32–170), total 32.2 µM. HEK-293: moderate defects, substantial activity | Hypomorph |
| 12 | `chr16:8875215;G>A` (no c. name in cached text; exon 16) | p.Arg497His ("histidine for arginine at codon 497") | Homozygous; third-degree consanguinity; parents carriers | Two Indian brothers, 21 and 15 y | 30644311 | Longest survival; walked at 18 months, spasms from 26 months, then regression, Lennox-Gastaut pattern, chorea/dystonia | **None. No GABA measurement (CSF or MRS) and no enzyme assay** — diagnosis rests on genotype + phenotype | Not addressed |
| 13 | `c.1278C>A` | p.Tyr426* | Homozygous; parents carriers; no known consanguinity; suspected founder (Canadian Indigenous) | 3 sibs: died at 9, 21 and 51 days | 41573381 | Most severe: neonatal encephalopathy, burst suppression → electrocerebral silence, cerebellar/vermis dysplasia, diabetes insipidus | Plasma GABA 74 nmol/mL (< 4); urine GABA 5403 nmol/mg creatinine (< 25). No enzyme assay | "Predicted" complete LoF via NMD |
| 14 | `c.1129C>T` **[web summary]** | p.Arg377Trp (R377W; named in 40414180 abstract) | Homozygous **[web summary]** | Koenig 2017 patient 1, alive at 8 y **[web summary]** | 28411234 (not in cached abstract), 40414180 | Onset 5 months; seizures, continuous choreoathetosis, hypersomnolence **[web summary]** | HEK-293: "mainly strong catalytic defect" (40414180) | Catalytic |
| 15 | `c.316G > A` **[web summary]** | p.Gly106Ser | Homozygous; first-cousin parents | Male neonate, died at 7 months | 33768830 (not in cache; PubMed abstract names no variant) | Onset at 6 h; seizures, hypotonia, central diabetes insipidus; GABA not measured **[web summary]** | None | Not tested |
| 16–17 | not named in abstract | two missense variants | Compound heterozygous | Indian girl, onset 6 months (probably Koenig patient 4) | 27596361 (abstract only) | Hypersomnolence + hyperkinetic movements; EEG normal at 6 months, multifocal discharges at 18 months | "resulting in its reduced function" | — |

Other alleles mentioned but not usable as patient variants:
- Medina-Kauwe 1999 (10407778) "second proband" with a presumed deletion "in the 3' region of the GABA-T gene" by Southern blot. I could not determine from the abstract whether this is the patient later published by Tsuji (whose deletion, exons spanning c.199–316, is 5').
- `ABAT:c.1297del (p.Arg432_Val433insTer)`: cited by 41573381 as a ClinVar likely-pathogenic truncating variant, not as a published patient.
- PMID:42809624 (2026, "Vigabatrin-Induced Worsening of Epileptic Spasms - A Clue to GABA-Transaminase Deficiency"): no abstract in PubMed; variant unknown.

Count: 15 distinct named variants (13 named in cached text, 2 only via web summary), plus 2 unnamed missense variants (Nagappa).

### Nomenclature and numbering flags

1. **R220K nucleotide.** 10407778 (and 25485164, "c.754A>G") give "A-to-G transition at nucleotide 754"; 20052547 and 27903293 give `c.659G>A`. The position differs by 95 (legacy cDNA numbering vs coding numbering), and the base change is written in the opposite direction. Arg (AGR/CGN) to Lys (AAR) requires G>A, so the 1999 "A-to-G" wording cannot be the coding-strand change as written.
2. **Exon deletion.** Four descriptions of one allele: `c.[199–?_316+?]` with `p.[?]` (Tsuji, an exon-level deletion of 118 nt, which is out of frame), `p.Asn67ValfsTer8` (Besse 2016 Table 1), "c.199-231del" (Besse 2016 text; 33 nt, which would be in frame), and the expression construct "Q66del"/"p.Q66del" (Besse 2015/2016 methods). The functional result (15% activity) was obtained with the construct, whose exact sequence the cached text does not define. It is not safe to say the patient allele itself was assayed.
3. **Besse 2016 internal inconsistency.** Table 1 assigns R220K/L478P to Family 3 (Jaeken) and R92Q/deletion to Family 4 (Tsuji), which agrees with Tsuji 2010. The Results text swaps them ("Family 3 were compound heterozygous for ABAT c.199-231del and c.275G > A"; "Family 4 are compound heterozygous for c.1433 T > C and c.659G > A"). Per-allele percentages are unaffected, but family attribution in the text is wrong.
4. **"Double mutant" constructs** in 27903293 carry both of a patient's alleles on one ORF (cis). Patients carry them in trans (or, for R220K/L478P, phase is not formally established), so the double-mutant values are not a model of patient heterodimers.
5. **"Less than 30% ... except for three"** (27903293 Discussion) versus L211F = 31% in the Results.
6. **Mature vs precursor numbering.** Pig liver GABA-AT structures (14534310) use mature-protein numbering: active-site "Lys-329". Human mutagenesis (15650327) uses precursor numbering: "lysine 357". 357 − 329 = 28, matching the 28-residue transit peptide in the UniProt record (TRANSIT 1..28, CHAIN 29..500). So patient residues map to pig-structure numbers by −28 (R220 → 192, L211 → 183, P152 → 124, G465 → 437, L478 → 450, Q296 → 268, R377 → 349, R92 → 64). Human Cys-321 (15528998) follows the precursor numbering used by UniProt (DISULFID 321). I did not verify which numbering 40414180 or 37446113 use for structural interpretation (abstracts only; variant names are precursor numbering).
7. **Rat processing.** 10447691 reports a 34-aa leader for the rat liver enzyme and a longer mature form in brain (extra N-terminal "ISQAAAK-"), i.e. the mature N-terminus is tissue-dependent in rat. Whether human brain and liver forms differ is not addressed in any cached paper.
8. **Transcript versions.** NM_000663.3 (Tsuji; Besse ORF clone) and NM_000663.4 (Besse annotation) are both used; coding numbering is the same in the variants above.
9. **Sibling outcome for the L211F family.** 27903293 Table 1: one sib deceased at 7 y, one at 1 y; 31133775: "sisters who died at age 9 years and 1 year old"; Koenig (web summary): died at 8 years and 12 months. Besse 2015 describes S1 as female and S2 as "younger brother"; 27903293 Table 1 lists genders M/F/M/F/F/M/F for Subjects 1–7.

---

### 2. Verbatim quotes

#### A. Enzymatic function, reaction, substrates

- [PMID:40414180] "5'-phosphate (PLP)-dependent enzyme that catalyzes the conversion of GABA and" — PLP-dependent; reaction GABA + ... (sentence continues on next line of file)
- [PMID:40414180] "α-ketoglutarate into succinic semialdehyde and L-glutamate. In humans, the" — co-substrate 2-oxoglutarate; products SSA + L-glutamate
- [PMID:40414180] "primary physiological role of GABA-AT is to control the level of GABA in" — physiological role
- [PMID:35216295] "ABAT is localized within the mitochondrial matrix and catalyzes the transfer of amino group of GABA to α-ketoglutarate, forming succinic semialdehyde" — reaction + matrix (introductory statement, not primary data)
- [PMID:31133775] "Aminobutyrate aminotransferase catalyzes the conversion of GABA to succinic semialdehyde, which is then oxidized to succinate by SSADH." — reaction and next step (SSADH)
- [PMID:25738457] "ABAT, also known as GABA-Transaminase (GABA-T), catabolizes the neurotransmitter gamma-aminobutyric acid (GABA) into succinic semialdehyde." — reaction
- [PMID:30644311] "is to convert GABA to succinic semialdehyde, which leads to the oxidative metabolism" — reaction / GABA shunt to TCA cycle
- [PMID:25485164] "The conversion of GABA to succinate is facilitated by the synchronous activity of SSADH and GABA-transaminase as GABA-T metabolizes GABA into succinic semialdehyde, which is rapidly metabolized to succinic acid and then enters the tricarboxylic acid cycle (Figure 1)." — GABA shunt; GABA-T then SSADH
- [PMID:6148708] "median 7.6) and of beta-alanine, an alternative substrate for gamma-aminobutyric" — beta-alanine is an alternative substrate of GABA-T
- [PMID:10447691] "The amino acid sequence predicted from a rat liver cDNA library indicated that" — rat liver cDNA; next line names it beta-AlaAT I (4-aminobutyrate aminotransferase)
- [PMID:10447691] "beta-alanine-oxoglutarate aminotransferase) consists of a mature enzyme of 466" — rat: beta-alanine:2-oxoglutarate aminotransferase identity; mature 466 aa
- [PMID:8133261] "reaction. We have produced enzymatically active GABA-T from a rat brain cDNA" — rat cDNA encodes active GABA-T
- [PMID:8133261] "Purkinje, basket, stellate, and Golgi II cells, the same GABAergic neurons" — rat cerebellum: expressed in GABAergic neurons
- [PMID:8133261] "hybridize to mRNAs in brain and peripheral tissues, including liver, kidney, and" — rat: expressed in brain and peripheral tissues

#### B. Localisation, transit peptide, quaternary structure, cofactors

- [PMID:25738457] "The catabolism of GABA through the GABA shunt is known to take place in the mitochondrial matrix and cellular localization studies confirmed the specific sub-mitochondrial localization of ABAT to be the matrix compartment" — matrix localisation shown by sub-mitochondrial fractionation (HEK293; Suppl Fig 2)
- [PMID:25738457] "is catabolized within the mitochondrial matrix by GABA transaminase encoded by 4-aminobutyrate aminotransferase (ABAT)" — matrix (introduction)
- [PMID:27903293] "ABAT functions in the mitochondrial inner membrane to catabolize GABA and to produce nucleoside pools essential for the maintenance of the mitochondrial genome." — CONTRADICTION: same group later writes "inner membrane" (no new data)
- [PMID:25485164] "4-aminobutyrate aminotransferase is a mitochondrial protein, OMIM 137150, correlating to OMIM phenotype 613163." — mitochondrial; OMIM ids
- [PMID:10447691] "amino acid residues and a 34-amino acid terminal segment, with amino acids" — rat: N-terminal leader/transit segment (34 aa in rat liver)
- [PMID:10447691] "brain was larger than that from rat liver and kidney, as assessed by" — rat: brain mature form larger than liver form (tissue-specific 2-step processing)
- [PMID:10447691] "performed by a mitochondrial processing peptidase, yielding an" — rat: first cleavage by MPP
- [PMID:15528998] "Gamma-aminobutyrate transaminase (GABA-T), a key homodimeric enzyme of the GABA " — homodimer (human brain enzyme)
- [PMID:15528998] "that it is involved in the formation of a disulfide link between two monomers of " — Cys321 inter-subunit disulfide (human numbering as written)
- [PMID:15528998] "wild type dimer with 5,5 cent-dithiobis-2-nitrobenzoic acid (DTNB) produced " — dimer; DTNB inactivation (typo "5,5 cent" is in the file)
- [PMID:15650327] "mutant apoenzymes did not. These results indicate that lysine 357 is essential " — Lys357 essential (human precursor numbering)
- [PMID:15650327] "for catalytic function, and is involved in binding PLP at the active site." — Lys357 binds PLP
- [PMID:14534310] "adduct with the active site Lys-329 and the pyridoxal 5'-phosphate (PLP)" — PIG mature-protein numbering: Lys-329 = human precursor Lys-357 (offset 28)
- [PMID:14534310] "structures of pig liver GABA-AT in its native form (to 2.3-A resolution) and in" — structures are of PIG liver enzyme
- [PMID:14534310] "three structures revealed a [2Fe-2S] cluster of yet unknown function at the" — [2Fe-2S] cluster; function unknown
- [PMID:14534310] "center of the dimeric molecule in the vicinity of the PLP cofactors." — cluster at dimer centre near PLP
- [PMID:10393538] "enzyme, is responsible for the degradation of the inhibitory neurotransmitter" — PLP-dependent enzyme degrading GABA (pig structure paper)
- [PMID:10393538] "related enzyme ornithine aminotransferase. Both omega-aminotransferases have the" — omega-aminotransferase fold, related to OAT

#### C. Patient alleles are loss-of-function (enzyme activity / expression data)

- [PMID:6148708] "protein h; range in ten controls 0.31-0.69, median 0.38). Fasting plasma growth" — index patient liver GABA-T: preceding line reads "gamma-aminobutyric acid-transaminase activity was deficient (0.07 mumol/mg"; this line gives control range
- [PMID:25485164] "The index case of GABA-T deficiency was identified through liver biopsy (15% of normal GABA-T activity) [34]." — index case liver activity ~15% of normal (review)
- [PMID:20052547] "aProtein pmol/h/mg (control range in parentheses). bProtein pmol/min/mg (control range in parentheses)." — units for Table 1 enzyme values: liver 70 (310-690); white cells 1.2 (20-58) index, 2 (23-64) Tsuji patient
- [PMID:20052547] "we suspected GABA-T deficiency, which was confirmed by enzyme and molecular studies in cultured lymphoblasts" — Tsuji patient: enzyme-confirmed in lymphoblasts
- [PMID:10407778] "Standard methods of cloning and sequencing revealed an A-to-G transition at " — R220K described as A-to-G at nt 754 (legacy numbering; see nomenclature flags)
- [PMID:10407778] "amino acid 220 by lysine. Expression of the mutant in E. coli, followed by " — R220K recombinant expression in E. coli
- [PMID:10407778] "enzyme whose Vmax was reduced to 25% of wild-type activity. The patient and " — R220K: Vmax 25% of WT
- [PMID:10407778] "father were heterozygous for this allele; the second allele in the patient " — R220K paternal; second allele then unknown
- [PMID:10407778] "most likely harbours a deletion in the 3' region of the GABA-T gene." — "second proband" (1999) presumed 3-prime deletion - identity of this proband vs Tsuji patient unclear
- [PMID:9746906] "that GABA-T deficiency disease may result from an allele that encodes an R220K" — first molecular lesion R220K
- [PMID:25485164] "This mutation results in destabilization of the binding of pyridoxal-5'-phosphate to GABA-transaminase, which is required for the transamination of GABA to succinic semialdehyde." — review-stated mechanism for R220K (PLP binding destabilised)
- [PMID:27903293] "these cells displayed GABA-T activity at 14% of control and mtDNA copy number at 33% of control" — T98G knock-down control: 14% GABA-T activity
- [PMID:27903293] "Every patient allele tested universally resulted in compromised function in both GABA-T activity and mtDNA content." — all tested alleles hypomorphic (T98G, shRNA+ORF system)
- [PMID:27903293] "Similarly, GABA-T activity was decreased and ranged from 15 – 63% of control." — range of residual activity 15-63%
- [PMID:27903293] "The allele present in Family 2, c.631C > T, reduced GABA-T activity to 31% and mtDNA to 51%." — L211F: 31% activity, 51% mtDNA
- [PMID:27903293] "each of these alleles individually compromised activity to 15% (GABA-T) / 36% (mtDNA) and 63% (GABA-T) / 73% (mtDNA) respectively" — exon deletion ("c.199-231del") 15%/36%; R92Q 63%/73%
- [PMID:27903293] "Individually these alleles diminished activity to 27% (GABA-T) / 47% (mtDNA) and 20% (GABA-T) / 43% (mtDNA) respectively" — L478P 27%/47%; R220K 20%/43% (order as in sentence: c.1433T>C then c.659G>A)
- [PMID:27903293] "shows 61% (GABA-T) / 75% (mtDNA) which is comparable" — P152S: 61%/75%
- [PMID:27903293] "The second allele in Subject 1 is also a milder allele showing 46% (GABA-T) / 65% (mtDNA) activity." — G465R: 46%/65%
- [PMID:27903293] "The double mutant shows 39% (GABA-T) / 60% (mtDNA), which is comparable to deficiency in activity observed in the cells cultured with 150 uM Vigabatrin." — P152S+G465R cis double-mutant construct 39%/60%
- [PMID:27903293] "The ABAT deficiency patient allelic series showed that all known patient mutations inhibit GABA-T activity to less than 30% of normal activity, except for three." — summary (note L211F was 31%)
- [PMID:25738457] "Levels of ABAT mRNA and protein in fibroblasts from S1 and S2 were similar to control (Supplemental Figure 1)." — L211F: normal mRNA/protein level in fibroblasts (conflicts with Ambrosini "structural defect" class)
- [PMID:40414180] "GABA-AT was carried out by expressing the protein in HEK-293 cells. Moreover," — Ambrosini: 10 variants expressed in HEK-293
- [PMID:40414180] "with strong structural and catalytic defects (p.P152S, p.L211F, and p.L478P);" — group i
- [PMID:40414180] "(ii) variants characterized mainly by a strong catalytic defect (p.R220K," — group ii (continues: p.Q296H, and p.R377W)
- [PMID:40414180] "p.Q296H, and p.R377W); (iii) variants exhibiting moderate structural and" — group ii members / group iii
- [PMID:40414180] "catalytic defects maintaining substantial transaminase activity (p.R92Q," — group iii (continues: p.F213C, p.G465D, and p.G465R)
- [PMID:40414180] "p.F213C, p.G465D, and p.G465R). Based on these results, we provide a picture of" — group iii members
- [PMID:27376954] "post-mortem, identifying a homozygous variant c.888G > T (p.Gln296His),not" — Q296H homozygous
- [PMID:27376954] "previously described. In vitro analysis concluded that this variant is" — Q296H in vitro pathogenic (details not in abstract)
- [PMID:27596361] "variations in ABAT resulting in its reduced function. We report the novel" — Nagappa: compound het missense, reduced function (variants not named in abstract)
- [PMID:41573381] "a homozygous nonsense variant in the ABAT gene was identified (c.1278C>A; p.Tyr426*)" — nonsense allele
- [PMID:41573381] "The nonsense variant is predicted to result in a complete loss of function via nonsense mediated decay based on its position in the gene." — predicted (not tested) NMD / null
- [PMID:31133775] "Additionally, some mutations in ABAT can express residual enzymatic activity and not a complete ablation of enzymatic activity" — residual activity alleles

#### D. Autosomal recessive inheritance

- [PMID:9746906] "GABA-transaminase (GABA-T) deficiency disease is a rare recessive disorder" — recessive
- [PMID:30644311] "heterozygous mutations in the ABAT gene on chromosome 16p13 and has autosomal" — AR; homozygous or compound heterozygous (preceding line)
- [PMID:41573381] "transaminase deficiency is inherited in an autosomal recessive fashion, via either homozygous or compound heterozygous variations of the ABAT gene (OMIM 137150)." — AR
- [PMID:27903293] "Sanger sequencing confirmed segregation in the family consistent with an autosomal recessive disorder, with c.454C > T present in the mother and c.1393G > C in the father." — P152S maternal / G465R paternal, in trans
- [PMID:25738457] "S2 was shown by Sanger sequencing to be homozygous for the ABAT variant and recessive inheritance was demonstrated with both parents being heterozygous carriers (Figure 1C)." — L211F family segregation
- [PMID:30644311] "variation in exon 16 of the ABAT gene was also detected in the elder brother with" — R497H family: both brothers homozygous
- [PMID:30644311] "both parents confirmed as heterozygous carriers (Table 1)." — R497H parents carriers
- [PMID:41573381] "The deceased siblings were found to be homozygous for the same variant, and the parents were confirmed to be heterozygous carriers." — Y426* segregation
- [PMID:20052547] "This showed the presence of a heterozygous exon deletion in DNA of the patient confirming compound heterozygosity" — Tsuji patient: R92Q + exon deletion (MLPA)
- [PMID:27376954] "Gamma-aminobutyric acid transaminase (GABA-T) deficiency is an autosomal" — AR (continues: recessive disorder reported in only three unrelated families)

#### E. Biochemical phenotype: GABA, beta-alanine, homocarnosine, 2-pyrrolidinone, succinimide, GHB absent

- [PMID:6148708] "increased levels of free gamma-aminobutyric acid (4.8 mumol/l; range in twenty" — index: CSF free GABA 4.8 umol/l (controls 0.04-0.12)
- [PMID:6148708] "gamma-aminobutyric acid and histidine (23.4 mumol/l; control range 4.0-8.7," — index: CSF homocarnosine elevated
- [PMID:6148708] "acid-transaminase (0.48 mumol/l; control range 0.02-0.06, median 0.05). Liver" — index: CSF beta-alanine elevated
- [PMID:25485164] "In GABA-T deficiency, the concentration of free GABA in CSF was 60 times higher in the index case than in controls [32] and 16 times higher in the second confirmed (unrelated) case [33]." — CSF GABA fold-elevation
- [PMID:25485164] "The major diagnostic sign is elevated free GABA in CSF; CSF beta-alanine is also elevated. There is no CSF elevation of gamma-hydroxybutyric acid." — diagnostic pattern; GHB not elevated
- [PMID:25485164] "Serum may show elevated GABA and beta-alanine, and possibly elevated carnosine. However, the sibling of the index case had normal plasma amino acid concentrations." — plasma findings inconsistent
- [PMID:20052547] "Amino acid analysis showed elevated free GABA in the serum and cerebral spinal fluid (CSF) at 9 months of age (2.1 μmol/l and 1.26 μmol/l, respectively; normal range serum 0.12–0.50, CSF 0.04–0.12) (Jaeken et al 1984)." — Tsuji patient: serum and CSF GABA
- [PMID:20052547] "An absence of GHB in urine organic acid analysis precluded SSADH deficiency as a cause of increased GABA." — GHB absent
- [PMID:20052547] "-alanine and homocarnosine were not detectable on the chromatogram, and their quantitative analyses were not performed." — Tsuji patient: beta-alanine/homocarnosine NOT detectable (contrast with index case)
- [PMID:27903293] "Cerebral spinal fluid (CSF) displayed GABA free level of 247 nmol/L (17-67) and total level of 33.4 umol/L (4.2-13.4)." — mild case CSF GABA
- [PMID:31133775] "Diagnosis of GABA-transaminase deficiency was confirmed with significantly elevated levels of free and total GABA in CSF: 272 (nM) and 32.2 (μM), respectively" — G465D homozygote CSF GABA
- [PMID:25738457] "GABA concentrations in the basal ganglia of S1 (2.9 mmol/l) and S2 (3.1 mmol/l) were markedly higher compared to normal mean values for this age range of 1.1 mmol/l ± 0.3 (Figure 1D)." — L211F sibs: brain GABA by MRS
- [PMID:41573381] "serum GABA levels were increased to 74 nmol/mL (reference range < 4 nmol/mL)" — Y426* neonate: plasma GABA
- [PMID:41573381] "GABA excretion was significantly elevated at 5403 nmol/mg creatinine (reference range < 25 nmol/mg creatinine)." — Y426* neonate: urine GABA
- [PMID:30644311] "The disorder is characterized by high levels of GABA in CSF, plasma and" — general statement
- [PMID:29478219] "the cerebrospinal fluid remained unaltered, whereas levels of GABA in the serum" — long-term: CSF GABA stays high, serum falls
- [PMID:31133775] "The inhibition of ABAT activity results in the accumulation of GABA, β-alanine, homocarnosine, and 2-pyrrolidinone (Jaeken et al., 1990; Parviz et al., 2014)." — metabolite set
- [PMID:31133775] "can result in elevated levels of 2-pyrrolidinone, due to cyclization of GABA (Callery et al., 1978)" — 2-pyrrolidinone = GABA lactam
- [PMID:31133775] "2-pyrrolidinone can be converted to succinimide through a two-step reaction (Bandle et al., 1984)" — succinimide origin
- [PMID:31133775] "The average plasma 2-pyrrolidinone level was elevated by over 4.34 standard deviations (range 2.74–6.88) in subjects with GABA-transaminase deficiency" — plasma 2-pyrrolidinone Z-scores
- [PMID:31133775] "Succinimide was detected in all EDTA plasma and CSF samples from GABA-transaminase deficiency patients analyzed on platform 2" — succinimide
- [PMID:31133775] "CSF showed a succinimide level of Z = 5.76, and the urine sample for Patient 1 had a succinimide level of Z = 4.94." — succinimide Z-scores
- [PMID:31133775] "but did show elevated levels in the CSF and urine of GABA-transaminase deficiency Patients 1 and 4" — homocarnosine elevated in CSF/urine
- [PMID:31133775] "The levels of 2-pyrrolidione were not different at a statistically significant level between patients with GABA-transaminase deficiency and patients treated with vigabatrin (p = 0.1043)." — vigabatrin phenocopies biomarker (typo "pyrrolidione" in file)
- [PMID:29480352] "multiple patient tissues, we identify 2-pyrrolidinone as a biomarker for GABA" — 2-pyrrolidinone biomarker (plasma, urine, CSF)
- [PMID:25738457] "can be distinguished through measurement of GHB which is not elevated in ABAT deficiency" — differential vs SSADH deficiency
- [PMID:41573381] "Hydroxybutyric acid, the immediate precursor of GABA, was not detected by organic acid analysis." — GHB not detected (NB source calls GHB "precursor of GABA" - a slip; it is a downstream product of SSA)

#### F. Growth hormone and accelerated linear growth

- [PMID:6148708] "hormone levels were increased (7.9-38.4 ng/ml; nl less than 5). Brain evoked" — index: fasting plasma GH increased
- [PMID:6148708] "retardation, hypotonia, hyperreflexia and growth acceleration showed highly" — index: growth acceleration
- [PMID:20052547] "Anthropomorphic parameters revealed accelerated height in late infancy [+2.5–3.0 standard deviation (SD)], with normal head circumference and decreased weight gain." — Tsuji: height +2.5-3.0 SD
- [PMID:20052547] "Serum growth hormone was elevated (8.84 ng/ml; normal range 0.28–1.64)." — Tsuji: GH elevated
- [PMID:20052547] "All three also showed growth acceleration associated with increased serum growth hormone levels." — first three patients
- [PMID:25485164] "The finding of growth acceleration in GABA-T deficiency may be related to a stimulating effect of GABA on the release of growth hormone [36]." — proposed mechanism
- [PMID:27376954] "growth hormone (7.7 ng/ml; normal range <1). Brain magnetic resonance imaging" — Q296H: GH elevated
- [PMID:27376954] "hyporeflexia, central hypoventilation, and rapid increase in weight and, to a" — Q296H: rapid weight > length gain; note HYPOreflexia
- [PMID:27376954] "testosterone was elevated (43.3 ng/dl; normal range <16), as well as serum" — Q296H: testosterone elevated, premature pubarche
- [PMID:30644311] "disorder. Accelerated length, a feature observed in some patients and attributed to" — not universal (continues next quote)
- [PMID:30644311] "growth hormone promoting effects of GABA, has not been seen uniformly including in" — R497H brothers: no accelerated growth
- [PMID:28411234] "choreoathetosis, and accelerated linear growth. EEGs showed burst-suppression," — cohort feature

#### G. Clinical phenotype

- [PMID:28411234] "RESULTS: All patients presented with neonatal or early infantile-onset" — onset (10-patient series)
- [PMID:28411234] "encephalopathy; other features were hypotonia, hypersomnolence, epilepsy," — core features
- [PMID:28411234] "modified hypsarrhythmia, multifocal spikes, and generalized spike-wave. Five of" — EEG patterns
- [PMID:28411234] "the 10 patients are currently alive with age at last follow-up between 18 months" — survival 5/10 (continues: and 9.5 years)
- [PMID:28411234] "widened phenotypic spectrum is reported as opposed to lethality by 2 years of" — spectrum
- [PMID:10407778] "deficiency. The phenotype in both included psychomotor retardation, hypotonia, " — early description
- [PMID:10407778] "hyperreflexia, lethargy, refractory seizures and electroencephalographic " — hyperreflexia, lethargy, seizures
- [PMID:6148708] "responses were suggestive of leukodystrophy. A brother of this patient, showing" — leukodystrophy suggested by evoked responses
- [PMID:6148708] "brain showed leukodystrophy of the type seen in amino acidopathies such as" — post-mortem leukodystrophy in brother (died at one year)
- [PMID:20052547] "Neuropathology of the two index cases revealed spongy leukodystrophy, which may correspond to the white matter lesions seen on DWI in our patient." — spongy leukodystrophy
- [PMID:20052547] "Diffusion weighted images (DWI) revealed high signal intensity in the internal and external capsules and much of the subcortical white matter, with restricted apparent diffusion coefficiency" — MRI DWI pattern
- [PMID:20052547] "Electroencephalography (EEG) revealed diffuse slow spike and wave discharges with 1- to 2-s periods of suppression." — EEG
- [PMID:20052547] "Febrile illness was consistently associated with neurological deterioration, and the patient progressed to opisthotonic posturing with generalized dystonia and segmental myoclonic jerks" — fever-triggered deterioration; dystonia/myoclonus
- [PMID:20052547] "she was evaluated for psychomotor retardation, hypotonia, bilateral intermittent esotropia, hyperreflexia, and positive Babinski reflex" — hypotonia + hyperreflexia
- [PMID:20052547] "Follow-up 1H-MRS analysis (at 9 months of age) revealed a more pronounced GABA elevation both in the basal ganglia and in the semioval center" — MRS GABA
- [PMID:29478219] "imaging demonstrated high signal intensity on diffusion-weighted images" — serial MRI (continues: internal/external capsules, white matter; resolved by age 3; then atrophy)
- [PMID:29478219] "spectroscopy, GABA levels in the basal ganglia were shown to be markedly" — MRS GABA high at 1-2 y, falling toward 5 y
- [PMID:29478219] "childhood, the patient presented with refractory involuntary and hyperkinetic" — hyperkinetic movements, dystonic hypertonicity
- [PMID:29478219] "10-year follow-up of GABA-T deficiency in a rare case of a long-term survivor" — 10-year survivor (Tsuji patient follow-up)
- [PMID:25738457] "Subject 1 (S1) presented at three months of age with infantile spasms. Her electroencephalogram (EEG) was characterized by hypsarrhythmia consistent with the diagnosis of West Syndrome." — L211F: infantile spasms/hypsarrhythmia
- [PMID:25738457] "This re-evaluation also documented continued seizures despite treatment with anti-epileptic drugs (AEDs) and significant hypotonia with hyperreflexia." — refractory seizures, hypotonia, hyperreflexia
- [PMID:27903293] "In addition, the child displayed hypersomnolence to the extent of sleeping 20 – 22 hours per day." — hypersomnolence
- [PMID:27903293] "All cases reported show profound global hypotonia and hypersomnolence." — universal features
- [PMID:27903293] "All cases reported showed severe encephalopathy, profound global hypotonia, elevated GABA in CSF or brain, cranial MRI findings of hypomyelination with restricted diffusion abnormality in PLICs." — signature features
- [PMID:27903293] "The subject displayed some fine choreiform movements but to that point no clinical seizures." — mild case: chorea, no seizures at 18 months
- [PMID:27596361] "disorder. A six-month-old girl presented with hyper-somnolence, hyperkinetic" — hypersomnolence + hyperkinetic movements
- [PMID:27596361] "months showed restricted diffusion along the internal capsule and genu of corpus" — MRI restricted diffusion
- [PMID:27596361] "internal capsule and dysmyelination of sub-cortical white matter. MRS showed a" — dysmyelination
- [PMID:27596361] "peak between 2.2ppm and 2.4ppm, corresponding to glutamine, glutamate and GABA." — MRS peak 2.2-2.4 ppm
- [PMID:27596361] "EEG was normal at six months but showed multifocal epileptiform discharges at" — EEG evolution
- [PMID:27376954] "case of a boy, deceased at 12 months of age, with early-onset epileptic" — Q296H: death at 12 months
- [PMID:27376954] "(MRI) showed decreased myelination and generalized brain atrophy, later" — Q296H: hypomyelination + atrophy, confirmed post-mortem
- [PMID:41573381] "initially revealed a burst‐suppression pattern, suggestive of severe brain dysfunction." — Y426*: burst suppression
- [PMID:41573381] "revealed new symmetrical and bilateral restricted diffusion within the cortex and subcortical white matter of cerebral hemispheres, and within the corpus callosum, internal capsule and corticospinal tracts." — Y426*: MRI day 48
- [PMID:41573381] "showed bilateral cerebellar hemispheric and vermis dysplasia, and a cleft involving the posterior aspect of the vermis" — Y426*: cerebellar/vermis dysplasia (unusual)
- [PMID:41573381] "withdrawal of mechanical ventilation was carried out at 51 days of life with resultant infant death" — Y426*: neonatal death
- [PMID:41573381] "Since then, at least 17 cases have been reported worldwide with variable phenotype, but the main features include neurodevelopmental impairment, seizures and hypersomnolence [1]." — case count (as of 2026)
- [PMID:30644311] "The patients are two brothers from India, now 21 and 15 years, who presented" — adult survival
- [PMID:30644311] "Our cases of GABA-transaminase deficiency are the first recorded to survive" — first adolescent/adult survivors
- [PMID:30644311] "hypsarrhythmia which evolved to diffuse slow spike and wave discharges (< 2.5" — EEG: hypsarrhythmia to Lennox-Gastaut pattern
- [PMID:30644311] "with hyperreflexia and a positive Babinski reflex along with a mixed movement" — hyperreflexia; chorea/dystonia/stereotypies
- [PMID:30644311] "developmental delay; walked at 18 months and spoke a few words at 2 years. He had" — R497H: much milder early course (walked, spoke) then regression
- [PMID:30644311] "with GABA editing and CSF GABA quantification were not available in the case of this" — CAVEAT: R497H family has NO biochemical (GABA) confirmation
- [PMID:31133775] "The patients presented exhibited phenotypic variability with all having hypotonia, abnormal movements, and eventually abnormal EEGs, but not all had seizures." — variability; seizures not universal
- [PMID:31133775] "Evaluation at 4 years of age revealed motor delays (walked independently at 3 years of age) and speech delays (20–30 words), mild hypotonia" — c.168+1G>A/F213C patient: mild, ambulant, no seizures
- [PMID:31133775] "Generalized chorea, characterized by writhing movements of all limbs and tongue thrusting, emerged between 6 and 12 months." — G465D homozygote: chorea
- [PMID:31133775] "Patients 1, 3 and 4 have bilateral T2 hyperintensities in the thalami." — thalamic T2 signal (vigabatrin-toxicity-like)
- [PMID:25485164] "GABA-T deficiency is associated with severe neonatal/early infantile epileptic encephalopathy and growth acceleration." — review summary

#### H. Treatment and outcome

- [PMID:28411234] "patients. One patient, with a milder phenotype, began treatment at age 21 months" — flumazenil patient 1
- [PMID:28411234] "and has continued for 20 months with improved alertness and less excessive" — flumazenil benefit
- [PMID:28411234] "years of age at initiation of flumazenil, which was not continued." — flumazenil no benefit in severe 7-year-old
- [PMID:28411234] "age. The GABA-A benzodiazepine receptor antagonist flumazenil may represent a" — flumazenil rationale
- [PMID:30644311] "Recently flumazenil, a benzodiazepine antagonist, was administered in one" — flumazenil
- [PMID:30644311] "patient who showed clinical improvement in seizure control, alertness, and" — flumazenil improvement
- [PMID:41573381] "EEG showed low voltage slowing which was a change from electrocerebral silence and subtle clinical improvement indicated by appearance of mild gag reflex within 24 h of flumazenil infusion" — Y426*: minimal flumazenil response
- [PMID:41573381] "with the caveat that it may have limited utility in more severe cases or those later on in the course of disease progression" — flumazenil limits
- [PMID:30644311] "vigabatrin, sodium valproate, clobazam, and nitrazepam were administered when he had" — R497H proband RECEIVED vigabatrin (for hypsarrhythmia), with minimum benefit
- [PMID:30644311] "activities. His seizures, albeit less intractable, were under control from 18 years" — adult: seizures controlled from 18 y (valproate + lamotrigine)
- [PMID:30644311] "subsequently administered but with minimum benefit. The ketogenic diet was tried" — ketogenic diet partial improvement
- [PMID:25738457] "Despite being non-responsive to other AEDs neither subject in this study was ever treated with vigabatrin." — L211F sibs never had vigabatrin
- [PMID:25485164] "Pyridoxine (up to 3 × 1 g/d) and picrotoxin (up to 0.12 mg/kg per day) have been attempted in the index case of GABA-T deficiency without evidence of improvement." — pyridoxine and picrotoxin: no benefit
- [PMID:25485164] "At this time, no effective pharmacological strategies exist to address the underlying deficiencies." — no disease-modifying therapy (2014)
- [PMID:25485164] "Vigabatrin, an irreversible inhibitor of GABA-transaminase, has been prescribed for seizure control in SSADH" — vigabatrin = irreversible GABA-T inhibitor
- [PMID:31133775] "Vigabatrin is an irreversible inhibitor of ABAT that causes increased levels of GABA in the brain" — vigabatrin mechanism (basis for avoiding it in GABA-T deficiency)
- [PMID:25485164] "In GABA-T deficiency, the index family patients died at 1 and 2 yr of age; the unrelated patient was alive at 28 mo of age." — early outcomes
- [PMID:20052547] "Phenobarbital, clonazepam, valproate, and midazolam could not completely control seizures." — refractory to GABAergic AEDs

#### I. Genotype-phenotype statements

- [PMID:27903293] "Two other mutations that had less severe effects in vitro were observed in the milder patient, Subject 1, lending some support for the ability of this in vitro assay to distinguish severity of mutation" — milder alleles in milder patient
- [PMID:27903293] "One of these mutations was found as a compound heterozygous with a null mutation and the patient had a severe phenotype." — R92Q (63% activity) + null = severe
- [PMID:27903293] "These imaging observations between subjects correlated with their clinical severity." — imaging-severity correlation
- [PMID:27903293] "These data suggest that the debilitating effects of ABAT deficiency are a result of disturbance to ABAT function during embryonic development." — authors: developmental timing explains patients vs vigabatrin-treated people
- [PMID:41573381] "hints to a possible correlation between presumptive complete loss of function and a more clinically severe phenotype" — biallelic nonsense = most severe
- [PMID:41573381] "Previous ABAT variants in the literature have been associated with loss of function missense or complete gene deletion in heterozygous fashion [1]." — allelic spectrum before 2026 (sentence is loosely worded in source)
- [PMID:27376954] "so far in GABA-T deficiency. However, distinct mutations may have a different" — variable residual activity may explain variable outcome
- [PMID:20052547] "but our patient appeared less severely affected than the reported patients" — Tsuji patient (R92Q + exon del) milder than index sibs
- [PMID:25485164] "Rarity of the disorder may be due to in utero death or the infrequency of recessive alleles" — possible in-utero lethality
- [PMID:41573381] "There is also a history of two spontaneous abortions in the family." — possible fetal demise with null genotype

#### J. mtDNA / nucleoside-salvage claim (Besse 2015 and follow-ups)

- [PMID:25738457] "We report that ABAT provides an essential role in the mitochondrial nucleoside salvage pathway, independent of the GABAergic system, demonstrating that this is a dual function enzyme." — the claim
- [PMID:25738457] "Respiratory chain studies showed significant deficiencies with complexes I, II III, and IV displaying activities of less than 35% of control (Figure 1B)." — patient S1 MUSCLE: RC enzyme deficiency (no muscle mtDNA copy number reported in text)
- [PMID:25738457] "Citrate synthase activity was found elevated to 240% of control mean" — S1 muscle: citrate synthase up
- [PMID:25738457] "oxidative enzyme reactions including NADH-TR, SDH and cytochrome c oxidase (COX) were reported as normal" — S1 muscle histochemistry normal
- [PMID:25738457] "Two independent shRNA hairpins designed to target the 3’UTR of ABAT both resulted in a 50% reduction of mRNA transcript (p < 0.001) and protein levels (Figure 2A,B)" — knock-down efficiency ~50% in control fibroblasts
- [PMID:25738457] "this forced reduction of ABAT expression by each hairpin led to a concomitant ~50% decrease in both mtDNA copy number (p < 0.001) and in the membrane potential (p < 0.001)" — KD: ~50% mtDNA and membrane potential
- [PMID:25738457] "Co-delivery of RNAi-resistant ABAT rescued the mtDNA depletion phenotype resulting from ABAT shRNA (#4)" — WT ORF rescues
- [PMID:25738457] "thus demonstrating the inability of the alleles identified in ABAT deficient subjects to ‘rescue’ the decreased mtDNA copy number induced by knocking down the wild-type copy of ABAT present in healthy cells" — mutant ORFs (L211F, R220K, L478P, R92Q, Q66del) fail to rescue mtDNA
- [PMID:25738457] "have lower mtDNA copy number than controls when grown in normal media (NM) [S1 69%, S2 82%] and decreases when cells are grown in low serum media (LSM) [S1 44% of mean control, S2 55% of mean control]" — patient FIBROBLAST mtDNA: 69/82% cycling; 44/55% quiescent
- [PMID:25738457] "delivery of wild-type ABAT corrects for mtDNA copy number deficiency confirming that the ABAT protein plays a role in this dysfunction" — WT ABAT rescues patient fibroblasts
- [PMID:25738457] "MEFs show the same pattern of response to exposure to nucleosides: full rescue of mtDNA copy number when grown in the presence of dNTPs and depletion of mtDNA under all other growth conditions (Figure 5B)." — KEY experiment: dNTPs rescue, dNDPs/dNMPs do not (50 uM in medium)
- [PMID:25738457] "Subsequently, LSM was replaced with fresh LSM containing either dNMP, dNDP or dNTP (Sigma-Aldrich) each at a final concentration of 50uM." — method: nucleotides simply added to culture medium
- [PMID:25738457] "Co-immunoprecipitation studies show that ABAT physically interacts with SUCLG1, SUCLG2, SUCLA2, and NME4 (Figure 5D,E)." — co-IP
- [PMID:25738457] "HEK293T cells were transfected with tagged proteins using Lipofectamine 2000 (Invitrogen) and harvested 48 hours after transfection." — co-IP is of over-expressed HA/Myc-tagged proteins in HEK293T (not endogenous)
- [PMID:25738457] "with an already significant drop in mtDNA at 100uM dose, half the normal copy number of mtDNA at 200 uM, and one-third normal copy number at 300 uM (Figure 6A)" — vigabatrin in murine 661W photoreceptor cells
- [PMID:25738457] "Culturing cells under the same conditions but with the addition of dNTPs to the media completely prevents any depletion of mtDNA (Figure 6B)." — dNTP rescue of vigabatrin effect
- [PMID:25738457] "Further work is required to delineate the precise role that ABAT, SUCLAG1, SUCLAG2, and SUCLA2 each play in this process." — authors: biochemical role NOT defined
- [PMID:25738457] "Nucleoside rescue studies strongly support the hypothesis that ABAT and SCS play a role in the conversion of dNDPs to dNTPs." — inference rests on rescue pattern = "hypothesis"
- [PMID:25738457] "The relative levels of mtDNA copy number loss in subject cells whether cycling or quiescent are above the commonly accepted diagnostic threshold for being reported as abnormal (≤ 30% of control)" — patient-cell mtDNA is NOT in diagnostic depletion range
- [PMID:25738457] "Cultured skin fibroblasts from patients with MDS due to ABAT, SUCLA2, SUCLG1, or DGUOK all show levels of mtDNA within the diagnostic ‘normal’ range when grown in standard culture conditions." — normal-range mtDNA in cycling fibroblasts
- [PMID:25738457] "show some appreciable deficiencies but none outside the diagnostic normal range (Supplemental Fig 4)" — fibroblast ETC activities within normal range
- [PMID:25738457] "The fact that complex II activity is decreased in subjects with ABAT mutation suggests factors outside of decreased mtDNA copy number contribute to OXPHOS dysfunction in muscle" — complex II (nuclear-encoded) also low: not explained by mtDNA depletion
- [PMID:25738457] "In contrast to SUCLA2 and SUCLG1 patients, urine organic acids and lactate were normal in ABAT subjects." — no lactic acidosis / MMA in ABAT patients
- [PMID:25738457] "However, none of the individuals previously reported as having ABAT deficiency were noted to have mitochondrial dysfunction and no testing of mitochondrial biochemical function was reported." — earlier patients: no mitochondrial work-up
- [PMID:25738457] "It will be important to learn if the catabolism of GABA by ABAT is coordinated with the production of dNTPs in the mitochondria" — open question stated by authors
- [PMID:27903293] "Recent work demonstrated that ABAT has a second role in the mitochondrial nucleoside salvage pathway converting dNDPs to dNTPs [1]." — later restated as fact by same group
- [PMID:27903293] "mtDNA content decreased as dose increased and was diminished to 50% of control at the 200 uM dose which we have previously observed [1]" — vigabatrin in T98G glioblastoma cells (same lab replication)
- [PMID:27903293] "In normal media where cells are cycling, the reduction in mtDNA copy number is approximately 70 - 80% in all three patient cell lines" — ambiguous wording: 2015 paper gives 69-82% OF control, i.e. an 18-31% reduction
- [PMID:27903293] "Subject 1 shows 65% of control while Subjects 2 and 3 display 55%, a statistically significant difference" — patient fibroblasts in low serum
- [PMID:27903293] "Notably, both vigabatrin and patient mutations appear to compromise GABA-T activity more so than mtDNA copy number." — mtDNA effect smaller than enzyme effect
- [PMID:27903293] "Oxygraphic measurements of respiration in live cells demonstrated reduced capacity in basal and maximum respiration as well as reserve capacity (Fig. 3b-e). ATP production was also compromised to approximately 50%." — patient fibroblast bioenergetics
- [PMID:35216295] "However, our data does not support this hypothesis, as the inhibition of ABAT’s GABA catabolic activity did not reverse the protective effect of ABAT over-expression on palmitate-induced apoptosis in cardiomyocytes" — independent group: cardioprotection by ABAT over-expression NOT blocked by vigabatrin
- [PMID:35216295] "Thus, it seems that the role of ABAT in the mitochondrial DNA salvage pathway may depend on different cells/tissues and/or pathological conditions." — hedged conclusion
- [PMID:35216295] "ATP production and mtDNA copy number were similar in Tg-ABAT/tTA mice and their littermate controls fed an ND." — ~5-fold cardiac ABAT over-expression does not raise mtDNA at baseline
- [PMID:43028239] "Although these findings do not establish a direct role for ABAT in mtDNA replication or nucleotide salvage under DOX exposure" — 2026: association only
- [PMID:43028239] "The enzyme catalyzes the conversion of deoxynucleoside diphosphates (dNDPs) to deoxynucleoside triphosphates (dNTPs), thereby supplying essential substrates for mtDNA salvage synthesis [5]." — example of the claim being restated as direct catalysis (cites Besse 2015; no new biochemistry)
- [PMID:43028239] "However, because our study did not determine whether ABAT loss of function aggravates or directly induces cardiac injury, the significance of DOX-induced ABAT downregulation remains to be established." — no loss-of-function test
- [PMID:31133775] "a diagnosis of GABA-transaminase deficiency needs to be differentiated from mitochondrial diseases due to mutations in mitochondrial DNA (Besse et al., 2015)" — cited as differential, not as shared mechanism
- [PMID:27376954] "enzyme of GABA catabolism and mitochondrial nucleoside salvage. We report the" — claim propagated in clinical literature
- [PMID:25738457] "levels in subjects' fibroblasts. Nucleoside rescue and co-IP experiments" — abstract: evidence base = fibroblast mtDNA, nucleoside rescue, co-IP
- [PMID:25738457] "pinpoint that ABAT functions in the mitochondrial nucleoside salvage pathway to" — abstract wording (continues next line)
- [PMID:25738457] "facilitate conversion of dNDPs to dNTPs. Pharmacological inhibition of ABAT" — abstract says "facilitate", not "catalyse"
- [PMID:25738457] "Supplementation of either dA/GTP or dC/TTP but not dNDPs rescues mtDNA copy number in multiple cellular models of ABAT and SUCLA2 deficiency." — rescue by either purine or pyrimidine dNTP pair
- [PMID:25738457] "While NDPKs exhibit a lack of substrate specificity and can produce nucleoside triphosphates from all canonical nucleoside diphosphates" — the dNDP-to-dNTP chemistry is that of NDPK (NME4), not of a transaminase

#### K. Animal / cell models

- [PMID:20052547] "The underlying pathophysiology in GABA-T deficiency remains to be elucidated, and there is no animal model available." — no animal model (2010)
- [PMID:20052547] "inhibition of GABA-T by the irreversible inhibitor, vigabatrin, induces intramyelinic edema in dogs via GABA elevation (Peyster et al 1995)" — vigabatrin dog: intramyelinic oedema (parallels leukodystrophy/DWI)
- [PMID:31133775] "In a rat model, inhibition of ABAT with vigabatrin resulted in decreased ABAT activity in brain, liver, and kidney and significantly increased levels of GABA in liver, brain, and plasma (Qume and Fowler, 1996)." — rat pharmacological model
- [PMID:31133775] "Reversible changes on brain MRI including T2 hyperintensities in the basal ganglia, brainstem and dentate nucleus have been reported in patients taking vigabatrin for infantile spasms (Pearl et al., 2009)." — human pharmacological phenocopy
- [PMID:25485164] "Pharmacologic administration of vigabatrin, which reproduces the biochemical profile of GABA-T deficiency, produces MRI signal abnormalities" — vigabatrin phenocopy
- [PMID:25738457] "Mouse embryonic fibroblasts (MEFs) derived from a SUCLA2 −/− gene trap mouse (Donti et al., 2014) were also tested." — comparator model (SUCLA2, not ABAT)
- [PMID:25738457] "We tested if pharmacological inhibition of ABAT by vigabatrin causes depletion of mtDNA in murine retinal cells." — 661W cells
- [PMID:35216295] "The GABA catabolic activity assay confirmed an up-regulation of ABAT activity by about 5-fold in Tg-ABAT/tTA mouse hearts (Figure 2b)." — cardiac ABAT transgenic mouse
- [PMID:35216295] "cardiac specific ABAT over-expression prevented mtDNA depletion in HFD-fed mouse hearts" — HFD heart: mtDNA preserved by ABAT over-expression
- [PMID:35216295] "Furthermore, the protective effect of ABAT over-expression was not changed in palmitate-induced cardiomyocytes when ABAT’s GABA catabolic activity was inhibited with Vigabatrin (Figure 6b,c)." — protection independent of GABA-catabolic activity
- [PMID:43028239] "As shown in Figure 5A, DOX treatment significantly reduced mtDNA copy number, indicating impaired mitochondrial maintenance, whereas ABAT overexpression markedly restored mtDNA levels (Figure 5A)." — doxorubicin model
- [PMID:43028239] "full-length human ABAT cDNA is driven by a tTA-responsive promoter" — transgene is human ABAT


Not found in any cached text: an explicit statement that vigabatrin is contraindicated in GABA-T deficiency. The cached evidence is indirect (vigabatrin irreversibly inhibits the same enzyme; the R497H proband received it for hypsarrhythmia among other drugs "with minimum benefit" overall). The one paper whose title asserts vigabatrin-induced worsening (PMID:42809624) has no abstract and is not cached, so it cannot be quoted. The adult-sisters paper (PMID:30617166) reportedly states that GABAergic medications may be harmful **[web summary]**.

---

### 3. The mtDNA / nucleoside-salvage claim (Besse 2015, PMID:25738457)

Verbatim support is in section 2-J. Summary of what was and was not shown:

**Experiments and effect sizes**
1. Patient data (one family, L211F homozygous). Muscle biopsy of S1: respiratory-chain complexes I–IV < 35% of control, citrate synthase 240%, histochemistry normal. The cached text reports **no muscle mtDNA copy number**; the phrase used is "hallmarks of mitochondrial dysfunction in muscle". mtDNA was measured in **fibroblasts** only: 69% and 82% of control when cycling, 44% and 55% in low serum. The authors state these values are above the diagnostic depletion threshold (≤ 30% of control) and that fibroblast ETC activities were within the diagnostic normal range. Lactate and urine organic acids were normal.
2. shRNA knock-down in control fibroblasts (two 3'UTR hairpins, ~50% mRNA/protein): ~50% mtDNA copy number and ~50% membrane potential.
3. Allele test (pGIPZ-GW: shRNA + RNAi-resistant ORF) in fibroblasts: WT ORF rescues mtDNA; L211F, R220K, L478P, R92Q and "Q66del" do not. Besse 2016 repeated this in T98G cells with GABA-T activity measured in parallel (section 1).
4. WT ABAT delivered to patient fibroblasts corrects mtDNA copy number and membrane potential.
5. "Nucleoside rescue" (the experiment that places ABAT at dNDP → dNTP): quiescent patient fibroblasts, ABAT-shRNA fibroblasts, SUCLA2-patient fibroblasts and SUCLA2−/− MEFs recover mtDNA when the medium contains dNTPs (dATP+dGTP or dCTP+dTTP, 50 µM, 7 days) but not dNDPs or dNMPs; DGUOK cells recover with deoxypurines at any phosphorylation level.
6. Co-immunoprecipitation of HA/Myc-tagged, over-expressed proteins in HEK293T: ABAT with SUCLG1, SUCLG2, SUCLA2 and NME4.
7. Vigabatrin in quiescent murine 661W photoreceptor cells (10 days): mtDNA significantly down at 100 µM, half at 200 µM, one-third at 300 µM; prevented by 50 µM dNTPs. Besse 2016 reproduced the dose-response in T98G (mtDNA 50% and GABA-T 25% at 200 µM).
8. Sub-mitochondrial fractionation (HEK293): ABAT in the matrix.

**What ABAT is proposed to do.** The body text says ABAT "plays an essential role in the conversion of dNDPs to dNTPs"; the abstract says it acts "to facilitate conversion of dNDPs to dNTPs". Later papers restate this as catalysis ("The enzyme catalyzes the conversion of ... dNDPs ... to ... dNTPs", PMID:43028239).

**Was a direct catalytic activity on nucleotides demonstrated? No.** There is no assay of purified or immunoprecipitated ABAT with a nucleotide substrate anywhere in the cached text. The position in the pathway is inferred from (i) the dNTP-but-not-dNDP rescue pattern shared with SUCLA2-deficient cells and (ii) co-IP with succinyl-CoA synthetase subunits and the nucleoside-diphosphate kinase NME4. The authors themselves write that the rescue studies "support the hypothesis" and that "Further work is required to delineate the precise role that ABAT, SUCLAG1, SUCLAG2, and SUCLA2 each play in this process." The paper also notes that producing NTPs from NDPs is what NDPKs do. No dNTP pool measurement is reported.

**Reviewer observations (mine, not from the papers)**
- The inference requires exogenous dNTPs/dNDPs to reach mitochondria as such; charged nucleotides in culture medium are normally dephosphorylated before uptake, which the paper does not address. This weakens the step-specific reading of experiment 5.
- Vigabatrin is a mechanism-based inhibitor that forms a covalent adduct with the active-site lysine and PLP (PMID:14534310). That vigabatrin reproduces the mtDNA effect implies the PLP active site is needed, which fits "loss of GABA-shunt flux / GABA accumulation" at least as well as a separate nucleotide-handling function. PMID:35216295 draws the same link ("ABAT requires its GABA catabolic function for mitochondrial nucleoside metabolism").
- Besse 2016 itself notes that enzyme activity is always more reduced than mtDNA, and that vigabatrin-treated people have comparable in-vitro inhibition without the disease, concluding the damage is developmental.
- Complex II (wholly nuclear-encoded) was also low in muscle, which the authors acknowledge mtDNA depletion cannot explain.

**Later papers**
- Supportive, same laboratory: PMID:27903293 (T98G allele series, patient fibroblasts, vigabatrin dose-response).
- Independent, partial/indirect: PMID:35216295 (cardiac ABAT over-expression preserves mtDNA under high-fat diet, but protection in cardiomyocytes was not blocked by vigabatrin, so the authors say their data do "not support" the salvage-pathway explanation, and baseline mtDNA was unchanged by ~5-fold over-expression); PMID:43028239 (ABAT over-expression restores doxorubicin-induced mtDNA loss; authors state this does "not establish a direct role"; no loss-of-function arm).
- Reviews that list ABAT among mtDNA-maintenance / nucleotide-pool genes without new data (PubMed abstracts only): PMID:28215579, PMID:27906631. The latter asks "why defects in these enzymes affect dNTP synthesis".
- Alternative mitochondrial explanations (PubMed abstracts only): Drosophila gabat mutants show disrupted TCA intermediates, NAD+/NADH and ATP, attributed to loss of glutamate production by the GABA shunt (PMID:26124278); in murine chondrocytes Abat expression raises mitochondrial respiration and vigabatrin is protective (PMID:31534049).
- I found **no independent replication** of the dNDP → dNTP placement (no biochemical assay, no dNTP pool measurement, no second laboratory repeating the nucleotide-rescue or the endogenous interaction) and **no paper that explicitly disputes it**. Searches: PubMed "(ABAT OR GABA transaminase) AND (mtDNA OR mitochondrial DNA OR nucleoside)" (16 hits, all screened by title; those above read as abstracts). This is a limited search, not proof of absence.

**Do patients show mtDNA depletion clinically?**
- Muscle: only one patient (S1, L211F) has muscle data, and it is respiratory-chain enzymology, not mtDNA quantification.
- Fibroblasts: three patients (L211F sibs; P152S/G465R) show 44–82% of control (44% and 55% for the L211F sibs in low serum, PMID:25738457; 65% for P152S/G465R, PMID:27903293), i.e. mild reduction, not in the diagnostic range for depletion; clear only in quiescent culture.
- No other clinical report in the cache (Tsuji, Louro, Nagappa, Koenig, Hegde, Kennedy, Alammary) reports muscle biopsy, mtDNA copy number, lactic acidosis or other mitochondrial-disease markers; Alammary reports an MRS lactate peak that the authors attribute to respiratory acidosis. Koenig 2017 reportedly does not discuss mtDNA depletion **[web summary]**.
- Conclusion for curation: "mtDNA depletion syndrome" for ABAT rests on one family plus cell models from one laboratory. The GABA-catabolic defect is established by enzyme assay, metabolites and MRS in multiple families.

---

### 4. Animal and cell models relevant to mechanism

- No Abat knockout mouse or zebrafish mutant phenotype paper was found in my PubMed searches ("abat/GABA transaminase AND zebrafish/knockout mouse/Drosophila"; "Abat AND knockout mice AND GABA", 62 hits, first 25 screened by title only). Tsuji 2010 states "there is no animal model available". Absence here is a search result, not an established fact.
- Pharmacological model: vigabatrin. Rat: decreased ABAT activity in brain, liver, kidney and raised GABA in liver, brain, plasma (cited in 31133775). Dog: intramyelinic oedema (cited in 20052547), a plausible correlate of the patients' spongy leukodystrophy and restricted diffusion. Human infants on vigabatrin: reversible T2 hyperintensities in basal ganglia, brainstem, dentate (31133775, 25485164), the same regions affected in patients; plasma 2-pyrrolidinone rises as in patients.
- Drosophila gabat loss (PMID:26124278, PubMed abstract only; [DOI](https://doi.org/10.1074/jbc.M114.602276)): increased sleep, failure to survive on carbohydrate media, rescued by neuronal or glial expression; metabolic phenotype attributed to glutamate, sleep phenotype independent of glutamate. The sleep increase parallels patient hypersomnolence.
- Mouse hippocampal slices (PMID:41819842, PubMed abstract only; [DOI](https://doi.org/10.1523/JNEUROSCI.1075-25.2026)): vigabatrin suppresses epileptiform discharges via GABA-B receptors/GIRK and requires GAT1.
- Cells: human fibroblasts (patient and shRNA), T98G glioblastoma (allele series), HEK293/HEK293T (fractionation, co-IP), murine 661W photoreceptor cells (vigabatrin), HEK-293 expression of 10 missense variants (40414180), E. coli recombinant R220K (10407778).
- Cardiac transgenic mouse over-expressing human ABAT (35216295, 43028239): gain-of-function only; protective against high-fat-diet and doxorubicin injury; no neurological or loss-of-function data.
- Human recombinant brain enzyme mutagenesis: K357 (PLP binding) and C321 (inter-subunit disulfide; all C321 mutants inactive) (15650327, 15528998).
- Rat: cDNA encodes active enzyme, expressed in GABAergic cerebellar neurons and in liver/kidney/testis (8133261); enzyme is identical to β-alanine–oxoglutarate aminotransferase I with tissue-specific N-terminal processing (10447691).
- Not found in the cache or in my searches: a paper demonstrating the ABAT–SSADH (ALDH5A1) physical interaction (UniProt carries "succinate-semialdehyde dehydrogenase binding" by ISS only); a human GABA-AT crystal or cryo-EM structure; a functional study of the [2Fe-2S] cluster; β-aminoisobutyrate transamination by ABAT. The β-alanine activity is supported only by the 1984 abstract's wording and the rat β-AlaAT I identity.

---

### 5. Open questions and contradictions

1. **Is the dNDP → dNTP role real, and is it a catalytic activity?** No direct assay; one laboratory; later independent data are gain-of-function and partly contradictory (section 3). A transaminase has no obvious phosphotransfer chemistry, and the partner NME4 is the kinase.
2. **Matrix vs inner membrane.** Besse 2015 shows matrix by fractionation; Besse 2016 writes "functions in the mitochondrial inner membrane" with no new data. Treat as a wording error.
3. **Disulfide vs iron–sulfur cluster.** Human brain enzyme: Cys321 forms an inter-subunit disulfide and is "essential" (15528998). Pig liver structure: a [2Fe-2S] cluster "of yet unknown function" at the dimer centre (14534310). The abstracts do not reconcile these, and no cached paper tests what the cluster does.
4. **Variant classification disagreements.** P152S: 61% activity in T98G (27903293) vs "strong structural and catalytic defects" in HEK-293 (40414180). L211F: normal protein level in patient fibroblasts (25738457) vs "structural" defect class (40414180). R92Q: mildest in both cell systems, yet ranked among the most destabilising by simulation (37446113 abstract). Residual-activity numbers from over-expression systems should not be compared across papers.
5. **Genotype–phenotype is only partly coherent.** Supports a gradient: biallelic nonsense = death within 2 months; two mild alleles (P152S/G465R) = mildest infantile case; homozygous R92Q reportedly gives an adult ambulant phenotype **[web summary]** while R92Q over a deletion gives a severe one. Against: R220K retains 20–25% activity yet the index sibs died early; G465D (substantial activity) gives profound delay; the R497H adults have no functional or biochemical data at all.
6. **Hyper- vs hyporeflexia.** Classic descriptions say hyperreflexia (6148708, 10407778, 20052547, 30644311); Louro reports "lower-limb hyporeflexia" (27376954), Alammary hyporeflexia in a neonate, and the adult R92Q sisters hyporeflexia **[web summary]**.
7. **Accelerated growth / GH is not universal.** Present in the first three patients and Louro; explicitly absent in the R497H brothers; β-alanine and homocarnosine were not detectable in the Tsuji patient although raised in the index case.
8. **Seizures are not universal** (Besse 2016 Subject 1 at 18 months; Kennedy Patients 3 and 4), although Parviz 2014 states all patients have seizures.
9. **Why does chronic vigabatrin not cause the disease?** Comparable in-vitro inhibition; authors propose a developmental (embryonic) window. Untested.
10. **Paradox of seizures with GABA excess**: hypotheses only (depolarising GABA in immature neurons, receptor down-regulation, inhibition of interneurons); no ABAT-specific experimental data in the cache.
11. **Unconfirmed diagnoses.** R497H family (30644311) and G106S case (33768830) have genotype without GABA or enzyme confirmation; Y426* has plasma/urine GABA but no CSF, MRS or enzyme data. Cerebellar/vermis dysplasia and diabetes insipidus appear only in these most severe neonatal cases (Y426*, G106S) and their link to ABAT is unproven.
12. **Patient identity overlaps** are inferred, not stated: Koenig's 10 patients appear to include Jaeken sibs, Tsuji patient, L211F sibs, Besse 2016 Subject 1, Louro and probably Nagappa. Ethnicity of Besse 2016 Subject 1 is "European ancestry" in 27903293 but "Hispanic" in Kennedy Table 1 for the same genotype.
13. **Minor source errors to avoid quoting as fact**: 41573381 calls 4-hydroxybutyrate "the immediate precursor of GABA" and writes "α‐aminobutyric acid transaminase" for the 1984 liver assay; 27903293 swaps Families 3 and 4 in the text; 10407778 writes "A-to-G" for an Arg→Lys change.

---

### 6. Additional PubMed records consulted (not in cache; abstracts only unless marked)

According to PubMed:
- PMID:30617166, Paroxysmal dyskinesias with drowsiness and thalamic lesions in GABA transaminase deficiency, Neurology 2019. No PubMed abstract; details above are from a web summary of PMC6340345. [DOI](https://doi.org/10.1212/WNL.0000000000006744)
- PMID:33768830, GABA transaminase deficiency. Case report and literature review, Clin Case Rep 2021. Abstract names no variant; details from a web summary of PMC7981681. [DOI](https://doi.org/10.1002/ccr3.3753)
- PMID:42809624, Vigabatrin-Induced Worsening of Epileptic Spasms - A Clue to GABA-Transaminase Deficiency, Ann Indian Acad Neurol 2026. No abstract. [DOI](https://doi.org/10.4103/aian.aian_664_26)
- PMID:37446113, Computational Exploration of the Effects of Mutations on GABA Aminotransferase in GABA Aminotransferase Deficiency, Int J Mol Sci 2023. Abstract: MD simulation of seven variants; "P152S, Q296H, and R92Q play a more critical role in the structural instability" than G465R, L211F, L478P, R220K. [DOI](https://doi.org/10.3390/ijms241310933)
- PMID:28215579, Mitochondrial DNA maintenance defects (review, 2017): lists ABAT among genes maintaining the mitochondrial nucleotide pool. [DOI](https://doi.org/10.1016/j.bbadis.2017.02.017)
- PMID:27906631, Mitochondrial purine and pyrimidine metabolism and beyond (review, 2016): lists ABAT with SUCLA2/SUCLG1/MPV17 as "enzymes in other metabolic pathways" causing MDS and asks why. [DOI](https://doi.org/10.1080/15257770.2015.1125001)
- PMID:26124278, Independent Effects of GABA Transaminase (GABAT) on Metabolic and Sleep Homeostasis (Drosophila), J Biol Chem 2015. [DOI](https://doi.org/10.1074/jbc.M114.602276)
- PMID:31534049, Inhibition of 4-aminobutyrate aminotransferase protects against injury-induced osteoarthritis in mice, JCI Insight 2019. [DOI](https://doi.org/10.1172/jci.insight.128568)
- PMID:41819842, Suppression of in vitro epileptiform activity by GABA transaminase inhibition is dependent on GABA-B receptors and GAT1, J Neurosci 2026. [DOI](https://doi.org/10.1523/JNEUROSCI.1075-25.2026)
- PMID:35449147, untargeted metabolomics networks including GABA-transaminase deficiency, Sci Rep 2022. [DOI](https://doi.org/10.1038/s41598-022-10415-5)
- PMID:32082103, corrigendum to Kennedy 2019. [DOI](https://doi.org/10.3389/fnins.2019.01344)
- Koenig 2017 (PMID:28411234) web summary of PMC5444310. [DOI](https://doi.org/10.1212/WNL.0000000000003936)
- Cancer/other ABAT papers returned by searches and judged not relevant to the Mendelian disease or mechanism: 30662552, 35847853, 39972344, 33404980, 32804142 (titles/abstracts only).
- Hits not opened (title lists only): 17690069, 15021235, 14984687, 7957393, 8412016, 2079831, 23842532 (older reviews/reports returned by the "GABA-transaminase deficiency" search), and results 26–62 of the Abat knockout search.


## OpenScientist jobs (status 2026-11-28)

- `ABAT-hypotheses/mtdna-nucleoside-salvage-role/openscientist.md`: completed. Verdict: direct
  dNDP-to-dNTP conversion by ABAT refuted (no kinase fold or nucleotide-binding motif; local
  alignments to mitochondrial nucleotide kinases score within a shuffled-sequence null), mtDNA
  phenotype weakly supported and singly sourced (138 citing papers screened, none replicates the
  biochemistry), GABA-independent mitochondrial role partially supported by gain of function only.
  Agrees with the held-out review position (knowledge gap, no annotation). The report does not
  contain the local RESULTS.md. Its taurine-depletion alternative for the vigabatrin result is a
  lead only; not verified here.
- `ABAT-hypotheses/cys321-interchain-disulfide/openscientist.md`: completed. Refutes the
  interchain disulfide: Cys321 SG-SG 38.04 +/- 0.19 A across 14 dimers in 7 pig structures (37.6 A
  in my 1OHV measurement), Cys321 buried, cysteine at 321 only in mammals; the [2Fe-2S] cluster on
  Cys163/Cys166 of both subunits is the inter-subunit bridge. It also notes that GO:0051537 is
  missing from GABA-AT orthologs, in line with the NEW row proposed here. The report does not
  contain the local RESULTS.md. Its suggestion that 2-mercaptoethanol disassembles the cluster
  (explaining the dissociable 100 kDa species) is a hypothesis.
- Gene-level `just deep-research-openscientist human ABAT`: launched twice; the first run died
  with the session interruption and the second ended without writing a report (no error in the
  log, process gone after a session restart). No `ABAT-deep-research-openscientist.md` exists.

## Additional checks (2026-11-28, prompted by the dismech curation session; both re-run here)

- Genomics England PanelApp (`/api/v1/genes/ABAT/`): ABAT is green (confidence 3) for
  "Mitochondrial DNA depletion syndrome" on panels 533, 539 and 112, each citing only
  PMID:25738457. The mtDNA role is therefore in diagnostic use without independent replication.
- IMPC (`genotype-phenotype` core, marker_symbol:Abat): homozygotes show "preweaning lethality,
  complete penetrance" (Viability Primary Screen, 3 records); heterozygotes "decreased erythrocyte
  cell number". This corrects my earlier statement that no germline knockout data exist. A
  high-throughput lethality call shows the gene is required, not what it does, so it supports no
  molecular-function or process annotation by itself.


## 2026-12 follow-up: reconciliation with the dismech entry

The dismech GABA-transaminase deficiency entry was reconciled against this review and adopted
its core function (GO:0034386 in GO:0009450 and GO:0006540, matrix, homodimer GO:0032144), with
the nucleotide role lowered to hypothetical. Three leads came back for this side; each was
checked against the cached sources before changing anything.

1. **Beta-alanine.** [source: PMID:11238307 "RESULTS: GABA-T-deficient lymphoblasts showed diminished enzyme activity, with"]
   (abstract continues: both [15N]GABA and [15N]beta-alanine as substrate; vigabatrin inhibits
   both) and [source: PMID:11238307 "transaminases are identical."]. Together with CSF beta-alanine
   accumulation in the first patient (PMID:6148708) this is human evidence that ABAT catalyses
   the first step of beta-alanine breakdown. Added `GO:0019484` beta-alanine catabolic process
   as a NEW, non-core row (IMP, PMID:11238307). Bar for NEW: the enzyme does the step
   (participation, not necessity); comparator query by term id across all species returns
   positives (rat Aldh6a1 IDA; Arabidopsis POP2, the plant GABA transaminase, IMP), so a
   same-role enzyme already carries the term; term verified live in QuickGO, not obsolete, not
   an ancestor or descendant of another term on the gene. GO has no beta-alanine:2-oxoglutarate
   activity term (only pyruvate-dependent GO:0016223), raised as a question. The GO:0047298
   reason now separates beta-alanine (human evidence) from aminoisobutyrate (rat only).
2. **Nucleoside-salvage gap tightened.** The 2015 paper contains no dNTP pool measurement
   ("nucleotide pools" there are the supplements added to the medium). In the 2016 vigabatrin
   series [source: PMID:27903293 "Like mtDNA content, GABA-T activity diminished with increasing dose of Vigabatrin and uniformly showed greater compromise compared to control than mtDNA content at every dose."],
   so the mtDNA effect tracks loss of catalysis. This favours lost transaminase flux over a
   transaminase-independent second function; it does not exclude the latter. Still a knowledge
   gap, still no annotation.
3. **Core function quote** from PMID:27903293 replaced with one about GABA-T activity only, so
   the core function no longer cites a sentence that also asserts the mtDNA role. Review status
   set to DRAFT, the value `update-status` computes (the command reported the mismatch but did
   not write it).

Considered and left unchanged: GO:0006540 and GO:0009450 in the core function (ABAT performs a
step of both; GABA clearance is what fails in the disease), GO:0032144, GO:0032145 non-core,
GO:0051537 NEW non-core, and the module not modelling the nucleotide role.

Left for separate PRs (curation gaps, not knowledge gaps): the PTHR43206 family review's
`GO:0047298` scope reason could now cite PMID:11238307 as the human evidence for beta-alanine;
human ALDH6A1 lacks `GO:0019484` although rat Aldh6a1 carries it by IDA. Arabidopsis POP2, used
as a comparator for `GO:0019484`, is the pyruvate/glyoxylate-dependent GABA transaminase
(PMID:19264755 in the gaba_shunt module), so it shares the pathway step with ABAT, not the
exact reaction. A UniProt source defect (CHECK) asks whether the "By similarity" tag on the
beta-alanine conversion can be upgraded to PMID:11238307.
