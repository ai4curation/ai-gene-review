# PRLR (prolactin receptor, UniProtKB:P16471) review notes

## 2026-12-05 de novo review

### Sources read

- UniProt record `PRLR-uniprot.txt` (reviewed entry PRLR_HUMAN, 622 aa precursor; signal peptide 1-24,
  extracellular 25-234, transmembrane 235-258, cytoplasmic 259-622; nine isoforms).
- Publications cited by GOA: PMID:10585417, PMID:12819209, PMID:25846210, PMID:7984244, PMID:9009200
  (abstract only), PMID:18253483 and PMID:32296183 (full text).
- Additional publications fetched for this review: PMID:24195502, PMID:36445946, PMID:37232489 (full
  text); abstract-only PMID:30575453, PMID:22577091, PMID:9626554, PMID:11518703, PMID:12580759,
  PMID:20032052, PMID:10966654, PMID:10875275, PMID:8650199, PMID:9447986.
- Reactome entries R-HSA-976991, R-HSA-1364044, R-HSA-1671687, R-HSA-982810, R-HSA-1675473,
  R-HSA-1370505, R-HSA-1370500, R-HSA-1170539.
- `PRLR-phylo.yaml` (PANTHER 19.0) and `just paint-losses human PRLR` (no loss on the lineage).
- `modules/jak_stat_signaling.yaml` (read for agreement, not edited).
- Provider deep research: an OpenScientist run was queued by the coordinator; see the dated entry at the
  end of this file for whether it arrived before the review was finalised.

### What the product is

A class 1 cytokine receptor: a single-pass type I membrane protein with no kinase domain that binds
prolactin and signals through receptor-associated JAK2 and STAT5.

- Ligand-induced 1:2 complex: [source: PMID:9626554 "The ligand binds in a two-step process in which site 1 on PRL binds to one receptor molecule, after which a second receptor molecule binds to site 2 on the hormone, forming a homodimer consisting of one molecule of PRL and two molecules of receptor."]
- No intrinsic kinase: [source: PMID:9626554 "The PRLR contains no intrinsic tyrosine kinase cytoplasmic domain but associates with a cytoplasmic tyrosine kinase, JAK2."] and [source: PMID:9626554 "Dimerization of the receptor induces tyrosine phosphorylation and activation of the JAK kinase followed by phosphorylation of the receptor."]
- Main pathway: [source: PMID:36445946 "The prolactin receptor (PRLR) signals predominantly through the JAK2-STAT5 pathway regulating multiple physiological functions relating to fertility, lactation, and metabolism."]
- Direct assay on the human receptor: [source: PMID:10585417 "Upon ligand binding, Jak2 and Fyn were activated in CHO-K1 cells transiently transfected with the long PRLr."]
- Three human ligands: [source: Reactome:R-HSA-976991 "Human PRLR binds at least 3 related peptide ligands namely prolactin, placental lactogen (PL) and growth hormone (GH)."]; structure with GH: [source: PMID:7984244 "We present here the crystal structure of the 1:1 complex of hGH bound to the extracellular domain of the hPRLR."]
- Intracellular domain: intrinsically disordered, binds inner-leaflet lipids ([source: PMID:25846210 "We show that they interact specifically with hallmark lipids of the inner plasma membrane leaflet through conserved motifs resembling immuno receptor tyrosine-based activation motifs (ITAMs)."]) and forms a co-structure
  with PI(4,5)P2 and the JAK2 FERM-SH2 domain that is needed for STAT5 activation (PMID:37232489).
- Attenuation: Thr391 phosphorylation and 14-3-3 binding (PMID:12819209); Ser349 phosphorylation,
  beta-TrCP recruitment, ubiquitination and internalisation (Reactome R-HSA-1370505, R-HSA-1370500,
  R-HSA-1170539).

### Agreement with `modules/jak_stat_signaling.yaml`

The module lists PRLR among the "Single-chain homodimeric receptors EPOR, MPL/TPOR, GHR, PRLR, G-CSFR, and
leptin receptor [that] signal predominantly through JAK2" and gives prolactin as a STAT5A/STAT5B-using
cytokine. This review agrees on both points (JAK2 as the receptor-associated kinase; STAT5 as the
transcription factor) and adds nothing that conflicts with it. Two things the module does not say and
this review records: GOA has no JAK-STAT pathway row for human PRLR (a NEW `GO:0007259` row is proposed),
and Fyn is also activated by the long isoform.

