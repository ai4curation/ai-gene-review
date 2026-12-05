# CANAL HSP90 notes

## Scope

- Reviewed `P46598` / `HSP90_CANAL`, the canonical cytosolic Hsp90 in *Candida albicans* SC5314.
- Hsp90 is a potential antifungal stress-response target rather than an ergosterol or cell-wall enzyme: its ATPase chaperone cycle stabilizes signaling clients that let cells survive azole and echinocandin stress.
- The `PTHR11528` PAINT file places conserved ATP binding, ATP hydrolysis, and protein folding at the Hsp90 family root and places cytosol, plasma membrane, protein-containing complex, perinuclear region, heat response, and protein stabilization on a eukaryotic cytosolic Hsp90 node. P46598 belongs to this node, but the perinuclear location is not directly supported for *C. albicans*.

## Primary evidence

- Swoboda et al. cloned the single *C. albicans* `HSP90` locus and found that the mRNA is heat-shock inducible; repeated disruption attempts also supported essentiality [PMID:7591093].
- Panaretou et al. expressed *C. albicans* Hsp90 in *S. cerevisiae* and showed it can supply Hsp90 function there, including artificial mammalian steroid-receptor activation; the complementation supports conserved chaperone function, but not an endogenous *Candida* nuclear-receptor pathway [PMID:10627043].
- Burt et al. recovered Hsp90 from the cell surface and cytoplasm using an anti-Hsp90 antibody; Urban et al. and later membrane/EV proteomic studies give additional support for peripheral extracellular or membrane-associated pools, but most are abstract-only in the local cache [PMID:12661902; PMID:12782322; PMID:16534748; PMID:19824013; PMID:31412284].
- Cowen and Lindquist established that Hsp90 potentiates the evolution of azole resistance in fungi, and Cowen et al. then showed that partial genetic compromise of *C. albicans* `HSP90` enhances azole efficacy in a murine disseminated-candidiasis model [PMID:16195452; PMID:19196973].
- Shapiro et al. showed that lowering Hsp90 function releases Ras1-PKA-dependent yeast-to-filament morphogenesis; Shapiro et al. 2012 extended the pathway to Pho85/Pcl1/Hms1. These phenotypes justify the negative regulation of filamentous growth term and make the positive filamentation rows sign errors [PMID:19327993; PMID:22365851].
- Singh et al. identified calcineurin as an Hsp90 client in *C. albicans*: Hsp90 and Cna1 co-immunoprecipitate reciprocally, Hsp90 inhibition blocks calcineurin activation, and Hsp90 depletion lowers Cna1 abundance. This explains Hsp90-dependent echinocandin tolerance [PMID:19649312].
- Senn et al. identified Cdc28 as another *C. albicans* Hsp90 client whose abundance drops after Hsp90 depletion, linking the chaperone to cell-cycle progression and the abnormal filamentation seen after Hsp90 inhibition [PMID:22090345].
- Dai et al. found that genetic or pharmacological Hsp90 compromise reduces stress-induced apoptosis, which supports positive rather than generic regulation of apoptotic process [PMID:23028789].
- The `PMID:22365851` xenobiotic-response row could not be checked from the local abstract-only cache: Shapiro et al. used pharmacological Hsp90 inhibition, but the abstract establishes only a filamentation response to Hsp90 compromise and does not name a xenobiotic.
- Zhang et al. found that at host CO2 concentrations, Ptc2 forms condensates that recruit and dephosphorylate Hsp90 at S376, reducing Cna1 abundance and increasing caspofungin susceptibility; in vivo passage with caspofungin could evolve a CO2-dependent resistant phenotype without coding changes in `FKS1`, `PTC2`, or `HSP90` [PMID:39908105].
- The `GO:0140453` protein aggregate center row is an Ensembl Compara transfer from the *S. pombe* cytosolic Hsp90 ortholog SPAC926.04c. This review left the row undecided because the transfer is plausible, but the *C. albicans* papers checked locally do not directly test a protein-aggregate-center pool.

## Curation decisions

- Accepted the conserved cytosolic ATP-dependent protein-folding chaperone, ATP hydrolysis, and `protein stabilization` rows, while keeping ATP binding as a non-core cofactor feature of that chaperone cycle.
- Kept supported `cellular response to xenobiotic stimulus` rows as non-core: the phenotype is central to Hsp90's drug-target appeal, but it is mediated by chaperone-dependent client signaling.
- Kept surface, plasma-membrane, membrane, mitochondrial, and extracellular-vesicle locations as non-core where the local evidence supports only peripheral or stress-conditioned pools.
- Treated all `cytoplasm` rows as too general because this is a eukaryotic review with a better `cytosol` location.
- Modified generic positive filamentation rows to `GO:1900429`, which HSP90 already carries for the same population-level Hsp90-compromise filamentation phenotype, and the generic apoptosis row to `GO:0043065`.
- Removed `GO:0030518` because the cited paper used *Candida* Hsp90 in a heterologous *S. cerevisiae* steroid-receptor assay.
- Marked the perinuclear electronic location as over-annotated and left the protein-aggregate-center transfer undecided for *C. albicans*.
