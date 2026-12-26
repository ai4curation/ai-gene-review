# PSEN1 Notes

## 2026-06-19

Manual notes created because provider deep research was unavailable in this run.
`just deep-research-falcon human PSEN1 --fallback perplexity-lite` stayed silent
without writing an artifact before interruption, and direct
`just deep-research-perplexity-lite human PSEN1` failed with a Perplexity 401
insufficient-quota error. Per project instructions, no provider-named
deep-research file was written manually.

Core biology: PSEN1 encodes presenilin-1, the catalytic presenilin component of
the gamma-secretase intramembrane protease complex. Purified active
gamma-secretase contains presenilin N- and C-terminal fragments together with
nicastrin, APH1, and PEN2 [PMID:15274632 "Extensive mass spectrometry of the
purified proteins strongly suggests that PS-NTF/CTF, mNCT, Aph-1, and Pen-2 are
the components of active gamma-secretase."]. This supports retaining
gamma-secretase complex membership and intramembrane protease activity as core
PSEN1 functions.

Substrate biology: gamma-secretase cleaves type I membrane proteins, including
APP and Notch receptor substrates [PMID:15274632 "This enzyme cleaves many type
I membrane proteins, including the amyloid beta-protein (Abeta) precursor (APP)
and the Notch receptor."]. For GO review, Notch receptor processing/signaling
and amyloid-beta formation are evolved substrate-processing functions of the
presenilin complex, not merely Alzheimer disease progression hypotheses.

Structural/catalytic support: high-resolution human gamma-secretase structure
places the two PSEN1 catalytic aspartates in the transmembrane active site
[PMID:26280335 "Among the two catalytic residues, Asp257 is located in the
middle of TM6 slightly to the extracellular side, whereas Asp385 maps to the
cytoplasmic side of TM7"]. This supports accepting GO:0042500 as a core
molecular function.

Calcium biology: presenilins also have experimental support for ER calcium leak
activity independent of gamma-secretase [PMID:16959576 "presenilins account for
approximately 80% of passive Ca(2+) leak from the endoplasmic reticulum."]. For
curation, calcium ion homeostasis should be retained but treated cautiously as a
non-core/secondary presenilin activity unless annotation evidence is specific to
normal in-vivo biology.

Knowledge gaps to curate:

- Which PSEN1/gamma-secretase substrates are established in evolved in-vivo
  biology across tissues, rather than inferred from overexpression or disease
  models? APP and Notch are clear; cadherin, EphB, TREM2-trafficking, and other
  candidate substrate/interactor annotations need evidence-by-evidence review.
- Which calcium-homeostasis annotations reflect a normal presenilin biological
  function in vivo versus cellular phenotypes of familial Alzheimer variants,
  knockout systems, or stress contexts?
- Which subcellular-location annotations correspond to endogenous mature
  gamma-secretase activity versus overexpressed full-length presenilin or
  isolated presenilin-interactor experiments?

Review update: completed first-pass review of all 197 seeded GO annotations.
Action distribution after validation: 65 ACCEPT, 52 KEEP_AS_NON_CORE, 57
MARK_AS_OVER_ANNOTATED, 7 MODIFY, and 16 UNDECIDED. The UNDECIDED annotations
are mostly unusual locations or context-specific assertions where cached
evidence was not strong enough to overrule or confidently retain curator
assertions. `just validate human PSEN1` passes cleanly.

## 2026-06-20 Second-Pass Review Notes

Second-pass audit confirmed that the core PSEN1 framing remains appropriate:
PSEN1 is the catalytic presenilin subunit of the gamma-secretase complex, with
APP and Notch processing as central evolved substrate biology. The main PMID
anchors now have `reference_review` metadata in the YAML: PMID:15274632 for
complex composition and APP/Notch substrate cleavage, PMID:26280335 for the
human gamma-secretase structure and catalytic aspartates, and PMID:16959576 for
ER calcium leak biology.

No annotation actions were changed in this pass. The remaining UNDECIDED
annotations are mostly unusual location terms such as kinetochore, nuclear
membrane, centrosome, mitochondrial membrane, synaptic vesicle, neuromuscular
junction, sarcolemma, and azurophil granule membrane. These were deliberately
left UNDECIDED rather than removed because the cached material is not sufficient
to overrule curator or electronic-source assertions without full-text review.

## 2026-12-26 re-audit of the negative calls (MARK_AS_OVER_ANNOTATED)

PSEN1 carries 36 substantive negative verdicts once bare `GO:0005515` is set aside, and all 36 are
`MARK_AS_OVER_ANNOTATED`. They rest on three reason templates: 22 rows share "Do not use
disease-progression or transgenic-model readouts as core evolved PSEN1 biology", 11 share "The term
is too broad to add useful information beyond the more specific membrane, ER/Golgi/endosomal, or
gamma-secretase complex annotations", and 3 share a generic protein-binding sentence. No row carried
`supported_by`. Of the 36, **19 changed action and the other 17 were kept with the evidence they
actually rest on written into the reason**.

### The "too broad" rows were the wrong action for their own reason

Nine of the eleven say in words that the term is uninformative beside a more specific one, which is
`TOO_GENERAL`, not `MARK_AS_OVER_ANNOTATED` — the enum's over-annotation value says the claim
exceeds the evidence, and the project rule is that the action must match the reason. Checked against
the current ontology, every one of the nine is entailed by a term this review already asserts with
the same qualifier: `GO:0016020` membrane (five rows) by ER membrane, Golgi membrane, plasma
membrane and early endosome membrane, all `ACCEPT located_in`; `GO:0005737` cytoplasm by ER, Golgi
and early endosome; `GO:0031410` cytoplasmic vesicle by early endosome and early endosome membrane;
`GO:0032991` protein-containing complex (two rows) by `GO:0070765` gamma-secretase complex,
`part_of`. `TOO_GENERAL ANCESTOR_OF ACCEPT` is declared consistent in
`action_consistency.yaml`, so this is the sanctioned shape.

None of the nine is a candidate for `MODIFY`: #14, #47, #58 and #61 are electronic mappings that
stop at the generic term by construction, #153's own evidence is the gamma-secretase cryo-EM
structure (which resolves the TM bundles but not which cellular membrane), #184 is the 1995 cloning
paper's topology prediction, #196 a legacy PINC author statement, and #152's own complex is the
PS1–QM/Jif-1 pair, which has no GO term. #165 is the one row whose evidence does point somewhere
deeper — an SEC61A1-depletion assay of membrane integration — but that destination, ER membrane, is
already an `ACCEPT` row.

The remaining two of the eleven, `GO:0005634` nucleus (IEA and IMP), were given the same "too broad"
reason, which is simply false for them: GO places the nucleus under none of the membrane, ER/Golgi,
endosomal or complex terms. The IMP row's own paper supports it directly — "Immunoelectronmicroscopic
analysis showed that QM/Jif-1 and PS1 are colocalized at the endoplasmic reticulum, and the nuclear
matrix in human brain neurons" [PMID:10508860]. Both are now `KEEP_AS_NON_CORE`.

### The "transgenic-model readout" rows split cleanly in two, and the GOA fields say which is which

Every one of the 22 is either an Ensembl orthology projection (`GO_REF:0000107`, from mouse Psen1
`UniProtKB:P49769` or rat Psen1 `UniProtKB:P97887`) or an `IGI` whose `WITH/FROM` is
`UniProtKB:P05067`, APP, curated by ARUK-UCL. Those two fields decide the verdict, and neither had
been consulted.

**An IGI with APP means the APP/PS1 double transgenic**, and for those rows the template is right —
but now for a stated reason, with the paper named. The readouts belong to other cells reacting to
plaques the transgenes create: microglial glycolysis and TNF production in APP/PS1 mice
[PMID:29061364], astrocyte ABCC1 expression driven by monomeric Aβ [PMID:26200696], miR-200c
induction under Aβ-triggered ER stress in APPswe/PS1ΔE9 mice [PMID:28008308], amyloid-fibril
acceleration in an APP-transgenic model [PMID:11880515]. Two of these are worse than generic. The
astrocyte-activation row cites a paper whose only statement on the subject is that "astrogliosis is
unchanged" [PMID:20445063], and the two rows from [PMID:23152628] cite a paper whose experimental
variable is a conditional *Lrp1* deletion, with APP/PS1 only the background. Both are recorded as
source defects with `requested_change: CHECK` — the full texts are not cached, so the candidate
corrections are named as candidates.

**An Ensembl projection is a different thing**, and three of those rows were wrong to be marked
down. `GO:0043589` skin morphogenesis traces to an IMP on mouse Psen1 from a *conditional double
knockout of the endogenous presenilins in basal keratinocytes*, which develops epidermal hyperplasia
with reduced NICD [PMID:20208556], corroborated by PS1-null keratinocytes [PMID:11517342]: a
loss-of-function experiment in the native tissue, not a disease model, and PSEN1 does the work,
since gamma-secretase performs the cleavage that releases NICD. `GO:0140249` protein catabolic
process at postsynapse traces to SynGO's IDA, IEP and IMP on one paper showing that the
neuroligin-1 C-terminal fragment "was subsequently cleaved by presenilin/γ-secretase"
[PMID:23083742] — again the protease itself doing the step. Both are now `KEEP_AS_NON_CORE`.

The four rows that trace to the Fbw7 paper [PMID:20208556] stay over-annotated, with the mechanism
spelled out: presenilin loss raises Fbw7 *transcription* by a gamma-secretase-independent route, so
the transcription and proteasome terms sit two steps from anything PSEN1 does. Worth noting that
this one paper produced an opposite-sign pair, `GO:0032436` and `GO:2000059`, which is defensible
for different substrates (NICD and EGFR) but shows the stretch. The two rat `IEP` rows (neural
retina, cerebellum development) also stay: both are expression patterns, and the retina paper's own
words are "consistent with a role".

### The three "generic protein binding" rows were not generic binding

`GO:0060090` molecular adaptor activity is the informative term this project asks reviewers to use
instead of protein binding, and the row's paper reports exactly that by direct assay: PS1 binds tau
and GSK-3β through residues 250–298 and brings them into proximity [PMID:9689133]. `GO:0051117`
ATPase binding and `GO:0070851` growth factor receptor binding each name a partner in `WITH/FROM` —
`UniProtKB:O75110` (ATP9A) and `UniProtKB:Q16620` (NTRK2/TrkB) — from a gamma-secretase
affinity-purification and mass-spectrometry study [PMID:26094765]. All three are now
`KEEP_AS_NON_CORE`.

### Left for a later pass

This review also has **21 bare `GO:0005515` rows carrying `MARK_AS_OVER_ANNOTATED`**, which the
protein-binding policy excludes by name: the problem with a bare binding row is missing functional
information, not an over-reaching claim, so the policy asks for `MODIFY` with an evidence-backed
replacement where the paper supports one and `REMOVE` otherwise. Deciding each needs its partner and
paper looked up, so they are left as they are rather than converted in bulk; they are the 21
`protein_binding_policy` warnings this file reports.
