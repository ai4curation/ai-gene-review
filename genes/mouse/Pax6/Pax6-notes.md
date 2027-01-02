# Pax6 (mouse, P63015) curation notes

## Provenance / method

- Automated deep research was NOT available for this gene (falcon provider returned HTTP 402, OpenAI 401).
  No `-deep-research-<provider>.md` file was created. These notes were assembled manually from the cached
  publications in `publications/`, the UniProt record (`Pax6-uniprot.txt`) and the completed human
  ortholog review (`genes/human/PAX6/PAX6-ai-review.yaml`).
- Many cited MGI papers are abstract-only in the cache; for those, the "do not overrule curators" rule was
  applied (developmental IMP rows kept as non-core; UNDECIDED where the abstract does not mention Pax6).

## Molecular function

- Paired-box family TF; paired domain sufficient for sequence-specific DNA binding
  [source: PMID:10197584 "They share a common domain, the paired domain, that is sufficient to mediate sequence-specific DNA binding"].
- Direct target activation: Mitf RPE promoter [source: PMID:12756174 "both, Pax2 and Pax6 bind to and activate a MITF RPE-promoter element in vitro"];
  alpha-cell genes MafB, cMaf, NeuroD1 [source: PMID:20592023 "Pax6 directly binds and activates the promoter region of the three genes through specific binding sites"];
  Sox2 [source: PMID:18287938 "We confirmed that Pax6 could bind to the Sox2 promoter by chromatin immunoprecipitation assay and activate Sox2 expression by a luciferase reporter gene assay"];
  Six6 with Lhx2 [source: PMID:19146846 "Lhx2 and Pax6 associate with the chromatin at several regions of Six6 in vivo and cooperate for trans-activation of Six6 regulatory elements in vitro"].
- Genome-wide cortical targets [source: PMID:19521500 "finding that Pax6 positively and directly regulates cohorts of genes that promote neural stem cell self-renewal, basal progenitor cell genesis, and neurogenesis"];
  Pax6-Tbr2-Tbr1 cascade [source: PMID:30186101 "Pax6, Tbr2, and Tbr1 form a direct feedforward genetic cascade, with direct feedback repression"].
- Repressor activity: [source: PMID:23622063 "Biochemical assays indicated that Pax6 directly represses Cdk6 expression"];
  Trap/Acp5 in osteoclast lineage [source: PMID:23990468 "Pax6 binds endogenously to the proximal region of the tartrate acid phosphatase (TRAP) gene promoter and suppresses nuclear factor of activated T cells c1 (NFATc1)-induced TRAP gene expression"]
  with Grg6/Tle6 [source: PMID:23990468 "the Groucho family member co-repressor Grg6 contributes to Pax6-mediated suppression of the TRAP gene expression induced by NFATc1"].
- Regulation of Pax6 activity: HIPK2/p300 [source: PMID:16407227 "HIPK2 phosphorylates the activation domain of Pax6, which augments Pax6 transactivation by enhancing its interaction with p300"];
  Smad3 [source: PMID:17251190 "the MH1 domain of Smad3 was observed binding the RED sub-domain of the Pax6 paired domain"] -- NOTE the same paper
  invalidates Smad4 binding [source: PMID:17251190 "These data serve to validate the interaction of Smad3, and non-interaction of Smad2 with Pax6, while invalidating the Smad4 interaction that was observed only in vitro"]
  -> co-SMAD binding (GO:0070410) REMOVED (human review had accepted an IEA co-SMAD row; disagreement noted);
  Trim11 degradation [source: PMID:18628401 "Trim11, a member of the TRIM/RBCC protein family of E3 ubiquitin ligases, interacts with Pax6 and mediates Pax6 degradation via the ubiquitin-proteasome system"];
  SUMOylation of p32 isoform [source: PMID:21084637 "SUMO1-conjugated p32 Pax-6 exists in both the nucleus and cytoplasm"];
  lncRNA Paupar [source: PMID:24488179 "in part through physical association with PAX6 protein"].

## Isoforms

- Pax6(5a) vs canonical paired domain [source: PMID:15548580 "Retrovirally mediated overexpression of Pax6 containing exon 5a inhibited cell proliferation without affecting cell fate"];
  PD essential in brain [source: PMID:15548580 "the PD is necessary for the regulation of neurogenesis, cell proliferation and patterning effects of Pax6"].
- Paired-less isoform [source: PMID:16464444 "we identify, for the first time in mammals, an isoform of the Pax6 protein lacking the paired domain"].

