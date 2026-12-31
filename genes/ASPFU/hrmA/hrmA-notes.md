# ASPFU hrmA

## 2026-12-05

`hrmA` / AFUA_5G14900 / Q4WW97 is the final *A. fumigatus* gene from the
current FungiDB first batch on `projects/EUKARYOTIC_PATHOGENS.md`.
`just fetch-gene ASPFU hrmA --no-fetch-titles` reported no UniProt PANTHER
family, so this is a family-coverage or classification gap rather than missed
IBA propagation.

Provider-backed deep research was unavailable in this worker; I recorded the
primary-literature synthesis in `hrmA-deep-research-manual.md`.

The two existing GOA rows are both `GO:0005634 nucleus`: an experimental
UniProtKB row from Kowalski et al. 2019 and the derived UniProtKB-SubCell IEA.
Both should be accepted because HrmA-GFP enriched at the DAPI-stained nuclear
region, while mutation of the predicted NLS abolished nuclear enrichment and
HAC induction [source: PMID:31548684 "Confocal imaging reveals GFP signal enriched in the same location as the nuclear DAPI stain for the WT allele but a lack of this enrichment for the NLS mutant (Fig. 4g, h). Without localization to the nucleus or nuclear region, HrmA is unable to facilitate HAC induction as shown by the cluster gene cgnA (Afu5g14910) (Fig. 4i)."].

The only proposed new GO row is the process term `GO:0010628 positive
regulation of gene expression`. HrmA overexpression increased HAC transcripts
in trans, deleting `hrmA` from EVOL20 decreased three HAC transcripts, and the
NLS mutant failed to induce `cgnA`, so the expression effect is positive.
These data support a nuclear role in positive HAC-cluster expression, but not
a transcription-specific process term or a direct molecular function term such
as DNA binding, RNA binding, or transcription regulator activity: the paper
measured steady-state RNA abundance rather than transcription rate, and notes
that the RRM-like phenylalanines are required for H-MORPH despite nuclear
localization and that "Further studies are needed to determine the molecular
function of hrmA in fungi." [PMID:31548684]. I recorded the direct HrmA
molecular activity as a `BIOLOGY` / `MF_DARK` knowledge gap.

Do not add cell-surface, cell-wall, biofilm, inflammatory-response, or
virulence process terms to HrmA. The HAC and `cgnA` phenotypes show the
downstream consequences of the HrmA-driven H-MORPH program, but HrmA itself is
a nuclear upstream regulator rather than a structural surface or matrix
component.
