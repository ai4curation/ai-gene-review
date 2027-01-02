# cct-7 notes

## Session 2026-10-08 (claude-code)

- Accession: UniProtKB:Q9TZS5 (T10B5.5), eta subunit of CCT/TRiC; same accession as modules/cct_chaperonin_folding.yaml.
- Deep research: `just deep-research-falcon worm cct-7 --fallback perplexity-lite` failed (falcon exit 137; perplexity provider not configured). No deep-research file was created; review is based on cached publications plus PubMed searches.
- Conserved mechanism: CCT is an ATP-dependent folding machine for actin and tubulin [source: PMID:16762366 "The eukaryotic cytosolic chaperonin CCT is an essential ATP-dependent protein folding machine whose action is required for folding the cytoskeletal proteins actin and tubulin"]; eight distinct subunits per ring [source: PMID:15704212 "stoichiometric array of eight different subunits, which are denoted Cct1p-Cct8p"].
- Nucleotide hierarchy: cct-7 is a low-ATP-affinity subunit (CCT3/6/7/8) [source: PMID:23041314 "However, CCT3, CCT6, CCT7, and CCT8 have very low ATP occupancy even at high ATP concentrations, and thus are classified as low-affinity subunits"]; ATP binding/hydrolysis annotations therefore KEEP_AS_NON_CORE and core MF is only contributes_to GO:0140662.
- Worm CCT in vivo: depletion causes actin aggregation and tubulin loss [source: PMID:25143409 "CCT depletion causes a reduction in the tubulin levels and disorganization of the microtubule network"]; other subunits give similar phenotypes to cct-5 [source: PMID:25143409 "Because RNAi knockdown of other CCT subunits resulted in similar phenotypes in terms of abnormal mC-ACT-5 localization"].
- TrEMBL only. Q9TZS5 (535 aa, T10B5.5a) is the full-length entry used by the module; Q86S29 (455 aa) is a shorter unreviewed product of the same gene. Q9TZS5 is correct.
- Somatic expression high in pharynx and tail [source: PMID:27892468 "Somatic expression pattern of cct-8 resembled other cct subunits (for example, cct-1, cct-2 and cct-7) showing a high expression in pharynx and tail"].
- Very little cct-7-specific worm data; review rests on conserved complex biology.

- Consistency: reviews modelled on genes/worm/cct-1 and genes/worm/cct-8 (GO:0140662 accepted as best available MF; contributes_to in core_functions).
