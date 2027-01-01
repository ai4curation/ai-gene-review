# PROK2 (prokineticin-2, UniProtKB:Q9HC23) review notes

## 2026-12-05 de novo review

### Sources read

- UniProt record `PROK2-uniprot.txt` (reviewed entry PROK2_HUMAN; displayed sequence 129 aa, signal peptide
  1-27, five disulfides).
- Publications cited by GOA, all abstract-only in the cache except PMID:32296183: PMID:10580115,
  PMID:11259612, PMID:12466223, PMID:12604792, PMID:12728244.
- Additional publications fetched for this review: PMID:17054399 (full text), and abstract-only
  PMID:11886876, PMID:12054613, PMID:12024206, PMID:15772293, PMID:15976302, PMID:16537498, PMID:17093083,
  PMID:17202262, PMID:17959774, PMID:18559922, PMID:19667192.
- Reactome entries R-HSA-444691, R-HSA-379048, R-HSA-749448, R-HSA-749452.
- `PROK2-phylo.yaml` (PANTHER 19.0) and `just paint-losses human PROK2`.
- Provider deep research: an OpenScientist run was queued by the coordinator; see the dated entry at the
  end of this file for whether it arrived before the review was finalised.

### What the product is

A small secreted cysteine-rich protein of the AVIT/prokineticin family (mammalian homologue of frog Bv8
and mamba MIT1), and the agonist of the two prokineticin receptors.

- Secreted, two forms: [source: PMID:11259612 "These human cDNAs encode two secreted proteins of 86 and 81 amino acids."] (the 81-residue protein is prokineticin 2).
- Family: [source: PMID:12728244 "These proteins seem to be distributed widely in mammalian tissues and are known to bind to G-protein-coupled receptors."]
- Receptors: [source: PMID:12054613 "EG-VEGF/prokineticin 1 and a peptide closely related to EG-VEGF, prokineticin 2, are cognate ligands of two orphan G-protein-coupled receptors designated ZAQ (=EG-VEGF/PK-R1) and I5E (=EG-VEGF/PK-R2)."] and [source: PMID:11886876 "Expression of prokineticin receptors in heterologous systems shows that these receptors bind to and are activated by nanomolar concentrations of recombinant prokineticins."]
- Signalling: [source: PMID:11886876 "Activation of prokineticin receptors leads to mobilization of calcium, stimulation of phosphoinositide turnover, and activation of p44/p42 MAPK signaling pathways that are consistent with the effects of prokineticins on smooth muscle contraction and angiogenesis."]
- PROK2 is the main PROKR2 ligand in the disease literature: [source: PMID:17054399 "Prokineticin-2 (PROK2) [17] is the main ligand of PROKR2."]

GO has no prokineticin-specific molecular function or receptor-binding term (OLS search for
"prokineticin" on 2026-12-05 returned none). The most informative terms are `GO:0048018` receptor ligand
activity and the existing `GO:0001664` G protein-coupled receptor binding.

### Isoforms: the UniProt displayed sequence is the long form

- UniProt's displayed isoform 1 (Q9HC23-1, 129 aa) contains the 21-residue insert 75-95 encoded by the
  alternative exon 3; isoform 2 (Q9HC23-2, 108 aa precursor, 81 aa mature) lacks it
  ([source: file:human/PROK2/PROK2-uniprot.txt "Missing (in isoform 2)"]). The protein the literature calls
  prokineticin 2 (PK2, 81 residues) is therefore isoform 2, not the displayed sequence.
- The long form is PK2L: [source: PMID:15772293 "Here, we report the molecular cloning and pharmacological characterization of an alternatively spliced product of the PK2 gene encoding 21 additional amino acids compared with PK2, designated PK2L (for PK2 long form)."]; it is cleaved to PK2beta, which is selective
  for PROKR1: [source: PMID:15772293 "However, the PK2beta stimulus of Ca(2+) responses in PKR2-expressing cells is at least 10-fold less potent than that of PK1 or PK2."]
- The same alternative exon exists in mouse: [source: PMID:10580115 "From mouse testes, two forms of Bv8 mRNA have been characterized, of which one contains an additional exon which codes for 21 mostly basic amino acids."]
- All disease variants in UniProt (A24P, G32R, C34Y, C46Y, I50M, R73C) and the frameshift at Ile55 lie
  before residue 75, so their numbering is the same on both isoforms.

