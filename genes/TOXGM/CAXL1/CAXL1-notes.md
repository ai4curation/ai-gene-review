# TgCAXL1 evidence

## Protein identity

GT1 EPR58133.1 (TGGT1_319550) and ME49 A0A125YZ71 (TGME49_319550) match at all 343 of 343 amino acids, with no gaps. The reviewed ME49 sequence (UniProt entry version 36, sequence version 1) and GenBank EPR58133.1 have the same SHA-256 digest over the complete amino acid sequence, 1f9c802c00fdf5a54f7477fdc27b75fc080e126f0460c850f7b52abff084e221. The paper names the GT1 locus. [source: PMID:40043955 "In this work, we characterized the function of T. gondii Ca2+/proton exchanger-like protein 1 (TgCAXL1) (TgGT1_319550) in Ca2+ signaling, pH homeostasis and its modulation of TgSERCA Ca2+-pumping activity."]

[GT1 protein](https://www.ncbi.nlm.nih.gov/protein/EPR58133.1) · [ME49 protein](https://www.uniprot.org/uniprotkb/A0A125YZ71/entry)

## Localization and function

The localization measurements used endogenous C-terminal tags in a TATiΔKu80-derived line. The small and spaghetti-monster HA tags gave the same two locations. [source: PMID:40043955 "We endogenously tagged the C-terminus of the TgCAXL1 gene with a 3-copy hemagglutinin tag (3xHA)."] [source: PMID:40043955 "The signal was absent in the TatiΔku80 parental line supporting the correct tagging of TgCAXL1."] [source: PMID:40043955 "Immunofluorescence assays of the TgCAXL1-smHA clone using anti-HA antibody verified co-localization with the ER marker SERCA (αSERCA) in intracellular and extracellular parasites, as well as co-localization in intracellular parasites with GRASP55 (36) in the Golgi apparatus (Fig. 2C)."] [source: PMID:40043955 "In the pellet fraction of TgCAXL1-smHA parasites, we detected a band of the expected size (∼76 kDa), corresponding to TgCAXL1 (35 kDa) plus the smHA tag."]

Expressing the parasite protein rescued yeast GDT1 deficiency under calcium stress. This tests functional complementation. [source: PMID:40043955 "To study the function of TgCAXL1 we utilized the yeast mutant GDT1Δ."] [source: PMID:40043955 "Most interestingly, expression of the TgCAXL1 gene restored the retarded growth of the GDT1Δ mutant under high Ca2+ (Fig. 4C)."]

Direct ion measurements in bacterial cells establish the exchange mechanism for yeast Gdt1. Manganese transport by the parasite protein remains untested. [source: PMID:36963491 "Here, we demonstrate that H+ ions are transported in exchange for Ca2+ and Mn2+ cations by the Golgi-localized yeast Gdt1 protein."] [source: PMID:36963491 "We performed direct transport measurement across a biological membrane by expressing Gdt1p in Lactococcus lactis bacterial cells and by recording either the extracellular pH or the intracellular pH during the application of Ca2+, Mn2+ or H+ gradients."]

Calcium release from intracellular stores and recovery of cytosolic pH implicate TgCAXL1 in ion homeostasis. The assays leave the contributions of the two organelles and the native exchange stoichiometry open. [source: PMID:40043955 "In summary, the data on cytosolic Ca2+ fluctuations indicates that TgCAXL1 is important for release of Ca2+ from the ER and acidic stores, likely the Golgi apparatus."] [source: PMID:40043955 "Acid stress experiments with the ΔCAXL1 mutant demonstrated that TgCAXL1 guards the cytosolic pH of the T. gondii tachyzoite and it is part of the recovery mechanisms triggered after any cytosolic pH change."]

Resting cytosolic calcium was comparable in the RH parent and ΔCAXL1 mutant. [source: PMID:40043955 "The resting cytosolic Ca2+ concentration of the ΔCAXL1 mutant was ∼60 nM, no different from the resting Ca2+ of the parental cell line, RH (11, 13) (Fig. 5B, left bar graph)."]

## Annotation mappings

The two UniProt SubCell mappings agree with the tagged-protein imaging. [source: PMID:40043955 "Immunofluorescence assays of the TgCAXL1-smHA clone using anti-HA antibody verified co-localization with the ER marker SERCA (αSERCA) in intracellular and extracellular parasites, as well as co-localization in intracellular parasites with GRASP55 (36) in the Golgi apparatus (Fig. 2C)."]

```text
UniProtKB-SubCell:SL-0134 Golgi apparatus membrane > GO:Golgi membrane ; GO:0000139
UniProtKB-SubCell:SL-0097 Endoplasmic reticulum membrane > GO:endoplasmic reticulum membrane ; GO:0005789
```

[UniProtKB SubCell to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

InterPro and the PANTHER 19.0 TreeGrafter node both specify metal ion transport. Substrate specificity comes from experiments. [source: PMID:40043955 "Most interestingly, expression of the TgCAXL1 gene restored the retarded growth of the GDT1Δ mutant under high Ca2+ (Fig. 4C)."]

```text
InterPro:IPR001727 GDT1-like > GO:metal ion transmembrane transporter activity ; GO:0046873
PTHR12608:AN1	PTHR12608:SF1  GO:0046873;  	PTN004372732
```

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) · [TreeGrafter 19.0, 28 August 2026](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

QuickGO lists GO:0046873 as a part_of child of GO:0030001. The transport process follows from the transporter activity. [source: PMID:36963491 "Here, we demonstrate that H+ ions are transported in exchange for Ca2+ and Mn2+ cations by the Golgi-localized yeast Gdt1 protein."]

```text
GO:0046873 metal ion transmembrane transporter activity part_of GO:0030001 metal ion transport
```

[QuickGO children of metal ion transport](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0030001/children)

## Cytosolic pH recovery

Figure 7 reports similar resting pH in the RH and mutant lines. After acidification the mutant recovered more slowly, eventually reaching neutral pH. The result supports participation in pH recovery. [source: PMID:40043955 "TgCAXL1 functions in cytosolic pH regulation and recovery from acidic stress."] [source: PMID:40043955 "the ΔCAXL1 mutant displayed a significantly slower recovery rate"]

QuickGO exact-term queries for yeast Gdt1 (P38301) and human TMEM165 (Q9HC07) returned zero for each candidate. Queries without a gene filter returned 69,324 annotations for GO:0051453 and 46,253 for its ancestor GO:0006885, including A0A010QIH3 for both. GO:0030641 is obsolete and returned zero globally. The intracellular term matches the measured compartment. The two comparator results establish no precedent for this term. [QuickGO term](https://www.ebi.ac.uk/QuickGO/term/GO:0051453)
