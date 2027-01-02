# Bla g 2 (P54958, *Blattella germanica*) — curation notes

Part of the [ALLERGENS](../../../projects/ALLERGENS.md) cohort (issue #4033), which works
the UniProt KW-0020 registry by intervention pressure × function uncertainty. Bla g 2 is
the first insect entry in the cohort and scores high on both axes: it is the dominant
German-cockroach allergen and a recombinant-vaccine and immunotherapy target, and what it
does in the cockroach is not known.

## Provider deep research

`just deep-research BLAGE P54958 --provider perplexity` was attempted and failed in this
environment (no provider credentials; the runner reports `Provider 'perplexity' not
available. Available: claude_code`). No `-deep-research-*.md` file was written, and none
was hand-authored under that name. These notes are my own, with provenance inline.

## Identity

- UniProt P54958 / `ASP2_BLAGE`, 352-residue precursor: signal peptide 1–19, propeptide
  20–24 removed in the mature form, mature chain 25–352; peptidase A1 (pepsin-like)
  domain 39–346 [source: file:BLAGE/P54958/P54958-uniprot.txt "FT   SIGNAL          1..19"].
- `DR   InterPro; IPR001461; Aspartic_peptidase_A1.`, `Pfam PF00026 Asp`,
  `PROSITE PS51767 PEPTIDASE_A1`, MEROPS `A01.950`; UniProt records
  [source: file:BLAGE/P54958/P54958-uniprot.txt "Belongs to the peptidase A1 family"].
- Five disulfide bridges, three N-glycosylation sites (N117 predicted; N295 and N340
  determined in the crystal structures), a structural Zn site, and a homodimer.
- Four crystal structures: 1YG9 (1.30 Å), 2NR6, 3LIZ, 4RLD.
- WHO/IUIS allergen designation **Bla g 2**; Allergome 141. IgE prevalence 57.6 % in 106
  cockroach-allergic sera
  [source: PMID:7642642 "A survey of 106 sera from CR allergic patients showed the prevalence of IgE antibodies to Bla g 1 and Bla g 2 to be 30.2% and 57.6%, respectively."],
  reported elsewhere as a
  [source: PMID:11818327 "prevalence of IgE responses of 60 to 80%"].

## The headline: Bla g 2 is a catalytically dead aspartic protease

Three independent lines agree, two of them experimental.

**1. Homology model plus enzyme assay (2002).** Pomés and colleagues modelled Bla g 2 on
pepsin and chymosin and assayed the protein:
[source: PMID:11818327 "suggested that Bla g 2 was inactive and homologous to mammalian pregnancy-associated glycoproteins. This was confirmed experimentally by enzyme assay."]
(the substitutions they mean are in the catalytic triads and in the flap region.) Their
conclusion was explicitly that
[source: PMID:11818327 "The results show dissociation between enzymatic activity and allergenicity for Bla g 2"].

**2. Crystal structure at 1.3 Å (2005).** The structure is
[source: PMID:15811379 "the first structure of an aspartic protease in which conserved glycine residues, in two canonical DTG triads, are substituted by different amino acid residues."]
It also shows
[source: PMID:15811379 "the single phenylalanine residue insertion on the tip of the flap, with the side-chain occupying the S1 binding pocket"],
and the substitutions around the active site work by
[source: PMID:15811379 "increasing the distance between them to approximately 4A and establishing unique direct contacts between the flap and the catalytic residues. We attribute the absence of substantial catalytic activity in Bla g 2 to these unusual features of the active site."]

**3. Mutagenesis that tried to restore activity and could not (2005).** Wünschmann et al.
rebuilt the canonical triads and the flap by site-directed mutagenesis and still found no
activity:
[source: PMID:15990787 "Recombinant Bla g 2 Wt and Mut did not show enzymatic activity in a milk-clotting and hemoglobin assay."]
A modified haemoglobin assay detected pepstatin-inhibitable residual activity only at
20 µg/ml, [source: PMID:15990787 "whereas pepsin was active at a 1000-fold lower concentration"],
i.e. at roughly 4 mM allergen. Their reading of that number is the one this review adopts:
[source: PMID:15990787 "This weak activity suggests that proteolysis is not the primary function of this allergen and that it is unlikely to contribute to the allergenicity of Bla g 2."]
They also noted that the cleft is probably a binding site rather than a catalytic one:
[source: PMID:15990787 "Bla g 2 has a cleft that might specifically bind ligands other than pepstatin."]

### Residue check, done here on the sequences

The papers' DTG argument is checkable without an alignment, because UniProt carries curated
`ACT_SITE` features on both the target and a canonical comparator, and the triad is the
catalytic Asp plus the next two residues. Human cathepsin D (P07339, the closest
well-characterised relative type named in the cloning paper) has `ACT_SITE 97` and
`ACT_SITE 295`; reading each triad off the sequence gives **D97-T98-G99** and
**D295-T296-G297**. Bla g 2 has `ACT_SITE 55` and `ACT_SITE 239`, and its triads read
**D55-S56-T57** and **D239-T240-S241**. Both catalytic aspartates are retained; **both
triad glycines are gone** (Gly→Thr at the first, Gly→Ser at the second). Checked with
`ai-gene-review sequence-read residues` against P54958 sv 1 and P07339 sv 1; recorded as
machine-checkable `residue_claims` on both overruled rows.

The structural Zn ligands are **H178, H186, D326, D330** (UniProt `BINDING` features, all
confirmed against the sequence). The structure paper reports that
[source: PMID:15811379 "Five disulfide bridges and a Zn-binding site confer stability to the protein"].
This is a stabilising site, not a catalytic one — it is nowhere near the A1 active-site cleft
(which is built from the two Asp triads), and no paper proposes a catalytic role for it.

## What the GOA rows claim, and why both are wrong

Both existing rows are electronic (IEA, `GO_REF:0000120`, WITH/FROM
`InterPro:IPR001461|PANTHER:PTN001008072`):

| term | aspect | action |
|---|---|---|
| GO:0004190 aspartic-type endopeptidase activity | MF | REMOVE |
| GO:0006508 proteolysis | BP | REMOVE |

Neither survives. The activity row asserts exactly what two experimental papers refute, and
the process row asserts that the protein does the cleaving in proteolysis, which it does
not. Under the promiscuous-activity tiers in `projects/ENZYME_SPECIFICITY.md` the ~4 mM
residual activity is noise-level, and the German cockroach has genuine digestive aspartic
proteases of its own, so `REMOVE` rather than `MARK_AS_OVER_ANNOTATED` is the right tier even
before the IEA status is considered. The IEA mapping itself is the kind this repository
treats as demonstrably wrong: IPR001461 is correct for family A1 as a whole but the family
contains a well-populated set of catalytically dead members (Bla g 2, *Periplaneta* Per a 2,
*Leucophaea* Lma-p54, the mammalian pregnancy-associated glycoproteins), and the mapping
reaches all of them. Recorded as a `SCOPE_OVER_REACH` source defect against InterPro.

The PANTHER node `PTN001008072` in the same WITH/FROM was **not** inspected: this runner has
no local PANTHER release (`just fetch-panther-release` was not run, and
`just check-panther-release` reports the pinned 19.0 snapshot unavailable here), so
`just phylo` could not build `P54958-phylo.yaml`. These are IEA rows rather than IBA, so no
tree quote is required, but nothing is asserted here about where PAINT placed the activity or
whether the node itself needs a change. That is the one loose end a follow-up with the
PANTHER release should close.

## What is actually known about the protein in the cockroach

Very little, and the one thing UniProt asserts is not among it.

- **The 1995 cloning paper localised the protein, and only suggested a function.** It found
  [source: PMID:7642642 "High concentrations of Bla g 2 were found in CR digestive organs (esophagus, gut, and proventriculus)."]
  and on that basis went no further than
  [source: PMID:7642642 "suggest that the allergen functions as a digestive enzyme in the cockroach"].
  UniProt states this flatly, with no evidence tag:
  [source: file:BLAGE/P54958/P54958-uniprot.txt "Functions as a digestive enzyme in the cockroach."]
  That sentence is a hedge promoted to an assertion and then contradicted by the two activity
  papers above. Filed as a `WRONG_STATEMENT` source defect against UniProt, with the retained
  `EC=3.4.23.-` in the `DE` block filed as a second, lower-confidence query.
- **Expression is not digestive-organ-restricted.** The 2022 tissue and life-stage survey
  found that [source: PMID:35650514 "We found that Bla g 2 protein was detected in every sampled tissue, including the male tergal glands."],
  with the highest abundance in adult males and their tergal glands, and showed the tergal
  gland mRNA is translated in situ rather than acquired from the environment. Tergal-gland
  secretions are a nuptial gift the female feeds on, and
  [source: PMID:35650514 "tergal gland secretions in the German cockroach (Blattella germanica L.) contain the human allergen Bla g 2"].
  A protein whose peak expression is a male courtship gland is a poor fit for a digestive
  enzyme, quite apart from having no catalytic activity.
- **The authors of that survey say the function is open**, in as many words:
  [source: PMID:35650514 "the function of Bla g 2 (an inactive aspartic protease) in the tergal glands and cockroach physiology, in general, is not known"].
- **The same is true of the homologs.** In the American cockroach,
  [source: PMID:35650514 "Per a 2 is also an inactive aspartic protease of unknown function"],
  and *Leucophaea maderae* Lma-p54 is another inactive A1 member whose mRNA localises to
  nymphal tergites. The inactivity is therefore an ancestral property of a cockroach clade,
  not a defect of this one gene — which is a reason to expect a real, non-catalytic function
  rather than a decaying pseudogene product.
- **The protein is excreted and persists outside the animal.** Bla g 2 is quantified in
  cockroach feces and settled house dust, and
  [source: PMID:21175054 "The results indicate that Bla g 1 and Bla g 2 allergens can persist in feces for several months under usual household humidity and temperature."]
  With the cleavable signal peptide, this is what supports the proposed
  `GO:0005576 extracellular region` row.
- **Dimerisation matters for allergenicity, not for function in the insect.**
  [source: PMID:18519566 "The mutant proteins induced less beta-hexosaminidase release from mast cells than the wild-type Bla g 2, suggesting a functional role of dimerization in allergenicity."]
  Note that this paper numbers residues on the mature chain (C51a, C113, Asn-52), not on the
  precursor, so none of its positions are quoted against the canonical sequence here.

## Proposed rows

- `GO:0008270` zinc ion binding, NEW, IDA (PMID:15811379). A four-ligand site
  (H178/H186/D326/D330) resolved crystallographically and reported as stabilising. This is
  the only molecular property of Bla g 2 that is experimentally established, which is why it
  carries the core function — with the description saying plainly that the evolved activity
  is unknown.
- `GO:0005576` extracellular region, NEW, IDA (PMID:21175054, plus the signal peptide).

No process term is proposed. There is no candidate: the only process Bla g 2 has ever been
placed in is digestion, which the activity work removes, and tergal-gland secretion has no
GO term and no demonstrated role for this protein.

## Where this leaves the allergen-cohort metric

Bla g 2 lands in the same quadrant as Fel d 1, Can f 1, Bet v 1 and Alt a 1: heavily
IgE-targeted, actively engineered as a recombinant vaccine and immunotherapy reagent, and
of unknown native function. It adds a distinct failure mode to the cohort, though. For Fel d 1
and Alt a 1 the gap is that nobody has found an activity; here an activity was *assumed*
from the fold, propagated electronically into GO, written into UniProt's FUNCTION line as
fact, and refuted twenty years ago — so the cohort's first insect entry is a case where the
curation record actively misstates the function rather than merely lacking it.

## Follow-ups

1. Fetch the PANTHER release and run `just phylo BLAGE P54958`; check whether PAINT asserts
   peptidase activity at `PTN001008072` or above, and whether an IRD/IKR is warranted for the
   inactive cockroach clade. Not done here (no local release).
2. Consider a curated rule (`rules/curated/CR-nnnn.yaml`) keyed on substitution of either DTG
   triad glycine, to hold back `IPR001461 → GO:0004190` for the inactive A1 members. Deliberately
   not authored in this PR: `rules/` is a different slice, and the rule should be written once
   against several members (Per a 2, Lma-p54, the PAGs), not off a single gene.
3. Extend the cohort to the rest of the insect allergens (Bla g 1, 4, 5, 11; Per a 2) and run the
   IEDB epitope ETL for taxon 6973 so Bla g 2's epitope load enters
   `projects/ALLERGENS/iedb_epitopes.tsv` and the index. Not done here; the project-page counts
   are updated in a separate status PR, per the repository's parallel-PR rule.
