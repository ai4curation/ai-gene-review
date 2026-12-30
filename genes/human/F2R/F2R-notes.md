# F2R (PAR1) — curation notes

Human F2R, UniProtKB:P25116. PAR-family batch of the RGD_PATHWAY_ONTOLOGY campaign, reviewed with
F2RL1, F2RL2 and F2RL3. 110 GOA rows. Research by hand.

## Core function

[source: file:human/F2R/F2R-uniprot.txt "FUNCTION: High affinity receptor that binds the activated thrombin, leading to calcium release from intracellular stores (PubMed:1672265, PubMed:8136362)."]

PAR1 is the prototype and the *high-affinity* thrombin receptor: it carries a hirudin-like sequence that
binds thrombin's exosite I, which is exactly what PAR4 lacks and why PAR4 needs far more thrombin. Thrombin
cleaves the exodomain, exposing a tethered agonist that acts on the receptor's own transmembrane core.

## The sign is right here, unlike the previous batch

`GO:0030194` **positive** regulation of blood coagulation (IBA + IDA) is accepted as core, and
`GO:0007596` blood coagulation is accepted rather than corrected. That is the mirror image of the
anticoagulants batch immediately before this one, where every gene carried an unsigned coagulation term
while *inhibiting* the process and three needed lateral correction. PAR1 drives coagulation, so nothing
needs correcting.

`GO:0030193` regulation of blood coagulation (unsigned, IDA) is `TOO_GENERAL`: `GO:0030194` is asserted
here and is a verified descendant. An unsigned regulation term leaves open the one question that matters
for a coagulation gene, and this campaign has repeatedly found that gap filled wrongly.

## Why the endosome rows are not incidental trafficking

`GO:0005769` early endosome and `GO:0005770` late endosome, both IDA, get a fuller reason than the usual
"detected there". Because a PAR is activated by cleavage, its agonist is part of the receptor and **cannot
dissociate** — so signalling cannot be stopped by releasing a ligand. The cell must internalise the
receptor and sort it to lysosomes for degradation, which terminates signalling irreversibly for that receptor molecule. My first draft added that resensitisation requires newly synthesised protein; that is the superseded half of the account. PMID:7961693 shows a preformed intracellular pool, which is "protected from activation by thrombin, but was translocated to the plasma membrane upon activation of cell surface thrombin receptors", and the authors call this "a novel trafficking mechanism for resensitizing the thrombin receptor as opposed to the internalization/recycling pathway". So degradative termination and the protected Golgi reserve are two halves of one mechanism, which is why the endosome rows are not incidental trafficking.
The endosomal localisation is therefore mechanistically necessary, not accidental. Non-core because the
receptor acts at the plasma membrane; these compartments are where it is switched off.

## The rodent similarity block

26 ISS rows plus their IEA twins, covering a neuronal/synaptic story (`GO:0007529` NMJ synaptic
specificity, `GO:0048167` synaptic plasticity, `GO:0099553` trans-synaptic endocannabinoid signalling,
`GO:0031594`, `GO:0045211`) and a renal one. All kept as non-core **without endorsement**: the donors are
rat and mouse F2r, and UniProt marks its whole astrocyte account — calcium release allowing glutamate
efflux through BEST1 onto postsynaptic GRIN2A — as "By similarity", so rodent work is the only basis for
any of it. I did not follow each row to its donor's evidence, and the reasons say so rather than implying a
check I did not make.

## The sign mirror that is not an error

`GO:0003105` negative regulation of glomerular filtration and `GO:1900134` negative regulation of renin
secretion sit on PAR1, while F2RL1 carries `GO:0003104` and `GO:1900135` — the exact **positive**
counterparts, both by similarity. That looks like a propagation error across paralogs. It is not: each
human gene inherits from *its own* orthologue (PAR1 from rat P26824 and mouse P30558; PAR2 from rat Q63645
and mouse P55086), and the opposing signs are already present and consistent in the rodent source
annotations. The two receptors genuinely have opposing renal effects. Checking the donors is what kept this
from becoming a false correction.

## Open question

PAR1 is the clearest case of biased agonism in the family and nothing in GOA records it. Thrombin cleaving
PAR1 is pro-inflammatory and permeability-increasing; activated protein C cleaving the *same* receptor,
presented by PROCR (reviewed in the previous batch), is cytoprotective and barrier-stabilising. Both are
`GO:0015057`-mediated events on this gene with opposite physiological consequences. Raised as a question.