### Circadian output

- [source: PMID:12024206 "Here we show that prokineticin 2 (PK2), a cysteine-rich secreted protein, functions as an output molecule from the SCN circadian clock."]
- [source: PMID:12024206 "Inhibition of nocturnal locomotor activity in rats by intracerebroventricular delivery of recombinant PK2 during subjective night, when the endogenous PK2 mRNA level is low, further supports the hypothesis that PK2 is an output molecule that transmits behavioural circadian rhythm."]
- Knockout: [source: PMID:17093083 "We conclude that PK2, acting as a SCN output factor, is important for the maintenance of robust circadian rhythms."]
- Receptor side: [source: PMID:17202262 "We conclude that Prokr2 is not necessary for SCN cellular timekeeping or entrainment, but it is an essential link for coordination of circadian behavior and physiology by the SCN, especially in defining the onset and maintenance of circadian night."]
- Mouse Prok2 (UniProtKB:Q9QXU7) carries `GO:0007623` circadian rhythm by IDA from PMID:12024206 (QuickGO,
  2026-12-05); human PROK2 has no circadian row, while human PROKR2 has it by IBA. The signal PROK2 carries
  is itself the output step, so a NEW `GO:0007623` row is proposed on the human gene by similarity to the
  mouse ortholog.

### Olfactory bulb development, GnRH neurons and Kallmann syndrome

- Guidance cue for olfactory bulb interneuron precursors: [source: PMID:15976302 "Here we show that secreted prokineticin 2 (PK2) functions as a chemoattractant for SVZ-derived neuronal progenitors."]; knockout
  [source: PMID:15976302 "PK2 deficiency in mice leads to a marked reduction in OB size, loss of normal OB architecture, and the accumulation of neuronal progenitors in the RMS."]
- Human disease: [source: PMID:17054399 "Kallmann syndrome combines anosmia, related to defective olfactory bulb morphogenesis, and hypogonadism due to gonadotropin-releasing hormone deficiency."]; homozygous loss
  [source: PMID:17959774 "Two brothers with KS and their sister with nIHH harbored a homozygous deletion in the PROK2 gene (p.[I55fsX1]+[I55fsX1])."] with [source: PMID:17959774 "The identified deletion results in a truncated PROK2 protein of 27 amino acids (rather than 81 in its mature form) that lacks bioactivity."]
- Mouse reproductive phenotype: [source: PMID:17959774 "In addition, Prok2(-/-) mice with olfactory bulb defects exhibited disrupted GnRH neuron migration, resulting in a dramatic decrease in GnRH neuron population in the hypothalamus as well as hypogonadotropic hypogonadism."]
- Variable expressivity and heterozygous carriers: [source: PMID:18559922 "Finally, considerable variability was evident in family members with the same mutation, including asymptomatic carriers."]; mouse and human
  differ in dosage sensitivity: [source: PMID:17054399 "Notably, only homozygous mouse mutants lacking Prokr2, Prok2, or Fgfr1 show abnormal olfactory bulbs [16,18,26], whereas it seems that heterozygous mutations in any of the orthologous genes can cause KS in humans ([10] and this study)."]

Necessary versus performs. For olfactory bulb development PROK2 does part of the work: it is the secreted
attractant that the migrating neuroblasts follow, the same role for which SLIT1/2, SEMA3A and WNT5A carry
`GO:0021772` (QuickGO query for the term returned 153 annotations, so the query can return positives).
A NEW `GO:0021772` row is proposed. For GnRH neuron migration (`GO:0021828`) and for reproduction the
evidence is necessity only: GnRH neurons fail to reach the hypothalamus in the knockout, but in mice that
also lack a normal olfactory bulb, the structure along whose axons the GnRH neurons travel. No paper read
here shows PROK2 acting on a GnRH neuron. No GnRH-migration, puberty or gonad term is proposed; the
question is recorded as a knowledge gap. Comparator: Sema3a, Nrp1, Nrp2, Plxna1, Plxna3 and NDNF carry
`GO:0021828`, so the term is used for guidance ligands when the direct action is shown.

### Peripheral actions (kept as non-core)

