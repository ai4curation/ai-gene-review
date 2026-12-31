# SPAP8A3.02c (ofd2) — curation notes

Fission yeast *ofd2* (systematic id SPAP8A3.02c, UniProtKB:Q9UT12). PomBase names the
product "histone H2A dioxygenase Ofd2"; UniProt carries no gene name for the entry, so
this folder uses the systematic id, as other unnamed *S. pombe* genes in this repository
do.

Reviewed on 2026-12-16 while shadowing go-annotation 6737, which reports that PAINT node
PTN000471721 propagates `GO:0005759` mitochondrial matrix and `GO:0006631` fatty acid
metabolic process onto this gene. See `issues/go-annotation/6737/shadow.md` for that
analysis and `interpro/panther/PTHR21052/PTHR21052-review.yaml` for the node assessment.

## What the protein is

A 225-residue 2-oxoglutarate- and Fe(II)-dependent dioxygenase of the AlkB subfamily,
with a Fe2OG dioxygenase domain at residues 114–219
[source: file:SCHPO/SPAP8A3.02c/SPAP8A3.02c-uniprot.txt "DOMAIN 114..219"].
Recombinant Ofd2 decarboxylates 2OG in an Fe(II)- and histidine-dependent manner, and
the activity is stimulated by histones
[source: PMID:21949882 "dependent on Fe(II) and a histidine residue predicted to be involved in Fe(II)"].
The iron-coordinating mutant abolishes it
[source: PMID:22235339 "The catalytic mutant Ofd2 H132A totally abolished release of CO2 to background levels, confirming that the dioxygenase domain was required for activity."].
Among the core histones the activity tracks H2A
[source: PMID:22235339 "found that the activity was associated with cH2A"], and the modified site
lies in an HxxLR motif, which the authors read as a hydroxylation rather than a
demethylation
[source: PMID:22235339 "these data suggest that Ofd2 catalyses hydroxylation of an amino acid residue. The HxxLR motif that we identified most likely contains the site of hydroxylation."].
No GO molecular-function term names a histone-residue hydroxylase of this kind, and the
paper does not pin the residue, so the review stops at `GO:0016706`.

## Where it acts

Ofd2-GFP is nuclear and is excluded from the nucleolus
[source: PMID:21949882 "Ofd2-GFP accumulated in the nucleus and was excluded from the nucleolus"],
in agreement with the ORFeome localisation screen (PMID:16823372), which also recorded
some cytoplasmic signal. The 2011 authors attribute the cytoplasmic staining to
overexpression of the fusion. ChIP places the protein on chromatin at specific promoters
[source: PMID:22235339 "Ofd2 was found to be enriched at the 5′ region of each of the three oxidative phosphorylation genes previously identified as Ofd2 regulated"].
UniProt reports no transit peptide and a mature chain of 1..225
[source: file:SCHPO/SPAP8A3.02c/SPAP8A3.02c-uniprot.txt "CHAIN 1..225"],
whereas human ALKBH7 carries a predicted 20-residue mitochondrial presequence. There is
no evidence of mitochondrial residence for Ofd2 in any source consulted.

## What it does biologically

Deleting *ofd2* changes the hypoxic transcriptional programme, and the protein is
recruited to oxidative-phosphorylation gene promoters specifically under low oxygen
[source: PMID:22235339 "repression of oxidative phosphorylation genes during hypoxic stress. We show"].
The gene is itself transcriptionally induced by hypoxia, which is what PomBase's IEP row
records; the row cites PMID:18418381, the Ofd1/Sre1 study, whose cached abstract is about
Ofd1 and does not mention Ofd2. The 2012 paper states that *ofd2* "had been shown to be
transcriptionally up-regulated by hypoxic stress" and cites an earlier low-oxygen
expression study, so the IEP plausibly comes from data in that paper's full text, which is
not cached here. This is not recorded as a wrong reference: the unread part of the paper
could easily contain the measurement.

DNA repair was tested and not found
[source: PMID:21949882 "We were not able to detect DNA repair activities for Ofd2, as previously observed"],
with no survival phenotype for the deletion
[source: PMID:21949882 "This result was supported by survival analysis of the ofd2− mutant, suggesting that Ofd2 is not a functional AlkB homolog."].
The `GO:0006974` IEA from InterPro:IPR032870 (Alpha-ketoglutarate-dependent dioxygenase
alkB homologue 7-like) therefore misfires on this member; the mapping is defensible for
mammalian ALKBH7, which has its own IDA for that term.

## Relation to ALKBH7 and to the PANTHER family

PANTHER places Ofd2 and human ALKBH7 in PTHR21052, both in subfamily SF0. By the family
alignment they share 23% identity over 180 columns
[source: file:SCHPO/SPAP8A3.02c/SPAP8A3.02c-phylo.yaml "23% identity over 180 aligned columns"],
and the 2011 authors reached the same view of the relationship
[source: PMID:21949882 "Ofd2, on the other hand, does not show strong similarity to any of the human AlkB homologs, and might represent a unique fungal evolutionary clade of AlkB homologs."].
The shared, well-supported inheritance is the catalytic one; the compartment and the
downstream biology are not shared, and asserting either at the family's Eukaryota node
produces errors in both directions. `genes/human/ALKBH7/ALKBH7-ai-review.yaml` had already
removed the chromatin and nucleus IBAs that this node sends the other way.