### Isoforms

- Long form (isoform 1): full signalling.
- Intermediate (isoform 5): binds PRL like the long form and activates Jak2, weak proliferation, poor Fyn
  activation ([source: PMID:10585417 "In contrast, the intermediate PRLr transfectants showed equivalent levels of Jak2 activation but only minimal activation of Fyn."]).
- Short forms S1a and S1b (isoforms 4 and 6): [source: PMID:11518703 "Instead they acted as dominant negative forms when co-expressed with the long form in transfected cells."]
- Delta 7/11 (isoform 7): [source: PMID:12580759 "A third novel isoform (delta7/11) reflects alternative splicing from exon 7 to exon 11 and encodes a secreted soluble PRL-binding protein."]. This is the basis of the
  extracellular region row.

### Physiology and disease

- Mouse knockout: [source: PMID:9009200 "Heterozygous females showed almost complete failure of lactation attributable to greatly reduced mammary gland development after their first, but not subsequent, pregnancies."]; [source: PMID:9009200 "Homozygous females were sterile owing to a complete failure of embryonic implantation."]
- The implantation failure is a progesterone deficiency: [source: PMID:10875275 "We measured the hormonal status of -/- mice, which confirmed that the corpus luteum is unable to produce progesterone."]; [source: PMID:10875275 "Progesterone administration to -/- mice completely rescued the development of preimplantatory eggs and embryo implantation."]. So PRLR is necessary for implantation in the mouse through luteal support and
  does not act in implantation itself; the luteotropic action of prolactin is a rodent feature.
- Human heterozygous loss of function: [source: PMID:24195502 "This substitution disrupted the high-affinity ligand-binding interface of the prolactin receptor, resulting in a loss of downstream signaling by Janus kinase 2 (JAK2) and signal transducer and activator of transcription 5 (STAT5)."]; [source: PMID:24195502 "Thus, the familial hyperprolactinemia appears to be due to a germline, loss-of-function mutation in PRLR, resulting in prolactin insensitivity."]. The paper numbers the residue on the mature chain (His188Arg);
  UniProt's variant is at precursor position 212 (H -> R), the two differing by the 24-residue signal
  peptide.
- Human biallelic loss of function: [source: PMID:30575453 "Here we describe a 35-year-old woman who presented with idiopathic hyperprolactinemia that was associated with a complete lack of lactation after each of her two deliveries."]; [source: PMID:30575453 "She is a compound heterozygote for loss-of-function variants of PRLR. Her unaffected parents are heterozygotes."]
- Brown fat (mouse): [source: PMID:18253483 "Immortalized PRLR KO preadipocytes fail to undergo differentiation into mature adipocytes, a defect reversed by reintroduction of PRLR."]

### Points for disease-mechanism cross-checks

- Hyperprolactinaemia from PRLR variants is prolactin insensitivity, not prolactin excess of pituitary
  origin: the receptor does not signal, and prolactin rises. None of the papers read here demonstrates the
  step in between (loss of short-loop feedback on hypothalamic dopamine neurons); it is an inference.
- The two human reports disagree on dosage. In the His188Arg family heterozygous carriers are affected,
  and co-expression reduced wild-type signalling ([source: PMID:24195502 "which is consistent with a loss of function and a probable dominant-negative action of the mutant prolactin receptor"]). In the agalactia
  family the heterozygous parents, each carrying one loss-of-function allele, are unaffected
  (PMID:30575453). Heterozygous simple loss of function is therefore not sufficient; a dominant-negative
  effect of His188Arg within the receptor dimer is the reading that fits both.
- Lactation: the His188Arg proband breast-fed four children and then had persistent galactorrhoea
  (PMID:24195502 full text), whereas biallelic loss gives agalactia. The infertility in these families is
  that of hyperprolactinaemia (oligomenorrhoea), and in the mouse it is luteal failure; neither shows a
  direct action of PRLR in the ovary or uterus of women.
