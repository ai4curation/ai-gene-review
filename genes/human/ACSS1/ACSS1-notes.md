# ACSS1 review notes

Deep research could not be generated for this review because the configured
providers were unavailable, so this note records the manual evidence synthesis.

ACSS1 is the human mitochondrial AMP-forming acetyl-CoA synthetase. UniProt
records a mitochondrial-matrix location, acetate + ATP + CoA -> acetyl-CoA +
AMP + diphosphate as the physiological reaction, and a lower-affinity
propanoate + ATP + CoA -> propanoyl-CoA + AMP + diphosphate reaction by
similarity to mouse. The founding human paper called the enzyme "AceCS2" under
the historical nomenclature and reported: "We report that human acetyl-CoA
synthetase 2 (AceCS2) is a mitochondrial matrix protein." It also showed SIRT3
interaction, deacetylation of Lys-642 and activation of ACSS1 acetyl-CoA
synthetase activity. The modern HGNC symbol for that mitochondrial protein is
ACSS1, not ACSS2.

Reactome R-HSA-449911 places ACSS1 in the mitochondrial acetate-activation
step: "ACSS1 (acyl-CoA synthetase short-chain family member 1) in the
mitochondrial matrix catalyzes the reaction of acetate, coenzyme A, and ATP to
form acetyl-CoA, AMP, and pyrophosphate". The broader Reactome ethanol
oxidation event correctly uses mitochondrial acetate activation as the final
step after ethanol is oxidized to acetate, but this is a catabolic context for
the same mitochondrial ligase and not a separate core function of ACSS1.

PANTHER PTHR24095 propagates acetyl-CoA synthetase activity and acetyl-CoA
biosynthetic process from the ancient family node PTN000644161, both of which
fit ACSS1. The ACSS1/Acss1-specific PTN002515628 node asserts mitochondrion
from human ACSS1 and mouse Acss1 donors, which is supported by the human matrix
assay and by the cleavable ACSS1 mitochondrial transit peptide.

The GOA export has two identical ISS rows for GO:0050218 propionate-CoA ligase
activity. They differ only in GAF date, so both were kept as separate YAML rows
with the same action. ACSS1 probably can activate propionate weakly by analogy
to mouse Acss1, but ACSS3 is the dedicated mammalian mitochondrial propionyl-CoA
synthetase. The ACSS1 propionate rows are therefore marked over-annotated rather
than core. The Ensembl Compara acetate and propionate biosynthetic-process rows
are directionally wrong: ACSS1 consumes acetate or propionate to form acyl-CoA
thioesters, it does not synthesize the short-chain fatty acids.

The meaningful ACSS1 catalytic regulation interaction is ACSS1-SIRT3, not
undifferentiated protein binding.
