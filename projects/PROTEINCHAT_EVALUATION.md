---
title: "ProteinChat Evaluation"
maturity: IN_PROGRESS
collections: [FUNCTION_PREDICTION]
tags: [EVALUATION]
last_reviewed: 2026-12-21
index_group: CROSS_CUTTING
description: ProteinChat, a sequence-plus-prompt multimodal LLM; its published case studies reviewed, its benchmark outputs undeposited
species: [PESFW, EMENI, worm, SPOLT, ARATH]
genes: [iacI, dbaG, his-72, CECA, SF1]
# uvrB is named only as a BLASTp baseline output, not as a reviewed gene here.
autolink_exclude: [uvrB]
---
# ProteinChat Evaluation

**Bottom line:** ProteinChat ([Guo et al. 2026](https://doi.org/10.1038/s41594-026-01943-z),
PMID:43206546) is a multimodal LLM that takes a protein sequence plus a prompt and
returns free-form function text. Its benchmark predictions are not published, so
the method cannot be evaluated claim by claim the way the other projects in this
collection evaluate theirs. What can be reviewed is the five outputs the paper
prints verbatim. Of those, the three dialog exemplars are correct and already
annotated, and **both of the two case studies the paper offers as evidence of
prediction beyond existing annotation name the wrong pathway.** In each case the
wording traces to a template in ProteinChat's own deposited training captions,
and in one case the named compound, "meroterpenol", does not exist.

## The outputs are not deposited

The paper's data availability statement points to two Zenodo records. Both were
downloaded and inventoried on 2026-12-21:

| Record | Size | Contents |
|---|---|---|
| [10.5281/zenodo.17694153](https://doi.org/10.5281/zenodo.17694153) "ProteinChat data" | 274 MB | Train/valid/test **inputs** and Swiss-Prot **ground-truth** captions. The 700 free-form benchmark proteins are the 350 + 350 accessions in `pre_23_02_350_sampled_cov_40_0_ids.json` and `post_23_02_350_sampled_cov_40_0_ids.json`. No generated text. |
| [10.5281/zenodo.18842943](https://doi.org/10.5281/zenodo.18842943) "ProteinChat" | 582 KB | Source code and figures. No prediction outputs. |

The HuggingFace mirrors add nothing: `datasets/mignonjia/ProteinChatQA` is the
same QA triplets, and `models/mignonjia/proteinglm-1b-mlm-sft` is the xTrimoPGLM
encoder plus the `glm_llama_proj.pt` adaptor, without the Vicuna-13B LoRA that
the inference path needs. Regenerating the 700 predictions locally is therefore
not possible from the deposit, and regenerated text would not be the text the
human experts scored in any case.

This is a finding about the method's evaluability, not a complaint about the
authors: the outputs of a free-form predictor are its predictions, and without
them the reported correctness and completeness scores cannot be audited, the
23.4% "beyond existing annotation" rate cannot be recomputed, and the two case
studies below are the only claims anyone outside the group can check.

[cohort.yaml](PROTEINCHAT_EVALUATION/cohort.yaml) records the 700 benchmark
accessions with their pre- and post-2023-02 split, so the cohort is ready if the
outputs are released later.

## What was reviewed

Five proteins, the only ones whose ProteinChat output is printed verbatim. The
outputs are transcribed in
[published-predictions.yaml](PROTEINCHAT_EVALUATION/published-predictions.yaml);
the per-gene assessments are in `genes/<org>/<gene>/<gene>-proteinchat-predictions-review.yaml`.

| Protein | Gene | Figure | Prediction | Assessment |
|---|---|---|---|---|
| A0A1J0HSR1 | PESFW/iacI | Fig. 3a | regulator (CNN) + fusaric acid biosynthesis | **NPI** |
| Q5AUX9 | EMENI/dbaG | Fig. 3a | regulator (CNN) + "meroterpenol" biosynthesis | **NPI** |
| Q9U281 | worm/his-72 | Fig. 5 | nucleosome (CNN), histone boilerplate (UNC), chromatin constituent (LSP) | mixed |
| Q9XZG9 | SPOLT/CECA | Fig. 5 | antibacterial, Gram-positive and Gram-negative | **CNN** |
| Q9LU44 | ARATH/SF1 | Fig. 5 | pre-mRNA splicing, zinc binding | **CNN** |

### iacI: the cited cluster refutes the prediction

ProteinChat called A0A1J0HSR1 a regulator in the cluster that "mediates the
biosynthesis of the mycotoxin fusaric acid". The paper supports this by noting
that iacI sits in a 12-gene cluster with two regulators, like the Fusarium FUB
cluster, and cites MIBiG BGC0001624. That accession is titled *iso-A82775C
biosynthetic gene cluster from Pestalotiopsis fici*, and its gene list is a
tyrosinase, an SDR, an EthD protein, a prenyltransferase, a cupin, four
oxidoreductases, the two regulators and a hypothetical protein — no PKS, no
NRPS. Fusaric acid is a polyketide-amino acid hybrid requiring the FUB1 PKS, so
this cluster cannot make it, and the product it does make is exactly what the
ground-truth annotation says. "Two pathway-specific regulators" is a feature of
fungal biosynthetic gene clusters generally and does not identify a product.

The paper additionally infers that iacI "likely belongs to the Zn(II)2Cys6
family" from a middle homology region match. UniProt annotates one Pfam domain,
PF11951 Fungal_trans_2, and no Zn(II)2Cys6 binuclear cluster domain.

### dbaG: an invented compound, and the wrong chemical class

ProteinChat called Q5AUX9 a regulator of the cluster making "the fungal
meroterpenoid compound meroterpenol". **"Meroterpenol" occurs in none of the
415,819 deposited training captions** and in no natural-product literature; the
class term is meroterpenoid. The class assignment is wrong independently of the
name: *dba* stands for "derivative of benzaldehyde", and Gerke et al. 2012
(PMID:23001671) showed the cluster comprises a polyketide synthase producing
DHMBA. A meroterpenoid needs a terpenoid moiety, and the dba cluster has no
enzyme contributing one; the A. nidulans meroterpenoids austinol and
dehydroaustinol come from a separate DMOA-derived pathway.

Part of the paper's plausibility argument is that DbaA and DbaG "coordinate gene
expression across the entire dba biosynthetic cluster". DbaG is the protein under
review, so this is its existing annotation, and cannot show that the prediction
exceeds it.

## Training-caption overlap

[analyze.py](PROTEINCHAT_EVALUATION/training-overlap/analyze.py) searches the
deposited training captions for the wording of each published prediction;
[RESULTS.md](PROTEINCHAT_EVALUATION/training-overlap/RESULTS.md) is its output.

- `mediates the biosynthesis of the mycotoxin fusaric acid` — **3** training
  captions, all FUB aspartate kinases of *Fusarium*, none a transcription factor.
- `fungal meroterpenoid` — **84** training captions, several of them subunits of
  the *A. nidulans* austinol/dehydroaustinol clusters, i.e. the same organism as
  dbaG.
- `meroterpenol` — **0**.
- `antibacterial activity against several Gram-positive and Gram-negative
  bacteria` — **50**, including P14661 with the same leading "Has" as
  ProteinChat's answer for Q9XZG9.

None of the five reviewed accessions is in the training id list. Two points the
paper does not state: Q9XZG9 is in the **validation** split, so it was available
for model selection, and both Fig. 3a case studies fall in the **pre-2023-02**
half of the benchmark, the half whose Swiss-Prot entries predate the training
release — which is where a memorized-template failure is most expected and least
diagnostic of generalization.

The paper argues against memorization from METEOR scores concentrated between
0.5 and 0.9 against the nearest training caption (Fig. 3b). That measures
distance from the *whole* nearest caption; it does not detect a short product-naming
clause copied from one training caption into an otherwise different sentence,
which is the failure mode in both case studies.

## Limits of this review

- Five predictions is not a sample from which to estimate the method's accuracy.
  The two case studies in particular were chosen by the authors to be impressive,
  and the paper states they were randomly selected from the subset judged to go
  beyond the reference, so they are a sample of that subset, not of the benchmark.
- The reviews rest on abstracts for PMID:23001671 and PMID:29384350; neither is
  cached in full text here. Both abstracts state the relevant facts directly.
- Nothing here disputes the paper's benchmark metrics, its comparison against
  BLASTp, Foldseek, ProtNLM, InstructProtein and GPT-4, or its discrete-category
  results. On Q5AUX9 the BLASTp baseline returned UvrB, a bacterial DNA repair
  protein; ProteinChat at least identified a fungal cluster regulator.

## Next steps

1. Ask the authors to deposit the 700 free-form predictions, and the per-protein
   expert correctness and completeness scores, so the benchmark can be reviewed.
2. If they are released, review a stratified sample across both temporal halves,
   with the training-caption overlap check run on every prediction rather than
   on five.
3. Fold the "named entity absent from training captions and from the literature"
   check into the general prediction-review workflow; it caught the fabricated
   compound here in one query, and nothing in the current checklist asks for it.
