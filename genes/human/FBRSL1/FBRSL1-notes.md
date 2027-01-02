# FBRSL1 curation notes (human, UniProtKB:Q9HCM7, PANTHER:PTHR14429:SF20)

## Identity and domain architecture

- **UniProtKB**: `Q9HCM7` (`FBSL_HUMAN`, 1,045 aa, sequence version 4), HGNC symbol `FBRSL1` (synonyms `AUTS2L`, `KIAA1545`, `XTP9`), `NCBITaxon:9606`.
- **PANTHER 19.0 classification**: `PANTHER:PTHR14429:SF20` (*FIBROSIN-1-LIKE PROTEIN*, clade `PTN002683517`, 20 vertebrate leaves), the closest vertebrate ohnolog sister clade to `AUTS2` (`PTHR14429:SF5`).
- **Sequence features from `PTHR14429-bioinformatics/RESULTS.md`**:
  - Preserves the N-terminal acidic-hydrophobic `ncPRC1.3/1.5` interaction helix (`aa 71-104` in `Q9HCM7`) and the C-terminal `AUTS2`/Taybridge homology domain containing the 100%-conserved vertebrate `Trp591-Cys592` dyad (`auts2_exon14_wc_dyad`).
  - Diverges sharply from `AUTS2` at the `HX`-repeat `EP300`-recruitment motif (`hx_ht_p300_motif`): whereas all 20 `AUTS2` (`SF5`) leaves retain `Thr534` and `Thr538` within a tri-`HT` motif (`HQHQHQHQHTHQHTHQHT`), human `FBRSL1` lacks the upstream `PPPY` motif (`PGAL` at native `aa 431–434`) and carries frame-shifted glutamine substitutions (`Gln451` and `Gln455` in native `aa 441–460` `QHQHTHQHTHQHTHQHQHTF`, PANTHER-aligned window `HQHTHQHTHQHTHQHQHT`) at the aligned positions (`negative_controls` in `PTHR14429-review.yaml`).

## Isoform biology and missing UniProt alternative products

- [source: PMID:32424618 "All detected mutations affect the two short N-terminal isoforms, which show a ubiquitous expression in fetal tissues."] established that *de novo* truncating variants (`p.Gln163*`, `p.Arg116*`, frameshift) cause a syndromic malformation and intellectual disability disorder affecting short N-terminal `FBRSL1` isoforms (`I3.1` and `I3.2`) that lack the C-terminal `AUTS2` homology domain.
- Crucially, in *Xenopus laevis* rescue assays across craniofacial development ([source: PMID:32424618 "The aberrant phenotype in Xenopus laevis embryos could be rescued with a human N-terminal isoform, while the long isoform and the N-terminal isoform containing the mutation p.Gln163* isolated from a patient could not rescue the craniofacial defects caused by Fbrsl1 depletion."]), first-heart-field cardiogenesis ([PMID:38501224]), and cranial neural crest survival ([PMID:41283296]), human short N-terminal isoform `I3.1` rescues `fbrsl1` depletion whereas the full-length 1,045-aa isoform (`I1`, `Q9HCM7`) does not.
- Despite experimental Western blot and rescue validation in three independent studies, reviewed Swiss-Prot entry `Q9HCM7` currently lists zero `ALTERNATIVE PRODUCTS`. We document `FBRSL1_LONG` and `FBRSL1_SHORT_NTERM` under `functional_isoforms` and record a `MISSING_ISOFORM` `source_defects` item on `UniProtKB:Q9HCM7`.

## Molecular mechanisms and GOA review

1. **Nuclear localization and `ncPRC1.3/1.5` membership**:
   - Tandem affinity purification and quantitative interactomics in human cells recover `FBRSL1` specifically in `PCGF3`- and `PCGF5`-containing non-canonical `PRC1.3` and `PRC1.5` complexes ([source: PMID:22325352 "For example, TAPs for the previously uncharacterized PCGF3 and PCGF5 recovered AUTS2, FBRS and FBRSL1, which have no known relationship with PRC1 (Figure 1A, lanes 3 and 5)."]; corroborated in [PMID:27294783]).
   - Immunocytochemistry and ChIP-seq in human cells confirm nuclear localization (`GO:0005634`) and chromatin association (`GO:0003682`) ([PMID:32424618], [PMID:40658195]).
2. **Transcriptional regulation of `BRPF1` and `KAT6A` with `YY1`**:
   - ChIP-seq and co-immunoprecipitation in human cells show that `FBRSL1` associates with the DNA-binding transcription factor `YY1` (`UniProtKB:P25490`, `GO:0140297` `DNA-binding transcription factor binding`) and binds upstream of `BRPF1` and `KAT6A`; patient-derived fibroblasts and blood carrying truncating `FBRSL1` variants exhibit downregulated `BRPF1` and `KAT6A` expression (`GO:0045944` `positive regulation of transcription by RNA polymerase II`) ([source: PMID:40658195 "Using chromatin immunoprecipitation followed by sequencing (ChIP-Seq), we show that FBRSL1 regulates the expression of epigenetic regulators. We demonstrate that FBRSL1 associates with the transcription factor Yin Yang 1 (YY1) and binds upstream of Bromodomain And PHD Finger containing 1 (BRPF1)"]).
3. **Spliceosomal `SF3B1` interaction and `mdm2` splicing control**:
   - Co-IP in HEK293 cells, Duolink PLA in HeLa cells, and yeast two-hybrid mapping in [source: PMID:41283296 "Fbrsl1 may directly affect splicing of mdm2, as we find that FBRSL1 interacts with the splicing factor SF3B1."] demonstrate that human `FBRSL1` (notably short N-terminal isoform `I3.1`) binds the core U2 snRNP splicing factor `SF3B1` (`UniProtKB:O75533`), and `Fbrsl1` loss causes increased exon-4 skipping in `mdm2`, triggering p53-mediated cranial neural crest apoptosis (`GO:0043484` `regulation of RNA splicing`).
4. **Existing GOA row (`GO:0003723` `RNA binding`, `HDA`, `PMID:22681889`)**:
   - Marked `MARK_AS_OVER_ANNOTATED`: `Q9HCM7` was detected only in a proteome-wide poly(A) UV-crosslinking screen in HEK293 cells ([PMID:22681889]) without domain-level or purified RNA-binding validation, and subsequent mechanistic work ([PMID:41283296]) shows that `FBRSL1` engages pre-mRNA splicing via protein-protein interaction with `SF3B1`.

## Audit of `FBRSL1-deep-research-affinage.md`

- `FBRSL1-deep-research-affinage.md` (`n_discoveries: 7`) accurately summarizes the 2020–2025 Pauli/Borchers studies (`PMID:32424618`, `PMID:38501224`, `PMID:40658195`, `PMID:41283296`) on N-terminal isoform rescue, `YY1`/`BRPF1`/`KAT6A` regulation, and `SF3B1`/`mdm2` exon skipping.
- However, it omits the primary biochemical discovery papers establishing `FBRSL1` as a `PRC1.3/1.5` component ([PMID:22325352], [PMID:27294783]), attributing `PRC1.3` and `PRC1.5` membership solely to a secondary clinical comparison review ([PMID:34805182]) at `Low` confidence, and its GO profile (`GO:0140110 transcription regulator activity`) omits the spliceosomal/RNA-splicing arm (`GO:0043484`) described in its own text.