- Gut smooth muscle: [source: PMID:11259612 "The refolded recombinant proteins potently contract gastrointestinal smooth muscle with EC(50) values in the subnanomolar range."]
- Endothelial cells and testis: [source: PMID:12604792 "Like EG-VEGF, Bv8 is able to induce proliferation, survival and migration of adrenal cortical capillary endothelial cells."]; [source: PMID:12604792 "Adenoviral delivery of Bv8 or EG-VEGF to the mouse testis resulted in a potent angiogenic response."]
- Pain and inflammation: [source: PMID:12466223 "These data suggest that Bv8, through binding to PK receptors of DSC and primary sensitive neurons, results in intense sensitization of peripheral nociceptors to thermal and mechanical stimuli."]; [source: PMID:19667192 "Here, we demonstrate the fundamental role of granulocyte-derived PK2 (GrPK2) in initiating inflammatory pain and driving peripheral sensitization."]

### The spermatogenesis row

GOA has `GO:0007283` spermatogenesis by IMP from PMID:10580115 (assigned by UniProt, dated 2003). The
abstract of that 1999 cloning paper reports expression only: [source: PMID:10580115 "The mouse Bv8 gene is most active in mid-late pachytene spermatocytes."]. No PROK2 mutant existed before 2005-2006, so a mutant
phenotype code is unlikely to be right, but the full text could not be obtained (publisher returned 403;
Europe PMC has no full text), so the row is left UNDECIDED with a CHECK source defect on the evidence
code, not removed. The spermatogenic failure of Prok2-null mice and of patients is secondary to
gonadotropin deficiency; whether the spermatocyte-derived protein has a local role (the testis vasculature
is the proposed target, PMID:12604792) is open.

### Annotation review decisions (summary)

- G protein-coupled receptor binding (TAS), GPCR signaling pathway (NAS), positive regulation of cytosolic
  calcium (TAS), extracellular region (six rows): ACCEPT.
- angiogenesis, endothelial cell proliferation (IDA and IBA), chemotaxis, negative regulation of apoptotic
  process, positive regulation of smooth muscle contraction, sensory perception of pain, inflammatory
  response: KEEP_AS_NON_CORE. PROK2 is itself the seed of the endothelial cell proliferation IBA
  (PTN000428347), which is expected and not circular.
- protein binding (HuRI, TMBIM1): REMOVE under the protein-binding policy.
- spermatogenesis (IMP): UNDECIDED, with a WRONG_EVIDENCE_CODE source defect (PROBABLE, CHECK).
- NEW: receptor ligand activity (`GO:0048018`), circadian rhythm (`GO:0007623`), olfactory bulb
  development (`GO:0021772`).

### Points for disease-mechanism cross-checks

- Kallmann syndrome / normosmic IHH from PROK2: loss of function of a secreted ligand. Biallelic loss
  gives both KS and nIHH in one sibship (PMID:17959774), so anosmia is not an obligatory part of the
  phenotype. Most reported patients are heterozygous, with unaffected carriers in the same families
  (PMID:18559922) and a second gene sometimes mutated; the heterozygous state is not a simple dominant
  mechanism.
- "Failure of GnRH neuron migration" is shown in the mouse knockout; in patients it is inferred
  ([source: file:human/PROK2/PROK2-uniprot.txt "probably results from a failure of embryonic migration of gonadotropin-releasing hormone-synthesizing neurons"]).

### Open biological questions

- Does PROK2 act directly on migrating GnRH neurons, or only through formation of the olfactory bulb and
  the olfactory/vomeronasal axon scaffold?
- What does PROK2 made by pachytene spermatocytes do in the testis?
- What is the physiological role of the PROKR1-selective long isoform (PK2L/PK2beta)?

## 2026-12-05 05:29 UTC: provider deep research did not arrive

This review was made without provider deep research. No `PROK2-deep-research-openscientist.md` exists in
this folder, and no run log for PROK2 was written to the coordinator's log directory. The OpenScientist runs
that were started for other genes in the same campaign ended at "agentapi not found in PATH" without
writing a report, so the provider could not be run in this environment. I waited a further 15 minutes after
finishing the review (to 05:28 UTC) and no report or log appeared. The review rests on the UniProt record,
the cached publications listed above, Reactome entries, the PANTHER tree extract and live ontology and
annotation lookups. If a provider report is added later, it should be read against the open questions
above and recorded as a reference with a `reference_review`; nothing in this review quotes one.
