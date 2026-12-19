# TSKU (Tsukushi, Q8WUA8) — research notes

Human TSKU, HGNC:28850, 353 aa precursor with a 16-residue signal peptide, LRRNT domain and
10 leucine-rich repeats, two predicted N-glycosylation sites. Classified by UniProt in the
leucine-rich repeat family and by the proteoglycan nomenclature review as a **non-canonical
class IV small leucine-rich proteoglycan (SLRP)** [PMID:25701227, "This non-canonical class of
SLRPs includes chondroadherin [577], nyctalopin [578,579] and tsukushi [580]."]. No
transmembrane segment; UniProt records the location as `SUBCELLULAR LOCATION: Secreted`
(by similarity to mouse Q8CBR6).

## Why this gene is in the batch

Every GOA row for human TSKU is non-experimental: 19 ISS rows transferred by curator judgment
from mouse Tsku (Q8CBR6, GO_REF:0000024), 14 Ensembl-Compara IEA projections of the same mouse
annotations (GO_REF:0000107), one combined-IEA `extracellular region` row (GO_REF:0000120,
which includes the UniProt `SL-0243` Secreted subcellular-location mapping), one ARBA IEA row
and one GO_Central TAS row for `gel phase of interstitial matrix`. There is not a single IDA,
IMP, IPI or IGI row on the human protein. PAN-GO carries nothing (`DR PAN-GO; Q8WUA8; 0 GO
annotations based on evolutionary models`), and the GOA file has no Reactome rows, so there is
no Reactome identifier on this gene to check against the local `reactome/` cache. (The Affinage
file names `R-HSA-1430728 Metabolism` as its own grounding; no cached file
`reactome/R-HSA-1430728.md` exists in this repository, so nothing is quoted from it, and a
top-level "Metabolism" pathway would carry no annotation weight in any case.)

## Molecular activity: an extracellular binder of pathway ligands and receptors

This is the heart of the gene, and it is the part GOA under-represents (one MF row).

- **TGF-β1 binding.** Mouse study: "Biochemical analysis indicates that TSK directly binds to
  TGF-β1." [PMID:22995554]. This is the experiment behind the single GOA MF row
  (`GO:0050431 transforming growth factor beta binding`).
- **Frizzled binding (not in GOA).** TSK binds the Wnt-receptor CRD directly and competes with
  the ligand: "We show that the secreted protein Tsukushi (TSK) functions as a Wnt signaling
  inhibitor by binding directly to the cysteine-rich domain of Fzd4 with an affinity of 2.3 ×
  10(-10) M and competing with Wnt2b" [PMID:21856951, chick eye system *(superseded: the binding species is not stated in the
  abstract; MGI curates it as mouse Tsku with mouse Fzd4; see Independent review fixes)*]. Independently for a
  second Frizzled, in mouse: "We found that Fzd3 binds TSK with high affinity in vitro [Kd
  (dissociation constant) = 2.7 × 10−10 M]" [PMID:33790026]. Two receptors, two labs, two
  sub-nanomolar affinities — this is the best-supported biochemical activity of the protein and
  there is no GO row for it. Proposed as a NEW `GO:0005109 frizzled binding` row (ISS; the
  measurements are on the chick and mouse proteins *(superseded: both Frizzled bindings are
  on the mouse protein; see Independent review fixes)*).
- **BMP binding (not in GOA).** The founding biochemistry, in chick and Xenopus: C-TSK "binds
  directly to both BMP and chordin and forms a ternary complex with them." [PMID:15363410], and
  "Similarly to its chick homolog, X-TSK works as a BMP antagonist by direct binding to BMP4."
  [PMID:16319115]. Mouse corroboration is genetic/indirect ("our results revealed that TSK
  interacted with Sox2 and BMP4 to control stereocilia formation in the inner hair cells."
  [PMID:32127020]). Proposed as a NEW `GO:0036122 BMP binding` row (ISS), with the species
  stated: no mammalian direct-binding measurement exists.
