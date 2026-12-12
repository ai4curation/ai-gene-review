# PLABA CLAMP curation notes

## Summary

CLAMP (A0A509AE98; PBANKA_0514200) is a reviewed, apicomplexan-specific P. berghei microneme protein characterized directly by Loubens et al. 2023. The endogenous DiCre/3xFlag study localizes CLAMP to sporozoite micronemes and the apical tip, finds TRAP in CLAMP-Flag immunoprecipitates, shows partial CLAMP/TRAP colocalization in micronemes by U-ExM, and shows that clamp-deleted haemolymph sporozoites shed little TRAP after stimulated microneme secretion.

The protein has no solved molecular function. The paper's own model is explicitly unresolved between TRAP trafficking, microneme secretion, and TRAP surface processing, so this review modifies the existing membrane row to the supported `GO:0033163 microneme membrane`, keeps the microneme row, and uses a regulatory cell-motility process term rather than assigning CLAMP directly to adhesin-mediated gliding.

## PANTHER and IBA

The cached Swiss-Prot CLAMP entry has no `DR   PANTHER` cross-reference, and `just fetch-gene PLABA CLAMP` reported no PANTHER family. Its lack of P. berghei IBA rows therefore reflects missing PANTHER coverage for this apicomplexan CLAMP family rather than only the P. berghei QuickGO export gap. A future PAINT request for CLAMP would first need a PANTHER family that covers the apicomplexan CLAMP orthologs before any microneme or motility assertion could be propagated.

## Manual GO decisions

- Modify `GO:0016020 membrane` from UniProtKB-SubCell to `GO:0033163 microneme membrane`. UniProt predicts four transmembrane helices and places CLAMP in a cytoplasmic vesicle / secretory vesicle / microneme compartment; the P. berghei Flag localization places it in micronemes, and the combined component and transmembrane evidence resolves the membrane as the microneme membrane.
- Accept `GO:0020009 microneme` from UniProtKB-SubCell. Loubens et al. directly localized CLAMP-Flag to puncta consistent with micronemes and observed partial colocalization of CLAMP and TRAP in a subset of micronemes.
- Add `GO:2000147 positive regulation of cell motility`. Conditional clamp deletion almost abolishes circular sporozoite gliding and strongly reduces TRAP shedding, supporting a regulatory motility process. `GO:0071980 cell surface adhesin-mediated gliding motility` is not added directly because CLAMP appears to act on TRAP handling upstream of the TRAP-bearing cell surface.