- Multiple fibroadenomas of the breast (UniProt: I170L, "Ile146Leu" in mature numbering, "confers
  constitutive activity"): the variant is common in population databases (PMID:36445946), so this
  gene-disease link should be treated as a reported association, not an established Mendelian cause.

### Annotation review decisions (summary)

- prolactin receptor activity (IBA, IDA, IEA), cytokine receptor activity (IEA), prolactin signaling
  pathway (IEA), cytokine-mediated signaling pathway (IBA), activation of Janus kinase activity (IDA),
  peptide hormone binding (IBA, IPI), cytokine binding (IBA), protein kinase binding (IEA), signaling
  receptor complex (IBA), plasma membrane (eight Reactome TAS rows), external side of plasma membrane
  (IBA), cell surface (IDA): ACCEPT.
- lactation (TAS), positive regulation of cell population proliferation (IBA), negative regulation of
  apoptotic process (IDA), extracellular region (IEA; true of the secreted isoform 7 only):
  KEEP_AS_NON_CORE.
- protein binding with 14-3-3 zeta (IPI): MODIFY to `GO:0071889` 14-3-3 protein binding.
- lipid binding (EXP, IPI): MODIFY to `GO:0005543` phospholipid binding (the row's own ligands are
  phosphatidylserine, phosphatidylinositol and phosphatidylethanolamine).
- endosome lumen (Reactome TAS): MODIFY to `GO:0010008` endosome membrane (a transmembrane protein).
- activation of transmembrane receptor protein tyrosine kinase activity (IDA): MODIFY to `GO:0061098`
  positive regulation of protein tyrosine kinase activity; PRLR has no kinase domain and the kinases
  activated in the cited paper, Jak2 and Fyn, are not transmembrane receptor kinases. WRONG_TERM source
  defect (PROBABLE, CHECK; abstract only).
- membrane (IEA): TOO_GENERAL.
- steroid biosynthetic process (NAS), embryo implantation (TAS), positive regulation of B cell
  proliferation (IEA), positive regulation of cold-induced thermogenesis (IEA, ISS):
  MARK_AS_OVER_ANNOTATED. Each is something PRLR signalling is necessary for, or can drive in an
  engineered cell line, and not a process the receptor takes part in.
- cellular response to granulocyte macrophage colony-stimulating factor stimulus (IEA from rat): REMOVE.
  The rat annotations come from two studies of chimeric receptors with the GM-CSF receptor extracellular
  domain fused to the PRLR intracellular domain ([source: PMID:9447986 "chimeras consisting of the extracellular domain of either the alpha or beta subunit of human granulocyte-macrophage colony-stimulating factor (GM-CSF) receptor (GM-CSFr) and the intracellular domain of the rat PRLr were synthesized."]); the
  response to GM-CSF belongs to the chimera, not to PRLR. Source defect recorded against RGD.
- two HuRI protein-binding rows (PLPP6, INSIG2): REMOVE under the protein-binding policy.
- NEW: cell surface receptor signaling pathway via JAK-STAT (`GO:0007259`). Comparator check (QuickGO,
  `GO:0007259` and descendants, 2026-12-05): GHR carries the term (ISS and IEA), EPOR and MPL do not, and
  PRLR itself carries only `GO:0042976`, which sits under regulation of the pathway; the query returned
  hits, so it can return positives. There is no convention against annotating the receptor, and the
  receptor does part of the work (it holds JAK2 and its phosphotyrosines recruit STAT5).

### Open biological questions

- By what route does loss of PRLR signalling raise circulating prolactin in humans?
- Does heterozygous PRLR loss of function cause disease only when the allele is dominant negative?
- What do the short, non-signalling isoforms and the secreted isoform do in vivo?

## 2026-12-05 05:29 UTC: provider deep research did not arrive

This review was made without provider deep research. No `PRLR-deep-research-openscientist.md` exists in
this folder, and no run log for PRLR was written to the coordinator's log directory. The OpenScientist runs
that were started for other genes in the same campaign ended at "agentapi not found in PATH" without
writing a report, so the provider could not be run in this environment. I waited a further 15 minutes after
finishing the review (to 05:28 UTC) and no report or log appeared. The review rests on the UniProt record,
the cached publications listed above, Reactome entries, the PANTHER tree extract and live ontology and
annotation lookups. If a provider report is added later, it should be read against the open questions
above and recorded as a reference with a `reference_review`; nothing in this review quotes one.
