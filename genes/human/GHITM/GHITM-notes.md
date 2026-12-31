# GHITM (TMBIM5/MICS1) review notes

## Source status

- Reviewed UniProt Q9H3K2 and all 42 rows seeded from the human GOA file.
- Attempted `just deep-research human GHITM --provider perplexity` on 2026-12-29. The provider wrapper could not authenticate because `PERPLEXITY_API_KEY` is not set in this environment (the other provider credentials are also absent). No `GHITM-deep-research-perplexity.md` file was produced. These notes therefore use the cached primary literature, UniProt, GO/QuickGO, and the PANTHER 19.0/PAINT extract generated with `just phylo human GHITM`; `just paint-losses human GHITM` reports no IRD or IKR on the GHITM lineage.
- GHITM is the HGNC symbol; TMBIM5, MICS1 and DERP2 are aliases. The older names in the literature refer to the same Q9H3K2 protein.

## Identity and localization

GHITM/TMBIM5 is a multi-pass mitochondrial inner-membrane protein and the only predominantly mitochondrial member of the mammalian TMBIM family. Oka et al. identified human MICS1 as an inner-membrane protein with a cleaved presequence and multiple transmembrane segments [PMID:18417609 "MICS1 is an inner membrane protein with a cleavable presequence and multiple transmembrane segments and belongs to the Bi-1 super family."]. That study established the core cell-biological phenotype: [PMID:18417609 "MICS1 down-regulation causes mitochondrial fragmentation and cristae disorganization and stimulates the release of proapoptotic proteins."]

The 2015 family study also reports mitochondrial localization for TMBIM5, but its tagged-construct experiments produced an ER-associated pool as well; processing of the N-terminal mitochondrial targeting sequence and tag placement affected the distribution [PMID:25764978 "TMBIM1-3 and TMBIM4-6 represent two phylogenetically distinct groups that are localized in the Golgi apparatus (TMBIM1-3), endoplasmic reticulum (TMBIM4-6) or mitochondria (TMBIM5)"]. This is a useful caveat on the ER rows, not evidence that the physiological enzyme is ER-resident. UniProt's curated location is `Mitochondrion inner membrane`, and the later functional studies use mitochondrial inner-membrane preparations [file:human/GHITM/GHITM-uniprot.txt "CC   -!- SUBCELLULAR LOCATION: Mitochondrion inner membrane"].

## Molecular function: mitochondrial Ca2+/H+ exchange

Two 2022 studies independently establish that GHITM is the mammalian mitochondrial Ca2+/H+ exchanger (CHE):

- Austin et al. show loss of Na+-independent mitochondrial Ca2+ release in TMBIM5 knockouts, rescue by re-expression, loss of release in the D325R pH-sensing-site mutant, and pH-dependent Ca2+ transport by recombinant TMBIM5 in proteoliposomes [PMID:36321428 "Taken together, we demonstrate that TMBIM5, but not LETM1, is the long-sought mitochondrial CHE, involved in setting and regulating the mitochondrial proton-gradient."].
- Patron et al. independently identify TMBIM5 as an inner-membrane Ca2+/H+ exchanger and show that GHITM loss causes mitochondrial Ca2+ accumulation and matrix alkalinization [PMID:35912435 "We identify TMBIM5 (previously also known as GHITM or MICS1) as a Ca2+ /H+ exchanger in the mitochondrial inner membrane, which binds to and inhibits the m-AAA protease."].

The core molecular function is therefore `GO:0015369 calcium:proton antiporter activity`, with `GO:0099093 calcium export from the mitochondrion` as the directional biological process. Broad `calcium ion transport` and `mitochondrial calcium ion transmembrane transport` rows are refined to calcium export. The family IBA for `GO:0005262 calcium channel activity` is not retained: channel-mediated facilitated diffusion and proton-coupled antiport are different mechanisms. The PANTHER root node combines distant TMBIM paralogs and the bacterial YetJ seed, whereas the human protein has direct antiport evidence [file:human/GHITM/GHITM-phylo.yaml "GO:0005262 (calcium channel activity): PAINT node PTN000590990 is the family root, a speciation node at LUCA, with 668 leaves in 118 species and 42 subfamilies."]

## Potassium exchange is not established as an intrinsic GHITM activity

