# PKD2 notes

Automated deep research could not be generated for this review because the configured provider was unavailable, so this note records manual curation context only.

PKD2 encodes polycystin-2/TRPP2, a multi-pass nonselective cation channel that can form homotetramers and PKD1-containing heterotetrameric polycystin channels; this supports the ion-conductance, ion-transport, calcium-release, polycystin-complex, cation-channel-complex, tetramerization, and specific cytoskeletal/actinin/ATPase/phosphoprotein/transmembrane-transporter/HLH-domain-binding rows kept in this review. UniProt summarizes direct human and mammalian evidence for K(+), Na(+), and Ca(2+) conductance, ciliary and endoplasmic-reticulum membrane localization, and PKD1/PKD2 complex assembly.

The strongest molecular core is cation-channel activity in a membrane channel complex. The ER, plasma-membrane, ciliary, cytoplasmic, Golgi, vesicle, exosome, migrasome, basal-body, spindle, basal-cortex, lamellipodium, and cell-cell-junction rows capture documented PKD2 membrane localization or trafficking contexts rather than separate molecular activities. Kidney, liver, vascular, left-right, generic signaling, gene-expression, cell-cycle, reactive-oxygen-species, cAMP, calcium-response, nitric-oxide, extracellular-region, and mitotic-centrosome rows mostly reflect mouse loss-of-function or expression-pattern phenotypes, high-throughput localization, or downstream cellular responses rather than additional direct PKD2 molecular mechanisms.

Several rows are bare `GO:0005515 protein binding` annotations from interaction papers. These should all be removed under the project-wide protein-binding policy rather than curated one by one, while more specific interaction terms such as homomerization, heterotetramerization, actinin binding, ATPase binding, and phosphoprotein binding can be judged on their own evidence.

PKD2 has reported roles in mechanical or physical stimuli through ciliary and PKD1-containing channel complexes, but those inputs remain context-specific rather than the central annotation theme. The human endothelial knockdown supports refining the experimental shear-response row to vascular endothelial cell response to fluid shear stress. The hydrostatic- and osmotic-pressure rows retain a non-core role for actin-dependent regulation of PC2 in placental apical membranes. [Endothelial shear, PMID:19265036](https://pubmed.ncbi.nlm.nih.gov/19265036/) · [Placental pressure responses, PMID:16025301](https://pubmed.ncbi.nlm.nih.gov/16025301/)

## Endothelial flow responses in human cells and mouse arteries

AbouAlaiwi et al. knocked down PKD2 in cultured human umbilical vein
endothelial cells. Figure 4d reports reduced calcium and nitric oxide responses to shear
with human PKD2 siRNA2 or siRNA3. The corresponding mouse embryonic aortic endothelial
cell experiment used Pkd2 siRNA1 or siRNA4 (Figure 2e). These whole-cell readouts establish
a role in the response to flow and leave the physical gating mechanism open.
[Human knockdown, PMID:19265036](https://pmc.ncbi.nlm.nih.gov/articles/PMC3085025/)

MacKay et al. tested the vessel response in mouse mesenteric arteries.
Endothelial Pkd2 deletion attenuated the eNOS phosphorylation and dilation
evoked by flow, while dilation to acetylcholine was preserved. A subsequent
study found that PC-1 and PC-2 depended on each other for clustering at the
cell surface. Endothelial deletion of either or both produced a similar
deficit in flow-mediated dilation. These experiments supply the mouse
mechanism in the module. [Pkd2 knockout, PMID:32364494](https://pmc.ncbi.nlm.nih.gov/articles/PMC7228764/) · [Polycystin complex, PMID:35229718](https://pmc.ncbi.nlm.nih.gov/articles/PMC8933003/) · [Endothelial flow module](../../../modules/polycystin_endothelial_flow_vasodilation.yaml)

## Calcium source during endothelial shear and epithelial stimulation

In human umbilical vein endothelial cells, PKD2 knockdown reduced both shear responses (Figure 4d). [source: PMID:19265036 "Their calcium and NO responses were statistically repressed, compared to corresponding calcium and NO in control groups."]

Figure 6 examined wild-type endothelial cells. The authors do not identify their species for this assay. Chelating extracellular calcium abolished both signals, and inhibiting eNOS preserved the calcium signal while suppressing NO production. Figure 7d separately shows an ATP response in Pkd2-null mouse cells even with EGTA. The contribution of intracellular calcium stores to the human shear response remains open. [source: PMID:19265036 "As expected, L-NAME inhibited NO production but not calcium signaling in response to fluid flow."]

Koulen et al. separately found that full-length PKD2 augmented the calcium transient in porcine LLC-PK1 epithelial cells. Its persistence in calcium-free medium identifies a store-release process. [source: PMID:11854751 "The increased duration and amplitude of transients persisted in the absence of extracellular calcium, suggesting that the increase in cytosolic calcium results from release of intracellular stores (Fig. 4c,d)."]

## Voltage gating and potassium rectification in cilia

Kleene and Kleene recorded a depolarization-sensitive, potassium-conducting channel in mouse mIMCD-3 cilia and lost its current after knocking out TRPP2. The relative permeabilities (K:Ca:Na = 1:0.55:0.14) identify K+ as the preferred ion. They do not quantify outward versus inward K+ current at matched driving forces. A follow-up found that loss of TRPM3 also abolished the channel despite preserved ciliary TRPP2. Both human transfers share this mouse donor. [Mouse TRPP2 knockout, PMID:27760766](https://pubmed.ncbi.nlm.nih.gov/27760766/) · [TRPM3 dependence, PMID:30883612](https://doi.org/10.1371/journal.pone.0214053)

Liu et al. observed outward rectification in HEK-293 cilia expressing C-terminally tagged human PKD2. Figure 7 supplement 2 used a NaCl-containing patch electrode. Supplement 3 separately measured K+ and Na+ permeability under bi-ionic conditions. The evidence supports GO:0005249 for human PKD2. A potassium current–voltage relation at matched driving forces in the human preparation would resolve the narrower GO:0015271 claim. [Human PKD2-GFP recordings, PMID:29443690](https://doi.org/10.7554/eLife.33183)
