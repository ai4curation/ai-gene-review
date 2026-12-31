# Mup1 (mouse, UniProtKB:P11588) review notes

## Literature search scope (2026-12-10)

No provider deep research was available. I read:

- PMID:19258313 (Zhou, Jiang and Rui 2009, JBC; PMC2670120): full text is cached in
  `publications/` and I read the results and discussion in full, in particular the insulin
  signaling experiment (Fig. 3B) behind the GO:0005009 row.
- PMID:19336396 (Hui et al. 2009, JBC; PMC2682853): full text cached and read.
- Abstracts of PMID:11316880, PMID:17086191, PMID:17935991, PMID:21205906, PMID:6643987,
  PMID:6707444 (all abstract-only), and PMID:18064011 (Chamero et al. 2007, MUP proteins as
  pheromone ligands), fetched for this review.
- Europe PMC search "(MUP1 OR \"major urinary protein 1\") (glucose OR metabolism OR receptor)
  mice": no report of MUP1 binding or activating the insulin receptor.

## What MUP1 is

A secreted lipocalin made mainly by the liver, circulating in blood and excreted in urine, that
binds small volatile pheromones in its beta-barrel and also acts itself as a protein pheromone
detected by vomeronasal neurons.

- [source: PMID:11316880 "The mouse major urinary proteins are pheromone-binding proteins that function as carriers of volatile effectors of mouse physiology and behavior."]
- [source: PMID:18064011 "Our results substantiate the idea of MUP proteins as pheromone ligands that mediate male-male aggression"]
- [source: PMID:19258313 "Major urinary protein (MUP) 1 is a lipocalin family member abundantly secreted into the circulation by the liver."]

## The receptor-term row (GO:0005009 insulin receptor activity, IDA, UniProt, PMID:19258313)

GO:0005009 is_a GO:0004714 transmembrane receptor protein tyrosine kinase activity. MUP1 is a
180-residue secreted lipocalin with no transmembrane segment or kinase domain, so the term cannot
apply. The full text of the cited paper measured insulin receptor tyrosine phosphorylation in liver
and found MUP1 did not change it:

- [source: PMID:19258313 "Insulin similarly stimulated tyrosine phosphorylation of the insulin receptor in both MUP1 and β-gal adenovirus-infected mice"]
- [source: PMID:19258313 "In addition, MUP1 overexpression neither significantly altered plasma insulin levels nor enhanced insulin signaling."]

The authors instead propose an unidentified MUP1 receptor on hepatocytes. Decision: REMOVE, with a
WRONG_TERM source defect to UniProt at CONFIRMED confidence (full text read; the paper argues
against any insulin-receptor mechanism). The IEA GO:0008286 insulin receptor signaling pathway row
is an inter-ontology inference from the GO:0005009 row and goes with it.

The companion paper (PMID:19336396) found enhanced insulin-evoked Akt phosphorylation in skeletal
muscle after two weeks of MUP1 infusion, which the authors attribute to improved mitochondrial
function; that is an indirect effect, not insulin receptor activity either.

## Other rows

- The many IDA process rows from PMID:19336396 (mitochondrion organization, aerobic respiration,
  heat generation, locomotor rhythm, etc.) are whole-animal consequences of chronic MUP1 infusion
  in db/db mice. MUP1 is an extracellular protein and does none of that work itself. Marked
  over-annotated where the term asserts participation in an intracellular process, kept as
  non-core where the term names a physiological regulation the paper showed.
- Nucleus and cytosol IDA rows from PMID:6643987 (a 1983 electrophoresis study of MUP components in
  urine, serum and liver) conflict with a signal-peptide secreted protein. Full text not readable;
  marked over-annotated with a CHECK query to UniProt (the assigning group) rather than removed.
- Pheromone binding IDA from PMID:21205906 is a computational (WaterMap) study; the claim is right
  but the evidence code looks wrong; CHECK query to MGI.