TMBIM5 knockout mitochondria have reduced potassium-acetate-induced swelling, a measure of K+/H+ exchange (KHE), and the D325R mutant separates this phenotype from Ca2+ release [PMID:36321428 "Thus, TMBIM5KO led to swollen mitochondria and lower KHE activity, perhaps by reducing LETM1 levels and/or function, or by disrupting the osmotic balance through the overload of another ion."]. The same paper reports that D325R does not reduce swelling and suggests that LETM1 activity, rather than GHITM Ca2+ transport, accounts for the KHE change [PMID:36321428 "By contrast, TMBIM5D325R did not decrease the amplitude of KOAc‐dependent swelling (Appendix Fig S4) suggesting that protein interaction rather than changes in mitochondrial Ca2+ or pH affect LETM1 activity."]. This does not show that purified GHITM itself exchanges K+ for H+. The K+/H+ antiporter MF row and the ortholog-transferred mitochondrial potassium-transport process row are therefore marked over-annotated. UniProt currently states that GHITM "Also functions as an electroneutral mitochondrial proton/potassium exchanger (PubMed:36321428)"; that stronger reading is not adopted here.

## AFG3L2 inhibition and proteostasis

Patron et al. identify GHITM as an AFG3L2-interacting protein and show that it inhibits the m-AAA protease. Loss of GHITM activates AFG3L2-dependent turnover of inner-membrane and matrix proteins, including respiratory complex I subunits [PMID:35912435 "TMBIM5 ensures cell survival and respiration, allowing Ca2+ efflux from mitochondria and limiting mitochondrial hyperpolarization."]. The AFG3L2 IPI row is therefore refined from generic `protein binding` to `GO:0008191 metalloendopeptidase inhibitor activity`. This regulatory activity is separate from, but functionally linked to, Ca2+/H+ exchange.

## Morphology, respiration and apoptosis

Loss of GHITM causes fragmented mitochondria, abnormal cristae, reduced membrane potential, lower respiration and reduced mitochondrial ATP production [PMID:32977469 "In these cells, mitochondria were more fragmented with a vacuolar cristae structure."]. An independent knockout study likewise reports swollen mitochondria and altered cristae [PMID:36321428 "Electron micrographs showed TMBIM5KO mitochondria with swollen sections and altered cristae structures, cristae being also affected in the incomplete TMBIM5KO2 (Fig 2D, arrows)."]. Later work connects these phenotypes to complex I abundance and AFG3L2-mediated proteolysis rather than to a direct role in electron transport. The `inner mitochondrial membrane organization` rows are accepted, while the positive-regulation-of-ATP-synthesis row is retained as a non-core downstream consequence.

The original MICS1 study found that overexpression partially inhibited cytochrome c release during apoptosis and that GHITM could be cross-linked to cytochrome c [PMID:18417609 "MICS1 overproduction induces mitochondrial aggregation and partially inhibits cytochrome c release during apoptosis, regardless of the occurrence of Bax targeting."]. This supports the negative-regulation row, but the effect is apoptosis-context-specific and is not the core activity. A later HAP1 study did not detect a major GHITM-dependent change in cytochrome c release, reinforcing the decision to keep this as non-core [PMID:32977469 "analyzed cytochrome c release in response to staurosporine but did not detect major increases in the cytosolic levels of cytochrome c (Figure 6C)."].

## Other localizations

The root `mitochondrion` rows are supported by direct HPA and high-confidence mitochondrial-proteome evidence. The generic `mitochondrial membrane` row is consistent with the more specific inner-membrane localization but adds little mechanistic information and is non-core. The single urinary-exosome HDA detection does not establish an exosome-resident pool for a mitochondrial inner-membrane protein and is marked over-annotated [PMID:19056867 "Here, we used LC-MS/MS to profile the proteome of human urinary exosomes."].

## Remaining questions

1. Does GHITM have any intrinsic K+/H+ exchange activity, or is the KHE phenotype entirely mediated through LETM1 abundance/function and osmotic balance?
2. What is the structural basis of AFG3L2 inhibition, and how does the mitochondrial proton gradient switch GHITM from an inhibitor to an AFG3L2 substrate?
3. Which cellular contexts produce a stable, physiologically relevant ER-associated GHITM pool rather than a tagged-precursor artifact?

The corresponding experiments are side-by-side Ca2+/H+ and K+/H+ transport assays with purified GHITM (with and without LETM1), structure-guided AFG3L2-binding mutants tested in protease and respiratory assays, and endogenous tagging/localization after controlled manipulation of mitochondrial targeting-sequence cleavage.