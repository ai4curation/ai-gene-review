# Curation Notes for *Danio rerio* `oxt` (`UniProtKB:Q8UUT8`)

## Gene & Family Overview
- **Organism**: *Danio rerio* (Zebrafish, `NCBITaxon:7955`)
- **UniProtKB**: `Q8UUT8` (`NEU1_DANRE`, 154 aa, sequence version 1; `ZFIN:ZDB-GENE-030407-1`, synonyms `ist`, `itnp`, encoding the isotocin / oxytocin-neurophysin 1 proprotein)
- **PANTHER 19.0**: `PANTHER:PTHR11681` (`NEUROPHYSIN`), subfamily `PANTHER:PTHR11681:SF5` (`ISOTOCIN`), leaf `PTN000188281`.

## Precursor Architecture & Conserved Residue Sites
- **Signal peptide (`1..20`)**: `MSGGLLSAAA LLCLLSVCSA`.
- **Mature isotocin nonapeptide (`21..29`)**: `CYISNCPIG` (`[Ser4,Ile8]oxytocin`, cyclized by `Cys21-Cys26` disulfide bridge; neutral aliphatic `Ile28` at nonapeptide position 8 matching the oxytocin/mesotocin/isotocin selectivity determinant; C-terminal `Gly29` amide acceptor + `Gly30-Lys31-Arg32` cleavage/amidation site).
- **Neurophysin 1 (`33..126`)**: Retains all 14 disulfide-forming cysteines (`Cys42-Cys86`, `Cys45-Cys59`, `Cys53-Cys76`, `Cys60-Cys66`, `Cys93-Cys105`, `Cys99-Cys117`, `Cys106-Cys111`) and the hormone-binding salt-bridge carboxylate `Glu79` (aligned to human `P01178` `Glu78`).
- **C-terminal copeptin-like peptide (`127..154`)**: 28-aa unglycosylated Leu-rich extension (`NQP ANSPDLLLKL LHLSSHTHPS RIHQ`) retained in ray-finned fish isotocin precursors (unlike tetrapod OXT/mesotocin precursors, which lost copeptin via frameshift/truncation).

## Key Primary Literature
1. **Unger & Glasgow 2003 (`PMID:12609611`)**: Sequenced zebrafish isotocin-neurophysin (`IT-NP`) cDNA and mapped developmental expression to a tight bilateral anterior hypothalamic/preoptic cluster starting at 36 hpf.
2. **Chou et al. 2011 (`PMID:21104292`)**: Demonstrated that low-ion water upregulates `oxt`/`itnp` expression and that isotocin morphants exhibit decreased whole-body `Cl-`, `Ca2+`, and `Na+` content and reduced skin ionocyte numbers due to impaired `p63`/`foxi3a`-dependent epidermal stem cell proliferation and ionocyte progenitor differentiation [source: PMID:21104292 "Whole-body Cl(-), Ca(2+), and Na(+) contents, mRNA expressions of ion transporters and ionocyte-differentiation related transcription factors, and the number of skin ionocytes decreased in isotocin morphants."].
3. **Wee et al. 2019 (`PMID:31358991`)**: Showed that larval zebrafish hypothalamic OXT neurons respond to noxious TRPA1 inputs and recruit brainstem premotor neurons to drive defensive large-angle swims, and that genetic loss of the `oxt` peptide or ablation of OXT neurons attenuates nocifensive behavioral responses [source: PMID:31358991 "OXT neuron activation is sufficient to generate this defensive behavior via the recruitment of brainstem premotor targets, whereas ablation of OXT neurons or loss of the peptide attenuates behavioral responses to TRPA1 activation."].
4. **Gemmer et al. 2022 (`PMID:35279678`)**: Assayed CRISPR/Cas9 knockouts of the two zebrafish oxytocin receptors (`oxtr-/-` and `oxtrl-/-`) in developmental social preference and shoal cohesion (2–8 wpf) and measured reduced `oxt` mRNA under social isolation at 8 wpf. Note: UniProt curated `IDA` annotations (`GO:0005185`, `GO:0035176`) directly onto `Q8UUT8` from `PMID:35279678` even though the genetic knockouts in that paper targeted `oxtr` and `oxtrl` (`WRONG_GENE_PRODUCT` / `WRONG_EVIDENCE_CODE` query recorded in `source_defects`, while both GO terms are genuinely true of `oxt` and directly demonstrated in `oxt` mutants in `PMID:36952426`).
5. **Akinrinade et al. 2023 (`PMID:36952426`)**: Using both `oxt` ligand mutants and oxytocin receptor mutants in zebrafish, proved that `oxt` is both necessary and sufficient for social fear contagion (observer imitation of distressed conspecifics) via preoptic projections to striatum and lateral septum homologs [source: PMID:36952426 "Using oxytocin and oxytocin receptor mutants, we show that oxytocin is both necessary and sufficient for observer zebrafish to imitate the distressed behavior of conspecific demonstrators."].

## GOA Review Decisions
- **`GO:0005184` (`neuropeptide hormone activity`, `IBA`)**, **`GO:0005185` (`neurohypophyseal hormone activity`, `IDA`/`IEA`)**, **`GO:0005576` (`extracellular region`, `IBA`/`IEA`)**, **`GO:0030141` (`secretory granule`, `IBA`)**: `ACCEPT`.
- **`GO:0001662` (`behavioral fear response`, `IDA:PMID:36952426`, `IMP:PMID:31358991`)** and **`GO:0035176` (`social behavior`, `IDA:PMID:35279678`)**: `ACCEPT` — core central behavioral outputs of zebrafish isotocin/oxytocin directly validated by `oxt` loss-of-function (`PMID:36952426`, `PMID:31358991`).
- **`GO:0036269` (`swimming behavior`, `IMP:PMID:31358991`)**: `KEEP_AS_NON_CORE` — downstream defensive large-angle swim motor execution recruited via brainstem premotor targets during nocifensive signaling.
- **`GO:0050801` (`monoatomic ion homeostasis`, `IMP:PMID:21104292`)**: `KEEP_AS_NON_CORE` — genuine teleost osmoregulatory hormone role controlling whole-body `Na+`/`Cl-`/`Ca2+` balance via skin/gill ionocyte differentiation.
- **`GO:0030133` (`transport vesicle`, `IEA`)**: `KEEP_AS_NON_CORE` — broad SubCell secretory-vesicle mapping alongside core `GO:0030141`.
- **`GO:0035556` (`intracellular signal transduction`, `IBA`)**: `MARK_AS_OVER_ANNOTATED` — downstream receptor signaling mis-propagated from `UniProtKB:P01185` at `PTN000913415`.
- **Taxonomic gating**: Zero mammalian `lactation` (`GO:0007595`) or `uterine smooth muscle contraction` (`GO:0070474`) terms apply to oviparous teleost `oxt`.