## Biological roles (mostly non-core, KEEP_AS_NON_CORE)

- Eye: lens placode [source: PMID:11069887 "Pax6 activity was found to be essential in the specified ectoderm for lens placode formation"];
  cornea [source: PMID:16080917 "K12 expression was delayed and down-regulated in the Pax6+/- corneal epithelium, implying that differentiation of the Pax6+/- corneal epithelium was delayed and abnormal"];
  lacrimal gland [source: PMID:10821755 "the transcription factor Pax6 is required for normal development of the gland and is probably an important competence factor"].
- Telencephalon: [source: PMID:11050125 "Pax6 has an essential role for the modulation of the dorsoventral patterning of the embryonic telencephalon"];
  [source: PMID:15878992 "Pax6 delimits the appropriate proliferative zone for GABA INs and regulates their numbers and distributions by repressing the ventral fates of dTel progenitors and progeny"].
- Spinal cord/hindbrain: [source: PMID:9230312 "Pax6 establishes distinct ventral progenitor cell populations and controls the identity of motor neurons and ventral interneurons"].
- Pancreas: [source: PMID:20592023 "homozygous mutant mice for Pax6 are characterized by markedly decreased β and δ cells and absent α cells"].

## Problem annotations

- GO:0003682 chromatin binding IDA PMID:23637604: cached full text is a Candida albicans/Dectin-1 paper with no Pax6 mention -> UNDECIDED, reference flagged WRONG_IDENTIFIER.
- GO:0001933 (PMID:16497297, HSP27), GO:0023019 (PMID:18462699, ER71), GO:0007224 (PMID:18590716, FKBP8), GO:0045665 (PMID:16950124),
  GO:0042462 (PMID:12648492): abstracts do not support the specific Pax6 claim -> UNDECIDED.
- GO:0007601 visual perception: Pax6 Sey-Dey eyeless mice used only as blind controls -> over-annotation.
- GO:0030216 keratinocyte differentiation -> MODIFY to GO:0160122 corneal epithelial cell differentiation.
- protein binding rows -> REMOVE, except Tle6/Grg6 row -> MODIFY to GO:0001222 transcription corepressor binding.

## 2026-10-12 Ortholog/family audit (human PAX6, DROME ey/toy, DANRE pax6a/pax6b)

- GOA refresh (`just fetch-gene mouse Pax6`): 266 rows fetched; review already covered all 242 distinct (term, evidence, reference) keys; no new or stale rows. No review actions changed in the mouse file.
- PANTHER: mouse and human both PTHR45636:SF48 (PAX-6); fly ey/toy PTHR45636:SF41. Shared family IBAs (brain/forebrain/retina development, sensory organ development, type B pancreatic cell differentiation) are KEEP_AS_NON_CORE in both mouse and human; core MF (GO:0000981, GO:0000978 accepted) agree across mouse, human, ey and toy.
- Mouse-vs-human contradictions resolved on the human side (human IEA rows are Ensembl projections of the mouse experimental rows):
  - GO:0003723 RNA binding: mouse IDA KEEP_AS_NON_CORE (Paupar lncRNA association) vs human IEA REMOVE claiming no experimental support. The human projection derives from the mouse IDA [source: PMID:24488179 "in part through physical association with PAX6 protein"], so the human row was changed to KEEP_AS_NON_CORE.
  - GO:0031625 ubiquitin protein ligase binding: mouse IPI KEEP_AS_NON_CORE vs human IEA ACCEPT. PAX6 is the TRIM11 substrate [source: PMID:18628401 "Trim11, a member of the TRIM/RBCC protein family of E3 ubiquitin ligases, interacts with Pax6"]; human changed to KEEP_AS_NON_CORE.
- Left as-is: GO:0003682 chromatin binding IDA PMID:23637604 stays UNDECIDED (PubMed confirms this PMID is a Candida albicans/dectin-1 paper, so the MGI row likely carries a wrong PMID; the function itself is accepted from other rows). GO:0007601 visual perception is MARK_AS_OVER_ANNOTATED (mouse IMP) vs KEEP_AS_NON_CORE (human TAS); both express "downstream of eye development, not core", so not harmonised.
- Zebrafish pax6a/pax6b ACCEPT several developmental IBAs that mammals keep as non-core, and pax6a REMOVEs the type B pancreatic cell differentiation IBA that pax6b accepts; flagged for the zebrafish reviewers, not edited here.
