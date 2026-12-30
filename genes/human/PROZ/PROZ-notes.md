# PROZ (protein Z) — curation notes

Human PROZ, UniProtKB:P22891. Anticoagulants batch of the RGD_PATHWAY_ONTOLOGY campaign,
with TFPI, SERPIND1, SERPINA10 and PROCR. Reviewed alongside SERPINA10, which is its
obligate partner.

## Deep research

None: perplexity is unavailable project-wide, asta returned off-topic retrieval for an
earlier batch, and openscientist failed for the batch before this one. Research by hand,
plus an original alignment recorded in `PROZ-bioinformatics/`.

## A protease that is not one

Protein Z has the architecture of a vitamin K-dependent coagulation protease — Gla domain,
two EGF-like domains, peptidase S1 domain (175-400) — and none of the activity. UniProt
says so in a CAUTION, which is the kind of statement that settles a review:

[source: file:human/PROZ/PROZ-uniprot.txt "CAUTION: Although related to peptidase S1 family vitamin K-dependent clotting factors, it has lost two of the essential catalytic residues and therefore lacks protease activity."]

The record carries **no `ACT_SITE` features at all**, unlike every genuine protease in the
family. What it actually does is act as a cofactor: [source: file:human/PROZ/PROZ-uniprot.txt "FUNCTION: Appears to assist hemostasis by binding thrombin and promoting its association with phospholipid vesicles. Inhibits activity of the coagulation protease factor Xa in the presence of SERPINA10, calcium and phospholipids."]

GOA nevertheless annotates `GO:0004252` serine-type endopeptidase activity and `GO:0006508`
proteolysis, each by IBA and by InterPro2GO.

## Which two residues — established, not asserted

UniProt says two catalytic residues are lost but not which, and the project's rules require
a `PSEUDO_OR_SUBACTIVITY_LOSS` argument to carry `residue_claims` with checked positions.
The phylo extract has no `residue_sites` for this family, so I derived them.

`PROZ-bioinformatics/triad_check.py` aligns PROZ against **coagulation factor X**, chosen
because the tree extract names it as the nearest of this row's own PAINT seeds, and whose
triad is annotated with `ACT_SITE` features at 276/322/419. Both sequences come from the
committed UniProt flat files; nothing is fetched and no result is written into the script.

| role | F10 | PROZ | status |
|---|---|---|---|
| general base (His) | His276 | **Lys218** | lost |
| orienting acid (Asp) | Asp322 | **Asp261** | retained |
| nucleophile (Ser) | Ser419 | **Met352** | lost |

All three positions were then checked against the real sequence with
`ai-gene-review sequence-read residues human PROZ K218 D261 M352`, which confirms each and
places all three inside the annotated Peptidase S1 domain — so this is loss within a
retained fold, not absence of the domain.

The pattern is the signature of a pseudo-protease kept for binding: base and nucleophile
gone, orienting acid retained. Losing the nucleophilic serine is the decisive part, because
without it no acyl-enzyme intermediate can form; this is abolition of the chemistry, not
partial impairment. Two independent lines agree — my alignment and UniProt's curated
CAUTION — which matters because a pairwise alignment at 33% identity places columns only
approximately.

## The tree, including what it says against the verdict

Both removed rows quote their PAINT node summary, and both quotes include the sentence that
cuts against me: **"PROZ is inside that clade"**. The nodes are deep — Bilateria for the
activity, the family root for proteolysis — with PROZ 16 to 17 steps below across three
duplications.

So descent from a protease ancestor is real and is not disputed. What the tree cannot see is
that the catalytic machinery was dismantled in this lineage *after* the split, which is
exactly the failure mode the project names `PSEUDO_OR_SUBACTIVITY_LOSS`: the node placement
is defensible and the inheritance is not. Worth adding that all five or six seeds are
**paralogs** of PROZ rather than orthologs, at 33% identity to the nearest — weak ground for
transferring an enzymatic activity even before the residues are considered.

## What survives, and how specifically GO can express it

`GO:0005509` calcium ion binding comes from the *same* InterPro mapping as the removed rows
and is **accepted**: the Gla domain's gamma-carboxyglutamates chelate calcium, which is what
tethers protein Z to anionic membranes, and that membrane binding is the functional core of
what it does. The family signature gets the calcium right and the catalysis wrong.

With the endopeptidase rows gone, calcium binding is the only *other* molecular function on this gene, beside the
GO:0030674 adaptor activity this review asserts — and it says nothing about what protein Z is for. The actual function, binding
SERPINA10 and localising it, through its own Gla domain, to the membrane surface where
factor Xa is assembled (about a 2000-fold acceleration), is expressed in GO only at the
level of the adaptor branch; this review asserts GO:0030674 protein-macromolecule adaptor
activity and proposes a more specific child. Raised as a `suggested_questions` entry rather than
invented, along with the question of whether the InterPro mapping should be revisited, since
a catalytic-domain signature will misfire on every pseudoenzyme in the family.

`GO:0007596` blood coagulation is **kept as non-core** rather than corrected laterally,
which is a deliberate departure from how the fibrinolysis batch handled the equivalent rows.
Protein Z's effect is anticoagulant, so a signed term would be the negative one — but this row's own evidence does not establish a direction, which is the test the project sets for a
MODIFY's replacement. The curated function asserts both directions at once: protein Z [source: file:human/PROZ/PROZ-uniprot.txt "FUNCTION: Appears to assist hemostasis by binding thrombin and promoting its association with phospholipid vesicles"] (pro-coagulant) and [source: file:human/PROZ/PROZ-uniprot.txt "Inhibits activity of the coagulation protease factor Xa in the presence of SERPINA10, calcium and phospholipids"]
(anticoagulant). It is the pro-haemostatic half that makes the sign indeterminate, so neither
signed term is the replacement. (Correction, 2026-12-27: this sentence previously gave two other tests - that the gene has no signed
row to point at, and that no asserted replacement in this review reaches it. Both are superseded; the review file
records them as an inconsistency across the five genes and corrects to the single test above.) The direction is recorded in the reason instead of
manufactured as a term.

The ER lumen and Golgi lumen TAS rows come from Reactome's gamma-carboxylation and transport
events — where the Gla domain is *made*, which every vitamin K-dependent factor passes
through — so under the organelle policy they are transit rather than residence, and are
marked over-annotated.

**A correction to this file (2026-12-27).** Two of the six secretory-route rows are ARBA mappings on
`GO_REF:0000117`, not Reactome rows; the paragraph above described the whole group as Reactome's. The verdict is
unchanged either way, and the review file separates the two provenances on the rows themselves.

