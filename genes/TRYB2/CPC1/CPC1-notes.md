# CPC1 notes

- `just fetch-gene TRYB2 CPC1` seeded 10 existing GO annotations for Q586F4. `just fetch-gene-pmids TRYB2 CPC1` confirmed the GOA-cited and extra PMIDs were cached. The configured deep-research providers were unavailable in this runtime: Falcon/Edison was not installed, the Perplexity fallback was unavailable, and `claude_code` was not logged in.

- CPC1 has no PANTHER `DR` line in the UniProt record, so the absence of IBA is a PANTHER classification gap rather than a terminal PAINT export gap.

- Li et al. 2008 discovered TbCPC1 and TbCPC2 as two kinetoplastid-specific AUK1-associated proteins and argued that AUK1-CPC1-CPC2 is the trypanosome CPC [PMID:18545648, "This finding identifies the TbAUK1-TbCPC1-TbCPC2 complex as the trypanosome CPC with TbCPC1 and TbCPC2 bearing no structural similarity to INCENP, Borealin/Dasra-B or Survivin of other eukaryotes."]. The paper supports the CPC, nucleus, spindle, spindle assembly, chromosome segregation, and cytokinesis rows.

- The 2008 statement that CPC1 has no structural similarity to INCENP is superseded for CPC1 by Hu et al. mapping a divergent C-terminal IN-box that is required for AUK1 binding [PMID:24224936, "We also identified a highly divergent IN-box motif in the C-terminus of TbCPC1, and deletion of this putative IN-box motif disrupted the interaction of TbCPC1 with TbAUK1."] and by later INCENP^CPC1 nomenclature based on that IN-box [PMID:38564240, "CPC1 was later found to be a divergent INCENP homolog (hereafter referred to as INCENPCPC1) based on the presence of a conserved C-terminal IN-box (Hu et al., 2014)."].

- The bare `GO:0005515` protein-binding row is the generic row from the AUK1-CPC1 interaction. AUK1-CPC1 binding is real, but the important molecular function is CPC1 adaptor/scaffold activity: it binds AUK1 and CPC2 through separable interaction regions and is required to localize AUK1 and CPC2 [PMID:24224936, "disruption of the interaction impairs the localization of TbAUK1 and TbCPC2 but not TbCPC1"].

- The TrypTag nucleus and spindle rows agree with the directed CPC literature. The 2017 nuclear-proteome PMID describes the purified-nuclei mass-spectrometry screen but its supplementary per-protein hit is not exposed in the cached text; the row is still biologically correct because endogenous CPC1-3HA is directly localized to the G2 nucleus and central spindle in PMID:18545648.

- Ballmer and Akiyoshi extended the trypanosome CPC from the original AUK1-CPC1-CPC2 complex to a pentameric Aurora B/INCENP-CPC1/CPC2/KIN-A/KIN-B complex and showed that the CPC1/INCENP and AUK1 subunits depend on KIN-A and KIN-B for both kinetochore and central-spindle localization [PMID:38564240, "Finally, YFP-Aurora BAUK1 and INCENPCPC1-YFP are crucially dependent on KIN-A and KIN-B for localizing both to kinetochores from S phase until metaphase and to the central spindle in anaphase."].