- **CCN2/CTGF binding.** The one interaction assayed with human TSKU in UniProt's curation
  (`ECO:0000269|PubMed:30232710`): "Co-precipitation assay and Surface Plasmon Resonance
  measurement showed their direct binding with the Kd value 15.3 nM." [PMID:30232710]. The
  abstract does not state which species' proteins were used, and the only GO term this would
  support is bare `GO:0005515 protein binding`, which this project does not annotate, so no row
  is proposed. Worth a `suggested_questions` entry: whether a CCN/CTGF-specific binding term
  should exist.
- Other reported partners with no row and no term proposed here: netrin-1 and FGF10
  [PMID:34061311], Delta/X-delta-1 [PMID:16319115, "X-TSK directly binds to the extracellular
  region of X-delta-1, and modulates Delta-dependent Notch activity."].

## Processes

### Wnt pathway inhibition (core)
Chick overexpression antagonises Wnt2b-dependent peripheral eye fates and mouse loss of
function does the reverse: "targeted inactivation of the TSK gene in mice causes expansion of
the ciliary body and up-regulation of Wnt2b and Fzd4 expression in the developing peripheral
eye." [PMID:21856951]. In the mouse subventricular zone the same logic holds at a second
Frizzled: Wnt-pathway genes are up in the knockout, Fzd3 binds TSK, and a small-molecule Wnt
inhibitor rescues the ventricular phenotype [PMID:33790026]. Supports `GO:0030178` (ACCEPT) and,
downstream, the eye rows (`GO:0043010`, `GO:0061073`, non-core).

### TGF-β1 availability, myofibroblast differentiation, wound healing (core → non-core chain)
Mouse wound model: "TSK−/− mice expressed substantially higher levels of TGF-β1, IL-6, and
Stat3 in comparison to WT mice during wound healing" and, in vitro, "TSK combined with TGF-β1
inhibited myofibroblast differentiation in a manner dependent on extracellular TSK protein
concentration" [PMID:25159578]. The protein's own work is restraining TGF-β1 and blocking the
differentiation step (`GO:0032911`, `GO:1904761`: ACCEPT *(superseded for GO:0032911: now
KEEP_AS_NON_CORE; see Independent review fixes)*); "wound healing" (`GO:0042060`) is the
organism-level outcome (non-core). Hair cycle: "Targeted disruption of the TSK gene causes the
hair cycle to be delayed with low levels of TGF-β1 and phosphorylated Smad2/3 (pSmad2/3)
expression." [PMID:22995554] (`GO:0042635`, non-core).

*Caveat recorded in the review:* the direction is not universal. In hamsters overexpressing TSK
in liver, "transforming growth factor β1 (Tgf-β1) was found to be upregulated in the liver of
AAV-TSK hamsters" [PMID:42476420] — opposite sign, different tissue and species. The wound-model
rows are kept, with this noted.

### Axon outgrowth inhibition and forebrain commissures
Direct activity on neurons: "TSK bound to and provided growth inhibitory signals
dose-dependently to AON and cortical axons in outgrowth assay." and "TSK also induced growth
cone collapse when applied acutely to these cultured neurons." [PMID:23206892]. Anatomical
consequence in the mouse: "In mice lacking TSK, the aAC and the pAC axons fail to cross the
midline, leading to an almost total absence of the AC in adult mice." [PMID:21055390]. So
`GO:0010977` is mechanism (ACCEPT) and `GO:0021960 anterior commissure morphogenesis` is the
outcome (non-core).

### Neural stem cells, hippocampus, hydrocephalus
Hippocampus: "Hippocampal dimensions are affected in TSK knockout mice (TSK-KO) as shown by
reduced size of hippocampus and dentate gyrus (DG)." and "the terminal differentiation of NSCs
in TSK-KO was disturbed as the differentiation to neuronal cell lineage was increased while the
percentages of astrocytes and oligodendrocytes were decreased" [PMID:31983064] (`GO:0021766`,
non-core). SVZ/ventricle: TSK is made by ependymal cells, is present in CSF, and its loss gives
communicating hydrocephalus; wild-type but not mutant protein injected into the ventricle
rescues it [PMID:33790026]. Newer work extends this to the neocortex: increased astrogliogenesis
at the expense of neurogenesis in TSK-deficient mouse neocortex [PMID:42217743]. No row exists
for a ventricle/SVZ process and none is proposed: the published mechanism runs through Wnt
inhibition, which `GO:0030178` already carries.

