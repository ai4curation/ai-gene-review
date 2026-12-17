# ACSS2 review notes

Deep research could not be generated for this review because the configured
providers were unavailable, so this note records the manual evidence synthesis.

ACSS2 is the nucleocytosolic AMP-forming acetyl-CoA synthetase. PMID:10843999
cloned the human 701 aa cytosolic enzyme and showed that the recombinant enzyme
"produced acetyl-CoA from acetate in a reaction that required ATP". Reactome
R-HSA-71735 captures the cytosolic reaction: "Cytosolic ACSS2
(acetyl-coenzyme A synthetase) catalyzes the reaction of acetate, coenzyme A,
and ATP to form acetyl-CoA, AMP, and pyrophosphate".

PMID:28552616 showed that glucose deprivation sends ACSS2 from the cytosol to
the nucleus in a Ser-659, importin/KPNA1 and AMPK-dependent route. The same
study showed that nuclear ACSS2 binds TFEB at lysosomal and autophagy promoter
regions, locally produces acetyl-CoA for histone H3 acetylation and promotes
TFEB target-gene transcription. This supports the human nucleus rows and makes
the mouse-derived chromatin-binding and transcription-coactivator assertions
plausible but secondary to the enzyme's core acetate-activation activity.

PMID:38369012 directly assayed human ACSS2 on short-chain fatty acids and
found efficient acetate activation, no crotonyl-CoA or butyryl-CoA generation,
and "a very low activity with the 3-carbon propionate." The GO:0050218
propionate-CoA ligase rows are therefore real biochemistry at low efficiency,
not evidence for a core ACSS2 propionate function.

PMID:39561764 identified a second activity in which nuclear ACSS2 converts
lactate to lactyl-CoA and couples to KAT2A-dependent histone lactylation. GO
does not yet expose a lactyl-CoA synthetase activity term in this review, so the
newer activity is recorded as an open term request rather than forced onto
acetyl-CoA synthetase activity.

The Reactome R-HSA-5688289 mitochondrial-matrix GOA row is a gene-identity
error. Schwer et al. 2006 studied the historical "AceCS2", which is the
mitochondrial enzyme now named ACSS1; Reactome's deacetylation event was
attached to cytosolic ACSS2, producing an ACSS2 mitochondrial matrix row that
should be repointed to ACSS1.

The TFEB and AMPK/PRKAA2 interactions explain ACSS2 nuclear import and promoter
activity, not undifferentiated protein binding.

The GOA export has two identical ISS rows for GO:0050218 propionate-CoA ligase
activity. They differ only in GAF date, so both were kept as separate YAML rows
with the same action. The four cytoplasm rows are true but too general because
the review keeps direct cytosol and nucleus rows. The HPA GO_REF:0000052
nucleoplasm row was left undecided: ACSS2 is clearly nuclear, but the local
cache does not expose the Human Protein Atlas image-level record needed to
verify the more granular nucleoplasm call.
