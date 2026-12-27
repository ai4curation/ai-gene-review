# CHLSN (C7orf50, cholesin)

## Two cellular pools

Hu et al. identify the intestinally secreted ligand and its receptor GPR146 (PMID:38503280). Their receptor screen used human MCF7 cells. Downstream signaling experiments used mouse primary hepatocytes. The study supports an endocrine signal from intestine to liver; species and assay matter when interpreting the individual steps. Human production GO-CAM 665912ed00000552 represents the extracellular hormone at activity 665912ed00000553 and its receptor at 665912ed00000562. The former is enabled by Q9BRJ6 and contributes to negative regulation of cholesterol biosynthesis. The remaining activities are GNAI1, PRKACA, MAPK1 and SREBF2. Binding the receptor and suppressing PKA/SREBP2 downstream are compatible: the sign of the eventual cholesterol response does not establish inhibition of every intervening activity.

Sun et al. (PMID:42139339) distinguish an intracellular role in human cells. Figure 1 places C7orf50 in the granular component of the nucleolus. Figure 2 shows rRNA pull-down and a requirement for an intact RNA-binding surface to rescue ribosome biogenesis. Figure 3 connects NOP53 stability to restraint of autophagy. Under nutrient deprivation, NAA10 acetylates the C7orf50 nucleolar localization sequence and C7orf50 redistributes to the nucleoplasm. These data do not show that circulating hormone enters the nucleolus. The nucleolar module describes the nutrient-dependent switch; the production GO-CAM already represents the endocrine pathway.

## What the earlier screens measured

Castello et al. recovered polyadenylated RNA-associated proteins from UV-crosslinked HeLa cells (PMID:22658674). Table S1, worksheet “HeLa mRNA interactome.txt”, Excel row 533 lists ENSG00000146540 / C7orf50 as “mRNA-interactome”, identified in the crosslinked sample and not identified in the control. The worksheet is in the published supplementary workbook 1-s2.0-S0092867412005764-mmc1.xls. The crosslink identifies an RNA-binding protein in a poly(A)-selected fraction. It does not identify the ligand as an mRNA. The later rRNA pull-down and rescue provide independent evidence for an rRNA-binding function.

The interaction screens (PMID:25416956, PMID:32296183 and PMID:32814053) record binary edges to THAP1, WFS1, GRN and HTT. The two THAP1 reports are separate source rows. None assigns the mechanistic role GPR146 plays in hormonal signaling to these four partners.

## PAINT, comparison and coverage

PANTHER 19.0 assigns all 45 release-tree leaves (42 organisms) to PTHR22306:SF2. Human CHLSN is its sole human member. The 2026-08-28 release IBD GAF contains no assertion on any of the 89 tree nodes. There are no human IBA rows. The released alignment maps human K120/R156 to columns 178/214 (one-based). Thirty-seven leaves carry K/R and six carry K/K. Yeast Rbp95 binds rRNA despite its K/K pair. Human K71/K72/K76 map to columns 128/129/133; 23 of 45 retain all three lysines. These counts cannot establish an endocrine role or the timing of acetylation outside the tested systems. The full human and mouse sequences share all five residues in these columns.

Exact-term QuickGO checks on human CHLSN, mouse Chlsn and yeast Rbp95 found none of the surveyed rRNA-binding, ribosome-biogenesis, granular-component, nucleoplasm, autophagy-regulation or GPCR-signaling rows. Yeast Rbp95 does carry nucleolus. The same queries recovered rRNA binding and ribosome biogenesis for NPM1, granular component for NPM1, nucleoplasm for NCL, negative regulation of autophagy for AKT1 and GPCR signaling for AGTR1. Human CHLSN has a production GO-CAM for the endocrine process only. The intracellular assignments use direct human experiments rather than transfer from the yeast homolog. Literature research was performed manually after the Falcon provider failed.

As a ligand-side comparison, the exact human GO:0007186 query returned two involved_in TAS rows for GCG (P01275) and none for GIP (P09681). Glucagon therefore provides a precedent for a ligand participating in this process. The CHLSN proposal itself rests on the cholesin–GPR146 experiments and the human GO-CAM.

## RNA targets, NOP53 turnover and the extracellular pool

The rRNA pull-down and double-mutant rescue identify a ligand class and a requirement for the binding surface. The assays leave the endogenous contact sites on mature or precursor rRNA unresolved. Figure 3K–L measures NOP53 protein turnover upon C7orf50 depletion. In Figure 3M–N, NOP53 rescues the downstream autophagy phenotype. [Sun et al., Figures 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13178565/)

Exact-term QuickGO searches for GO:0050821 returned two human ZNF207 IMP rows (PMID:24462186 and PMID:24462187) and no rows for human CHLSN (Q9BRJ6), mouse Chlsn (Q9CXL3) or yeast Rbp95 (P25617). ZNF207 provides a comparison at the same mechanistic level because it binds and stabilizes its partner BUB3. The CHLSN proposal rests on its own NOP53 turnover assays. [BuGZ/BUB3 study](https://pubmed.ncbi.nlm.nih.gov/24462187/)

Hu et al. examined exosomes released into the culture medium of human HCT116 cells. The Results for Figure S2H report: “Immunoblot (IB) analysis of the released exosomes confirmed that Cholesin is indeed enriched within exosomes (Figure S2H).” The human plasma measurements in Figure 3 establish circulation without resolving the carrier of every circulating molecule. On 2026-12-24 the QuickGO term record returned isObsolete=true for GO:0005615 and omitted replacedBy. Its comment identifies GO:0005576 as the equivalent concept. [QuickGO API response](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005615) GO:0070062 is an active descendant for the experimentally resolved vesicle pool. [Hu et al., Figure S2H](https://www.sciencedirect.com/science/article/pii/S0092867424002265#mmc1) · [QuickGO term record](https://www.ebi.ac.uk/QuickGO/term/GO:0005615)

The extracellular EXP and IEA share GO:0005576. The experiment resolves an exosome fraction, whereas SL-0243 supplies only secretion. The same-term validator flags this difference in evidence scope, so the review remains DRAFT.