**Closest thing to human genetic evidence.** [PMID:33790026] sequenced TSK in a human cohort:
"we performed TSK amplicon sequencing of combined genomic DNA isolated from 13 Japanese patients
with congenital hydrocephalus and identified four missense variants in the TSK coding region
(table S1)." The four changes (R208C, S248N, V308I, D344E) are each already in UniProt as common
dbSNP variants (VAR_028725, VAR_028726, VAR_028727, VAR_026726; rs3740772, rs11236938,
rs3740771, rs1149621), and D344E could not even be modelled in mouse because the mouse residue
is already Glu. The functional work that follows is entirely on the **mouse** protein carrying
the corresponding substitutions: "the binding was abolished in the lmTSK mutant" and
"intraventricular injection of WT-TSK protein prevented LV expansion in TSK-KO mice, but lmTSK
protein lacked this biological activity". This is suggestive but it is **not** human
experimental evidence for any GO term, and no human disease gene-level claim is made in this
review.

### Hepatokine: cholesterol handling and energy balance
TSKU is liver-enriched in human (`DR HPA; ENSG00000182704; Tissue enhanced (liver).`) and
behaves as a secreted hepatokine.
- Human observational: "hepatic TSK expression is also associated with steatosis, and its
  circulating levels are markedly increased in patients suffering from acetaminophen-induced
  acute liver failure (ALF), a condition linked to severe hepatic inflammation." and "plasma TSK
  levels were markedly elevated in many patients tested upon admission (10 out of 26)."
  [PMID:31391339]. These establish that the **human** protein is secreted and circulates — the
  one place human data bear directly on a GOA row (`extracellular region`). They do not
  establish a human function.
- Mouse gain/loss of function: "TSK reduces circulating HDL cholesterol, lowers cholesterol
  efflux capacity, and decreases cholesterol-to-bile acid conversion in the liver." and "TSK
  reduced the expression of Cyp7a1 and Cyp8b1 , two rate-limiting enzymes regulating BA
  synthesis in hepatocytes." [PMID:31391339].
- Hamster (CETP-expressing, so closer to human lipoprotein biology): "TSK overexpression impaired
  RCT by suppressing apoA-I expression, reducing HDL-mediated cholesterol efflux, and thereby
  attenuating macrophage-to-feces cholesterol transport." [PMID:42476420].
- The direction matters for curation. Every experiment shows TSK **lowering** efflux, so
  `involved_in cholesterol efflux` (`GO:0033344`) states the wrong relation as well as the wrong
  role: the protein is not a participant in efflux but a secreted negative regulator of it.
  Both `GO:0033344` rows are MODIFYed to `GO:0090370 negative regulation of cholesterol efflux`
  (a sign correction, the long-standing non-refinement use of MODIFY).
- `GO:0008203 cholesterol metabolic process` asserts participation in cholesterol metabolism
  itself. TSKU catalyses no step and supplies no scaffold or cofactor to one; it changes
  hepatocyte transcription of `Cyp7a1`/`Cyp8b1` and circulating HDL from outside the cell. The
  regulatory claim is carried by `GO:0042632 cholesterol homeostasis` and by the MODIFYed
  efflux rows, so both `GO:0008203` rows are marked over-annotated.
