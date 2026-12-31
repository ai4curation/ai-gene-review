# Vha55 (V-type proton ATPase subunit B; VATB_DROME, P31409)

## Identity & Subfamily Placement
- **Gene / UniProt**: *Drosophila melanogaster* `Vha55` (`FBgn0005671`, `UniProtKB:P31409`, 490 aa, sequence version 1), the **single** V-ATPase V1 non-catalytic B-subunit gene in *Drosophila* [PMID:1625442; PMID:8940044].
- **PANTHER subfamily**: `PANTHER:PTHR43389:SF4` (`PTN009169437`, leaf `PTN000389738`), the ancestral backbone subfamily that includes invertebrate and fungal V1 B subunits alongside basal prokaryotic A1Ao/V-type B subunits [file:DROME/Vha55/Vha55-phylo.yaml; file:interpro/panther/PTHR43389/PTHR43389-review.yaml].
- **MOD description status**: FlyBase does not serve a hand-written `MOD_provided_gene_description` for `FBgn0005671` (`mod_description_deep_research` cleanly skipped `Vha55`).
- **Key sequence determinants**: Retains the invariant inter-subunit arginine finger `Arg380` (`PANTHER:PTHR43389#arg_finger`), the ancestral catalytic-cleft aromatic `Tyr351` (`PANTHER:PTHR43389#catalytic_cleft_aromatic`), and the non-catalytic `GLPHN` loop `His178`/`Asn179` (`PANTHER:PTHR43389#noncatalytic_loop`), and lacks the placental-mammalian `-DTAL` PDZ motif (`Thr490` at C-terminus) [file:interpro/panther/PTHR43389/PTHR43389-review.yaml].

## Dual Apical Plasma-Membrane & Endomembrane Roles
1. **Energized epithelial apical brush-border transport (`PMID:8940044`, `PMID:15855386`, `PMID:16735441`)**:
   - Because insects lack vertebrate `SF1`/`SF5` B1/B2 subfunctionalization, `Vha55` serves both ubiquitous endomembrane acidification and high-density apical plasma-membrane proton pumping in transporting epithelia (Malpighian tubules, midgut, rectum, antennal palps, and oviduct) [PMID:8940044].
   - In Malpighian tubule principal cells, `Vha55` localizes to the apical microvillar brush border (`GO:0005903`) as part of the plasma-membrane V-ATPase holoenzyme (`GO:0033181`), where cyclic-AMP/PKA signaling stimulates reversible V1 assembly onto Vo to generate the transepithelial proton gradient that drives secondary cation/H+ exchange and fluid secretion [PMID:15855386; PMID:16735441].
   - Null `vha55` alleles are larval lethal and abolish Malpighian tubule luminal acidification (giving a transparent tubule phenotype due to failure of uric acid precipitation) [PMID:8940044; PMID:16735441].
2. **Endolysosomal & vacuolar acidification (`PMID:16537648`, `PMID:16735441`)**:
   - `Vha55` functionally complements *S. cerevisiae* `vma2Δ` vacuolar acidification defects [PMID:16735441; quoted from the paper, not in our copy: it rescues a yeast vma2 null, implying functional conservation] and localizes to early endosomes (`GO:0005769`) in *Drosophila* S2 cells during endocytic cargo trafficking [PMID:16537648] as well as the cytosol (`GO:0005829`) during reversible V1 disassembly [PMID:15855386; PMID:25294944].

## Key Annotation Decisions
- **Core vs non-core**: Core V1 subunit (`GO:0000221`, `GO:0033180`, `GO:0033181`), ATP binding (`GO:0005524`), rotary proton-transporting ATPase contribution (`GO:0046961`), proton transmembrane transport (`GO:1902600`), vacuolar acidification (`GO:0007035`), plasma membrane (`GO:0005886`), brush border (`GO:0005903`), and early endosome (`GO:0005769`) are `ACCEPT`.
- **Contextual compartments**: `GO:0005829` (`cytosol`, `HDA`, `PMID:25294944`) and `GO:0048471` (`perinuclear region of cytoplasm`, `IDA`, `PMID:16735441`, overexpressed GFP-Vha55 pool prior to cAMP recruitment) are `KEEP_AS_NON_CORE`.
- **Broad InterPro metabolism mapping**: `GO:0046034` (`ATP metabolic process`, `IEA`, `InterPro:IPR004100`) is `MARK_AS_OVER_ANNOTATED` consistent with `PTHR43389-review.yaml`.
