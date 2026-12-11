# FHIT review notes

FHIT is the human bis(5'-adenosyl)-triphosphatase of the HIT fold family. The
core enzymatic activity is hydrolysis of Ap3A to AMP and ADP: Barnes et al.
showed that recombinant human Fhit is a dinucleoside
5',5"'-P1,P3-triphosphate hydrolase with Ap3A as the preferred ApnA substrate
[PMID:8794732], and Pace et al. trapped the covalent Fhit-AMP intermediate used
by His96 during MgAp3A hydrolysis [PMID:15182206].

The gene's headline biology is tumor suppression rather than a simple Ap3A
clearance phenotype. FHIT sits at FRA3B, a very common fragile site that is
inactivated early in many epithelial tumors. Designed-allele experiments
separate the cancer-cell apoptotic phenotype from catalysis: H96 mutants lacking
hydrolase activity can still induce apoptosis, whereas substrate-binding
defects track loss of apoptosis [PMID:12574506]. The UniProt record therefore
curates that apoptosis depends on binding Ap3A or related compounds but not on
Ap3A hydrolysis. Semba et al. add a second requirement, Tyr-114, and connect it
to the PI3K-AKT-survivin arm in lung cancer cells [PMID:16407838].

The PANTHER PTHR46981 slice is small and coherent. The PANTHER 19.0 family
tree contains 23 FHIT-like Deuterostomia leaves, all in SF1, with the human
leaf under the same Euarchontoglires subclade as the PAINT mouse and rat
ortholog seeds. The Ap3A hydrolase and Ap3A catabolic process assertions at
the PTN005327820 root are therefore safe for the human leaf. The same whole
family root also carries MDM2/p53 regulatory terms that are true for human FHIT
but remain unresolved as deuterostome-wide PAINT assertions because the
adenoviral NSCLC experiment has not mechanistically connected the MDM2/p53 arm
to an ancestral FHIT property.

Human FHIT also catalyzes weaker HIT-active-site side reactions. Guranowski et
al. showed adenylylsulfatase and nucleoside 5'-phosphoramidase activities on
adenosine 5'-phosphosulfate and adenosine 5'-phosphoramidate [PMID:18694747].
Wojdyla-Mamon and Guranowski showed ammonolysis of adenosine
5'-phosphosulfate by recombinant human Fhit under high-ammonia assay
conditions and explicitly left the physiological relevance open
[PMID:26181368].

The direct non-catalytic annotations are cancer-cell regulatory outputs whose
mechanistic link to Ap3A binding remains open. Nishizaki et al. found that FHIT
coexpression blocks the MDM2-p53 association and stabilizes p53 in human NSCLC
cells [PMID:15313915]. Weiske and Huber found that Fhit directly binds
beta-catenin and represses beta-catenin/TCF-dependent transcription in reporter
assays, target-gene qPCR and ChIP assays; the H96N hydrolase-dead variant
represses beta-catenin transcription as well as wild type. That beta-catenin arm
was not proposed as a new GO biological-process row because the strongest data
come from one overexpression-heavy cell-culture study. The same paper says Fhit
does not bind LEF-1 directly and does form a ternary Fhit/beta-catenin/LEF-1
complex, so the IntAct LEF1 GO:0005515 row is a real co-complex lead but not
evidence of direct LEF1 binding [PMID:18077326].

UniProt also curates weak activity on Ap4A, which Barnes et al. report alongside
the Ap3A preference. No Ap4A GOA row is present and this review did not propose
an Ap4A term because the principal FHIT reaction is Ap3A hydrolysis and the
physiological importance of the lower-preference Ap4A reaction is not resolved.

The DDIT4L row is a high-throughput BioPlex root protein-binding row; no more specific molecular-function term is justified from that screen, and GO:0005515 is removed because it is uninformative rather than because the interaction is ruled out.

No GO-CAM or module is needed for this PR. The local module inventory has a
diadenosine tetraphosphate turnover module and explicitly excludes the related
FHIT/Ap3A branch; FHIT itself contributes a single Ap3A hydrolysis step rather
than a multi-part biological module.