- Energy balance is genuinely contested and UniProt says so in its own FUNCTION block ("In one
  study, shown to negatively regulate sympathetic innervation in brown fat... In another study,
  shown not to affect brown fat thermogenic capacity"). Pro: "TSK deficiency increases
  sympathetic innervation and norepinephrine release in adipose tissue, leading to enhanced
  adrenergic signaling and thermogenesis, attenuation of brown fat whitening and protection from
  diet-induced obesity in mice." [PMID:31535079]; "TSK inactivation restores energy balance,
  ameliorates hyperphagia, and improves metabolic health in MC4R-deficient mice."
  [PMID:34183373]. Con, from an independent group: "The loss of TSK did not affect the
  thermogenic activation of BAT." and "TSK is not a significant regulator of BAT thermogenesis
  and is unlikely to represent an effective target to prevent obesity and improve glucose
  homeostasis." [PMID:31767170]. `GO:0097009 energy homeostasis` is kept as non-core with the
  conflict recorded, because the MC4R-double-knockout result is not addressed by the negative
  study.
- Hepatic lipid accumulation downstream of HIF1α [PMID:39832609] is abstract-only in the cache
  and rests on a pharmacological inhibitor; no row is proposed.

### Skeleton, muscle, inner ear
- Bone: "TSK-/- mice exhibited decreased weight and short stature at 3 weeks of age due to
  decreased longitudinal bone growth coupled with low bone mass." and, in a chondrogenic line,
  "decreased TSK expression induced down-regulation of key chondrogenic marker gene expression
  and up-regulation of mid-to-late chondrogenic markers gene expression." [PMID:30271858]
  (`GO:0098868`, `GO:0003431`; non-core).
- Muscle (not in GOA): mouse Tsk nulls lose slow-twitch myofibrillar gene expression, grip
  strength and endurance, and regenerate poorly [PMID:35025761]. Not proposed as a NEW row: the
  phenotypes are organism-level, the mechanism is unidentified, and adult re-expression fails to
  rescue, so which step the protein performs is unknown. Recorded as a suggested question
  instead.
- Inner ear: "TSK deficiency in mice resulted in the formation of abnormal stereocilia in the
  inner hair cells and hearing loss but not in the loss of these cells." [PMID:32127020]
  (`GO:0060122`, non-core); vestibular canal defects in a later paper [PMID:34061311].

## `gel phase of interstitial matrix` (GO:0140150) — the one row I would challenge

Two rows carry it: an ARBA machine-learning IEA (`ARBA:ARBA00096892`) and a GO_Central TAS keyed
to [PMID:25701227]. The term's definition names SLRPs as constituents of the interstitial gel,
and the cited review assigns tsukushi to class IV, so the chain is: *tsukushi is an SLRP → SLRPs
compose the interstitial gel → tsukushi is active in the interstitial gel*. The review itself
never says where tsukushi is; its only tsukushi statements are the class assignment and its
signalling activities ("Tsukushi has important regulatory functions insofar as it is involved in
modulating BMP and Wnt signaling pathways"), and it flags the class as non-canonical. Meanwhile
the pools where TSKU protein has actually been detected are blood plasma/serum [PMID:31391339]
and cerebrospinal fluid [PMID:33790026] — neither is the interstitial matrix gel. Both rows are
marked over-annotated and a `WRONG_TERM` source defect is recorded against GO_CENTRAL as a
`CHECK` query (confidence SUSPECTED), suggesting `GO:0005576` instead.

## Open questions

1. Does human TSKU itself bind FZD4/FZD3, BMP4 or TGF-β1? Every binding measurement is on a
   chick, Xenopus or mouse protein. The human protein is 85% identical to mouse
   ("Human and mouse TSK sequences share 85% protein identity (fig. S6C).", [PMID:33790026]), so
   the transfers are reasonable, but no human assay exists.
2. Is TSKU a proteoglycan in the strict sense in human? Chick C-TSK is N-glycosylated
   ("N-glycosidase F treatment reduces the size to 41 kDa, which is similar to the predicted
   nonmodified form, indicating existence of N-glycosylation." [PMID:15363410]); human
   GlyConnect/GlyGen records list O-linked glycans, but no GAG chain has been demonstrated.
3. Which receptor or co-receptor transduces the axon-growth-inhibitory signal?
4. Does the hepatokine act on a liver/adipose receptor, or purely by sequestering TGF-β
   superfamily ligands in circulation? This is what would turn the metabolic rows into a
   mechanism.
5. Should GO have a term for the ligand-sequestering/receptor-competing activity of
   non-canonical SLRPs, or is `frizzled binding` + `negative regulation of Wnt signaling
   pathway` enough?

## Assessment of the Affinage file

Accurate as far as it goes and well cited: the hepatokine framing, the MC4R cross-talk, the bone
and muscle work are all faithful to the papers. Two defects worth recording. (1) It omits the
entire Wnt/BMP/TGF-β binding literature — the FZD4 and FZD3 affinity measurements, the BMP4 and
chordin ternary complex, the direct TGF-β1 binding — which is exactly the molecular evidence a
GO review needs, and its "molecular_activity" field is blank as a result. Its statement that
"The molecular partners and biochemical mechanism by which secreted TSKU transduces these
effects have not been characterized in the available corpus" is therefore true only of the
corpus it read, not of the literature. (2) Its mechanistic narrative presents the MC4R, bone and
muscle findings without saying they are mouse; one of its dated findings (PMID:31767170) is the
negative BAT result, which it reports fairly, but the narrative paragraph still asserts the
positive energy-expenditure role without flagging the conflict. Its Reactome grounding
(`R-HSA-1430728 Metabolism`) is too general to be useful.

## Independent review fixes

Applied after an independent review of this file (2026-12-14):

- **GO:0010468 regulation of gene expression (ISS):** added the GOA WITH/FROM
  UniProtKB:Q8CBR6 (mouse Tsku) as supporting_entities, as on the other ISS rows. Its
  TOO_GENERAL reason now says GO:0032911 is "kept" rather than "accepted"; GO:0032911 is still
  a descendant of GO:0010468 (QuickGO, is_a/part_of).
- **NEW GO:0005109 frizzled binding (ISS):** supporting_entities set to UniProtKB:Q8CBR6.
  QuickGO shows mouse Tsku Q8CBR6 with GO:0005515 IPI from PMID:21856951 (MGI, 2012) with
  PR:Q61088, which the EBI proteins API resolves to FZD4_MOUSE. PMID:21856951 is cached as
  abstract only and does not give the binding species (its chick work is the eye
  overexpression), so the earlier "chick protein" wording is withdrawn: both Frizzled bindings
  (FZD4, PMID:21856951; FZD3, PMID:33790026) are on the mouse protein, and no human binding
  experiment exists. The same correction was made on the negative regulation of Wnt signaling
  row and in the PMID:21856951 reference notes.
- **NEW GO:0036122 BMP binding (ISS):** supporting_entities set to UniProtKB:Q65Z91 (TSK_CHICK,
  Gallus gallus TSKU; PMID:15363410) and UniProtKB:Q65YW8 (TSKA_XENLA, Xenopus laevis tsku.L;
  PMID:16319115), both checked in the EBI proteins API, whose entries cite those papers.
- **GO:0032911 negative regulation of TGF-beta1 production (IEA and ISS): ACCEPT →
  KEEP_AS_NON_CORE**, and removed from the TGF-beta core function's directly_involved_in
  (GO:1904761 with GO:0050431 stays). The protein's measured activity is TGF-beta1 binding,
  which restrains the cytokine's action rather than its production; the raised Tgfb1 in mouse
  knockout wounds may be downstream, and hamster liver data go the other way. The core
  description now reads that TSKU binds TGF-beta1 and restrains its action, and that loss of TSK
  raises TGF-beta1 output in mouse wounds.
- **GO:0140150 TAS source defect:** the explanation now matches corrected_value: it suggests
  repointing the row to GO:0005576 extracellular region (still a SUSPECTED CHECK query).
- **Duplicate extracellular-region ISS rows:** GOA carries two identical
  `located_in GO:0005576 ISS GO_REF:0000024 UniProtKB:Q8CBR6` rows, dated 20201117 and
  20210128. The review collapses them into one ISS row.

### Second-round review fixes (PR 8914 bot findings)

- **Duplicate extracellular-region ISS rows (finding 3):** the bullet above is now backed by a
  structured defect rather than prose alone. The ISS row carries a `DUPLICATE_ASSERTION` source
  defect (UNIPROT, slot Date, `requested_change: CHECK`, confidence SUSPECTED, no deletion
  requested), matching the pattern used on GABRA6, and the row's reason now says explicitly that
  the review collapses the GOA pair (20210128, 20201117) into one row. QuickGO for the mouse donor
  Q8CBR6 shows several UniProt-assigned extracellular-region rows of its own (IDA PMID:31391339,
  IDA PMID:31535079, EXP PMID:30595550, and a NOT|located_in IMP from PMID:31767170), one of them
  dated 20201117, so one transfer per donor annotation is a live explanation and no CONFIRMED
  defect is filed.
- **record_section (finding 4):** backfilled with `ai-gene-review backfill-record-sections`; the
  two annotation-level UniProt quotes now carry their sections (CC:SUBCELLULAR LOCATION,
  FT:SIGNAL), alongside the reference-level ones that already had them.
