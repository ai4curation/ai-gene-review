# FHIT review notes

FHIT is the human bis(5'-adenosyl)-triphosphatase of the HIT fold family. The
core enzymatic activity is hydrolysis of Ap3A to AMP and ADP: Barnes et al.
showed that recombinant human Fhit is a dinucleoside
5',5"'-P1,P3-triphosphate hydrolase with Ap3A as the preferred ApnA substrate
[PMID:8794732], and Pace et al. trapped the covalent Fhit-AMP intermediate used
by His96 during MgAp3A hydrolysis [PMID:15182206].

The PANTHER PTHR46981 slice is small and coherent. The PANTHER 19.0 family
tree contains 23 FHIT-like Deuterostomia leaves, all in SF1, with the human
leaf under the same Euarchontoglires subclade as the PAINT mouse and rat
ortholog seeds. The Ap3A hydrolase and Ap3A catabolic process assertions at
the PTN005327820 root are therefore safe for the human leaf. The same root also
carries MDM2/p53 regulatory terms seeded only by human FHIT; those rows are
true for human FHIT but should be interpreted as non-core and need a broader
PAINT seed set before being treated as a deuterostome family feature.

Human FHIT also catalyzes weaker HIT-active-site side reactions. Guranowski et
al. showed adenylylsulfatase and nucleoside 5'-phosphoramidase activities on
adenosine 5'-phosphosulfate and adenosine 5'-phosphoramidate [PMID:18694747].
Wojdyla-Mamon and Guranowski showed ammonolysis of adenosine
5'-phosphosulfate by recombinant human Fhit under high-ammonia assay
conditions and explicitly left the physiological relevance open
[PMID:26181368].

The direct non-catalytic annotations are cancer-cell regulatory activities
that are biologically plausible but contextual. Nishizaki et al. found that
FHIT coexpression blocks the MDM2-p53 association and stabilizes p53 in human
NSCLC cells [PMID:15313915]. Weiske and Huber found that Fhit directly binds
beta-catenin and represses beta-catenin/TCF-dependent transcription, while the
same paper says Fhit does not bind LEF-1 directly; the IntAct LEF1 GO:0005515
row appears to reflect a ternary Fhit/beta-catenin/LEF-1 complex rather than a
direct LEF1 interaction [PMID:18077326].

The DDIT4L row is a high-throughput BioPlex root protein-binding row; no more specific molecular-function term is justified from that screen, and GO:0005515 is removed because it is uninformative rather than because the interaction is ruled out.

No GO-CAM or module is needed for this PR. The local module inventory has a
diadenosine tetraphosphate turnover module and explicitly excludes the related
FHIT/Ap3A branch; FHIT itself contributes a single Ap3A hydrolysis step rather
than a multi-part biological module.
