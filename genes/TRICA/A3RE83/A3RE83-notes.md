# Curation Notes for *Tribolium castaneum* `avpl` (`UniProtKB:A3RE83`)

## Gene & Family Overview
- **Organism**: *Tribolium castaneum* (Red flour beetle, `NCBITaxon:7070`)
- **UniProtKB**: `A3RE83` (146 aa, sequence version 1; gene symbol `avpl`, encoding the prepro-inotocin / arginine vasopressin-like peptide precursor)
- **PANTHER 19.0**: `PANTHER:PTHR11681` (`NEUROPHYSIN`), subfamily `PANTHER:PTHR11681:SF5` (`ISOTOCIN`), tree leaf `PTN002617881` under `Protostomia` (`PTN002617879`) -> `Hexapoda-Crustacea` (`PTN002617880`).

## Precursor Architecture & Conserved Residue Sites
- **Signal peptide (`1..20`)**: `MSTIITSIIL LVLSESLVSG`.
- **Mature inotocin nonapeptide (`21..29`)**: `CLITNCPRG` (C-terminally alpha-amidated `CLITNCPRG-NH2` in the mature active monomer):
  - Intramolecular disulfide ring between `Cys21` and `Cys26` (`PANTHER:PTHR11681#nonapeptide_disulfide_ring`, aligned to human `OXT` `P01178` `Cys20` and `Cys25`).
  - Position-8 basic residue `Arg28` (`SUBSTITUTED` relative to neutral `Leu27` of `P01178`), shared with vertebrate vasopressin/vasotocin.
  - Exocyclic `Gly29` followed by `Gly30-Lys31-Arg32` (`GGKR` cassette at `29..32`, `PANTHER:PTHR11681#dibasic_amidation_cleavage_site`, aligned to `P01178` `28..31`) for dibasic endoproteolysis and PAM-catalyzed C-terminal alpha-amidation.
- **Neurophysin carrier domain (`33..126`)**: Retains all 14 canonical disulfide-forming cysteines (`Cys45-Cys90`, `Cys48-Cys62`, `Cys56-Cys78`, `Cys63-Cys68`, `Cys97-Cys110`, `Cys104-Cys122`, `Cys111-Cys116`; `PANTHER:PTHR11681#neurophysin_disulfide_scaffold`) and the hormone-binding salt-bridge carboxylate `Glu81` (`PANTHER:PTHR11681#neurophysin_glu78_salt_bridge`, aligned to `P01178` `Glu78` / mature Neurophysin-I `Glu47`).
- **C-terminal extension (`127..146`)**: Short 20-aa unglycosylated tail (`SPIDLYTLINYQAELAGDK`), lacking the mammalian `N-X-S/T` copeptin glycosylation sequon.

## Key Primary Literature
1. **Stafflinger et al. 2008 (`PMID:18316733`)**: Cloned the *Tribolium castaneum* inotocin preprohormone (`GLEAN_06626` / `A3RE83`) and cognate class-A GPCR (`GLEAN_16363`), naming the monomeric cyclic nonapeptide `CLITNCPRGamide` "inotocin" [source: PMID:18316733 "We cloned the Tribolium inotocin preprohormone and the inotocin GPCR and expressed the GPCR in CHO cells. This GPCR is strongly activated by low concentrations of inotocin (EC(50), 5 x 10(-9) M), demonstrating that it is the inotocin receptor."]. Demonstrated conserved 3-domain preprohormone organization (signal peptide + cyclic nonapeptide + 14-Cys neurophysin) and conserved two-intron gene structure across protostomes and deuterostomes, while noting receptor enrichment in adult head and first-instar larvae rather than direct Malpighian tubule expression.
2. **Aikins et al. 2008 (`PMID:18549960`)**: Independently characterized `avpl` (`A3RE83`) and its GPCR (`EC50 = 1.5 nM` for the monomeric intramolecularly disulfide-bonded peptide `AVPL F1`, resolving the older locust dimer controversy) and showed that monomeric AVPL stimulates Malpighian tubule diuresis *in vivo* and *ex vivo* indirectly via the central nervous system and retrocerebral endocrine complex (corpora cardiaca / corpora allata), likely releasing a secondary diuretic factor from neurosecretory organs [source: PMID:18549960 "Summing up all the results from this study, we conclude that AVPL functions as a monomer in Tribolium, indirectly stimulating the Malpighian tubules through the central nervous system including the endocrine organs corpora cardiaca and corpora allata."].

## GOA Review Decisions
- **`GO:0005184` (`neuropeptide hormone activity`, `IBA`)**: `ACCEPT` — directly demonstrated nanomolar agonist of the *Tribolium* inotocin GPCR (`PMID:18316733`, `PMID:18549960`) with intact `Cys21-Cys26` ring and `GGKR` amidation-cleavage cassette.
- **`GO:0005185` (`neurohypophyseal hormone activity`, `IEA`)**: `ACCEPT` — GO defines this molecular-function class structurally across bilaterian vasopressin/oxytocin-family cyclic nonapeptide hormones cleaved from neurophysin precursors (including invertebrate homologs), although insects lack a vertebrate pituitary/neurohypophysis and instead release inotocin from subesophageal ganglion neurosecretory neurons.
- **`GO:0005576` (`extracellular region`, `IBA`, `IEA`)**: `ACCEPT` — secreted extracellular neuropeptide hormone.
- **`GO:0030141` (`secretory granule`, `IBA`)**: `ACCEPT` — supported by conservation of the 14-Cys Neurophysin carrier scaffold and `Glu81` salt-bridge pocket.
- **`GO:0035556` (`intracellular signal transduction`, `IBA`)**: `MARK_AS_OVER_ANNOTATED` — propagated from human `AVP` (`P01185`) at root node `PTN000913415`; `avpl` encodes the extracellular peptide ligand, whereas intracellular G-protein/Ca2+ signaling is executed by the transmembrane inotocin GPCR in target cells (`ROLE_CONFLATION`).
- **Taxonomic gating**: Zero mammalian-specific (`lactation`, `uterine smooth muscle contraction`) or vertebrate renal-collecting-duct/vascular terms apply to *Tribolium* `avpl`.
