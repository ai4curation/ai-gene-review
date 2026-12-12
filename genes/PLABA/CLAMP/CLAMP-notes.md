# PLABA CLAMP curation notes

## Summary

CLAMP (A0A509AE98; PBANKA_0514200) is a reviewed, apicomplexan-specific P. berghei microneme protein characterized directly by Loubens et al. 2023. The endogenous DiCre/3xFlag study localizes CLAMP to sporozoite micronemes and the apical tip, finds TRAP in CLAMP-Flag immunoprecipitates, shows partial CLAMP/TRAP colocalization in micronemes by U-ExM, and shows that clamp-deleted haemolymph sporozoites shed little TRAP after stimulated microneme secretion.

The protein has no solved molecular function. The paper's own model is explicitly unresolved between TRAP trafficking, microneme secretion, and TRAP surface processing, so this review keeps the existing membrane and microneme cellular-component rows and records the TRAP/gliding role in `description`, `core_functions`, and a molecular-function knowledge gap rather than adding a new GO molecular-function or biological-process row.

## PANTHER and IBA

The cached Swiss-Prot CLAMP entry has no `DR   PANTHER` cross-reference, and `just fetch-gene PLABA CLAMP` reported no PANTHER family. Its lack of P. berghei IBA rows therefore reflects missing PANTHER coverage for this apicomplexan CLAMP family rather than only the P. berghei QuickGO export gap. A future PAINT request for CLAMP would first need a PANTHER family that covers the apicomplexan CLAMP orthologs before any microneme or motility assertion could be propagated.

## Manual GO decisions

- Accept `GO:0016020 membrane` from UniProtKB-SubCell. UniProt predicts four transmembrane helices and describes CLAMP as a multi-pass membrane protein; the P. berghei Flag localization places it in micronemes, but GO does not have a microneme membrane term.
- Accept `GO:0020009 microneme` from UniProtKB-SubCell. Loubens et al. directly localized CLAMP-Flag to puncta consistent with micronemes and observed partial colocalization of CLAMP and TRAP in a subset of micronemes.
- Do not add `GO:0071980 cell surface adhesin-mediated gliding motility`. CLAMP is clearly required for TRAP shedding and gliding, but its direct molecular role is not resolved, and the evidence is compatible with a trafficking, exocytosis or surface-cleavage regulator upstream of the TRAP-bearing cell surface.
