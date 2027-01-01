# BCR1 manual curation notes

## Fetch and search status

`just fetch-gene CANAL BCR1` created a 39-row review stub for the
C. albicans zinc-finger transcription factor BCR1. The stub contains
experimentally curated CGD rows for chromatin localization, transcription
factor activity, adhesion, biofilm formation, host interaction and filamentation,
plus PAINT, InterPro2GO, UniProt-SubCell and ARBA projections. Bcr1 is the
curated UniProtKB/Swiss-Prot entry Q59U10 and maps to ordered locus
`CAALFM_CR06440CA` and ORF names `CaO19.723` and `CaO19.8342`.

`just deep-research CANAL BCR1 --provider perplexity` failed in this checkout
because the prompt template `templates/gene_research_go_focused.md` was not
available. The manual notes and `BCR1-deep-research-manual.md` therefore record
the paper triage used for this review.

## Core biofilm and transcription evidence

Nobile and Mitchell identified Bcr1 as a zinc-finger transcription-factor mutant
with a strong defect in biofilm formation and little hyphal defect in their
initial screen [source: PMID:15964282 "From a new library of transcription-factor mutants, we identify Bcr1p, a zinc finger protein required for formation of biofilms but not hyphae."]. They also reported that expression analysis placed
cell-surface genes and adhesins under positive Bcr1 control [source: PMID:15964282 "Expression analysis shows that Bcr1p activates cell-surface protein and adhesin genes, including several induced during hyphal development."].

Nobile et al. 2006 connected the bcr1/bcr1 biofilm defect to major adhesin
targets, especially ALS3 in the catheter model and ALS1, ECE1 and HWP1 in
in vitro rescue assays [source: PMID:16839200 "ALS3 overexpression rescues the bcr1/bcr1 biofilm defect in vivo, thus arguing that Als3 is a pivotal Bcr1 target in this setting."]. Dwivedi et al. then extended the bcr1/bcr1 defect to
a mouse oral mucosal biofilm model [source: PMID:21283544 "We found that a bcr1/bcr1 mutant did not form significant biofilm on the tongues of immunocompromised mice, in contrast to reference and reconstituted strains that formed pseudomembranes covering most of the tongue dorsal surface."].

The strongest direct DNA-binding and nuclear/chromatin evidence is the
Nobile/Fox 2012 circuit paper. It used ChIP-chip in biofilm-grown cells and
found 211 Bcr1-bound intergenic regions [source: PMID:22265407 "we calculate the following number of intergenic regions bound by each regulator: 211 for Bcr1, 76 for Tec1, 328 for Efg1, 558 for Ndt80, 95 for Rob1, and 283 for Brg1"].
Those data make the chromatin row and the `GO:0000978` refinement of generic
sequence-specific DNA binding direct rather than just homology-based.

Finkel et al. assayed an early biofilm step, adherence of yeast-form cells to a
silicone substrate in flow cells, and included bcr1/bcr1 and a BCR1-complemented
strain in the confirmation panel [source: PMID:22359502 "The wild-type strain DAY185 was used as a standard for comparison to mutants bcr1Δ/Δ (CJN702), bcr1Δ/Δ+pBCR1 (CJN698), hwp1Δ/Δ (CAH7-1A1E2), als3Δ/Δ (CAYF178U), als1Δ/Δ (CAYC2YF1U), bcr1Δ/Δ+ALS1-OE (CJN1144), and als1Δ/Δ+pALS1 (CAYC1)."]. That is the direct BCR1 support for the two positive-regulation of
adhesion rows.

## Screen-derived and context-specific rows

Manual inspection of Wakade et al. 2023 Supplementary file 1 from the eLife
supplement zip on 2026-12-11 found BCR1 at 56.34 WT-normalized percent
filamentous cells with a paired-test p value of 0.00683, placing it in the
auxiliary positive-regulator class described in Figure 1B. That supports the
`GO:1900445` biological-process row. It does not support the
`GO:0001216` molecular-function row, because that screen quantified filament
initiation by transcription-factor deletion mutants during mouse-ear infection
rather than DNA binding or transcriptional activator activity.

Manual inspection of Homann et al. 2009 Dataset S2 from the PLOS supplementary
XLS on 2026-12-11 found BCR1/orf19.723 among transcription-regulator knockouts
with reduced colony morphology in the primary solid-medium screen. The cached
main text explains the screen and confirms that Dataset S2 merged the growth
and morphology scores for each transcription-regulator knockout, but the
BCR1-specific spreadsheet cells are not present in the cached Markdown.

Elson et al. identified BCR1 mRNA as She3-bound in yeast and hyphal RNA
immunoprecipitation arrays [PMID:19779551; not found word for word in our copy: orf19.723BCR1USV1Transcription factorBiofilm regulationXXXX]. The same paper
deleted 33 genes whose transcripts were She3-bound and reported that about one
third had solid-medium filamentation defects. The cached full text does not
state which deletion phenotype belonged to BCR1, so the Elson row is kept only
because CGD curated a filamentation row from that screen and the independently
checked Homann row verifies the broad secondary filamentation phenotype.

Guan et al. identified a separate acidic-pH context in which bcr1/bcr1 loss
increased filamentation, leading to the signed `GO:1900742` row [source: PMID:37933972 "six gene null mutants, including rfg1/rfg1, bcr1/bcr1, rbt5/rbt5, sld1/sld1, cfl11/cfl11, and orf19.1092/orf19.1092, formed obvious wrinkled colonies and displayed filamentation."].

Desai et al. 2013 is an RHR2/glycerol paper. It connects RHR2 to the biofilm
regulatory network by showing that most biofilm transcription-factor mutants
lose RHR2 RNA accumulation, but the adherence and rescue assays in that paper
are on rhr2 mutants rather than bcr1 mutants. It is useful background but does
not support a BCR1 `cell-abiotic substrate adhesion` IMP row.

Srikantha et al. 2013 shows that Bcr1 regulates specialized a/alpha matrix
traits: BCR1 overexpression in a/a biofilms conferred impermeability,
impenetrability and drug resistance, while BCR1 deletion in a/alpha biofilms
lost those traits [source: PMID:23563485 "Deletion of BCR1 in a/α cells resulted in the loss of these a/α-specific biofilm traits."]. This corroborates
Bcr1-dependent inanimate-surface biofilm regulation, but it is narrower than a
plain biofilm-mass or adhesion assay.

## Source caveats

The BCR1 `GO:0001216` row from PMID:36847358 appears to carry the wrong
reference for a true molecular-function claim. Wakade et al. report an in vivo
filament-initiation phenotype for bcr1 deletion and do not assay DNA binding or
transcriptional activator activity, while Nobile and Mitchell 2005 and Nobile
et al. 2012 directly support Bcr1 activator activity at Pol-II target genes.

The BCR1 `GO:0036164` row from PMID:23572557 appears to be an over-propagation
from RHR2 pathway context. The direct bcr1/bcr1 cell-substrate adherence assay
is PMID:22359502.
