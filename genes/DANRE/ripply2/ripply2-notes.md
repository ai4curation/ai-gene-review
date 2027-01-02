# ripply2 (Danio rerio, Q2WG79 / RIPP2_DANRE) review notes

Module: zebrafish segmentation clock and somite boundary formation. ripply2 is the paralog of
ripply1; both are Ripply-family Groucho/TLE adaptors that act on the T-box activator Tbx6 in the
anterior presomitic mesoderm (PSM).

## Source files

- `ripply2-uniprot.txt`: UniProt Swiss-Prot entry fetched through the EBI Proteins API
  (rest.uniprot.org is blocked here). Entry version 88, 109 aa, PE 2 (transcript level).
- `ripply2-goa.tsv`: from the repo's `fetch_goa_data` against QuickGO. 7 rows: 3 IBA
  (GO_REF:0000033), 3 ISS (GO_REF:0000024), 1 IEA (GO_REF:0000044). No PMID in GOA.
- Papers were found with Europe PMC REST and cached with `ai-gene-review fetch-pmid`.
  Full text was read for PMID:25259583, PMID:37055428 and PMID:29761784 (OA). PMID:18332117,
  PMID:29879477, PMID:16326386, PMID:17531978 and PMID:20346937 are abstract-only in the cache.

## Literature findings

### Identity and expression
- UniProt: 109 aa, WRPW motif at 20-23, Ripply homology domain 53-88; "Belongs to the ripply
  family." TISSUE SPECIFICITY (ECO:0000269, PubMed 16326386): first expressed in paraxial
  mesoderm at 90% epiboly, then confined to the PSM; "Expressed in the rostral compartment of
  S-I and S-II." SUBCELLULAR LOCATION nucleus and the WRPW/Groucho DOMAIN note are by similarity
  to Ripply1 (Q2WG80).
- The paper that named the family describes Ripply1 as [source: PMID:16326386 "encoding a nuclear protein associated with the transcriptional corepressor Groucho"]. The abstract does not
  discuss ripply2.
- ripply1 and ripply2 come on in the high-Tbx6, low-FGF zone [source: PMID:25259583 "Expression of ripply1 and ripply2 was induced in the high Tbx6 protein/low FGF signaling zone."].
- ripply2 transcription is activated by Tbx6 and repressed by the clock: [source: PMID:37055428 "Thus, her1 and her7 negatively regulate ripply1 and ripply2 expression in the anterior PSM during somitogenesis."], and [source: PMID:37055428 "Notably, Her1 repressed Tbx6-dependent activation of the ripply2 promoter"]. Erk signalling also represses it (same paper).

### Molecular activity
- Cell-culture reporter, zebrafish proteins: [source: PMID:18332117 "and its structural relatives, Ripply2 and -3, suppress the transcriptional activation mediated by the T-box protein Tbx24"];
  the family acts [source: PMID:18332117 "which act as specific adaptors that recruit the global corepressor Groucho/TLE to T-box proteins"].
- her1 promoter (8 kb) in HEK293T: [source: PMID:37055428 "This promoter was activated by Tbx6, but this activation was clearly repressed by Ripply1 and Ripply2."]. The methods say the pCS+ripply2
  vector was described earlier (refs 23, 32), i.e. a zebrafish construct.
- Binding to Tbx6 is shown for mouse Ripply2, not for zebrafish Ripply2: [source: PMID:25259583 "mRipply2-Myc, but not mRipply2-mutFPIQ-Myc, co-mmunoprecipitated with mTbx6-Flag."]. Mouse
  Ripply2 also associates with proteasomes [source: PMID:29761784 "suggesting that recruitment of a protein-degradation-complex is a pivotal function of Ripply2"].

### Loss of function (zebrafish)
- Morpholinos: ripply2 alone has no phenotype, double knockdown does [source: PMID:25259583 "whereas this domain looked normal in ripply2 single morphants"] [source: PMID:25259583 "Consistent with these results, ripply1/ripply2 double-deficient embryos, as well as ripply1 single morphants, exhibited no segmentation boundary; whereas ripply2 single morphants seemed normal in the morphology of their somites."]. Tbx6 protein is expanded mostly post-transcriptionally.
- Mutants (ripply2 kt1034): [source: PMID:37055428 "A ripply1 single-mutant exhibits prolonged expression of Tbx6 protein and this expression is enhanced by loss of ripply2"]; in the double
  mutant [source: PMID:37055428 "Thus, in ripply dKO embryos, oscillation of the segmentation clock continued far beyond the position where the future somite boundary would normally be determined"]. tbx6 is epistatic to ripply1/2 for her7 expression.
- Genetic interaction: boundaries rescued in tbx6+/-;ripply1-/- embryos [source: PMID:29879477 "were dependent on the function of ripply2"].
- Endogenous Ripply2-V5 knock-in: [source: PMID:37055428 "This visualization of Ripply proteins showed that, as predicted, Tbx6 removal was initiated in correlation with the expression of Ripply1 and Ripply2 proteins"]. The images are tissue-level and are not a nuclear-localisation assay
  for Ripply2.

### Ortholog (mouse) evidence, used only as context
- [source: PMID:17531978 "These findings indicate that Ripply2 is involved in somite segmentation and establishment of rostrocaudal polarity."]
- [source: PMID:20346937 "Ripply2, a Mesp2-induced protein that suppresses Mesp2 transcription, are required for the caudal property"]. This is the "Takahashi et al. 2010" paper from the brief.
  It is mouse, not zebrafish.
- "Chan et al." from the brief is the 2007 mouse Ripply2 knockout (PMID:17531978). The Xenopus
  Bowline/Ledgerline paper (PMID:19247927) was found but not needed.

## Decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000122 neg. reg. transcription by RNA Pol II | IBA | ACCEPT (on-gene reporter data) |
| GO:0001756 somitogenesis | ISS | ACCEPT (double-mutant and genetic-interaction data) |
| GO:0005634 nucleus | IBA | ACCEPT |
| GO:0005634 nucleus | IEA | ACCEPT |
| GO:0005634 nucleus | ISS | ACCEPT |
| GO:0009880 embryonic pattern specification | IBA | MODIFY to GO:0032525 |
| GO:0032525 somite rostral/caudal axis spec. | ISS | KEEP_AS_NON_CORE |
| GO:0003714 transcription corepressor activity | IDA PMID:37055428 | NEW |

- NEW corepressor activity: Ripply2 performs the repressive step itself (it is an adaptor
  between a DNA-bound T-box factor and Groucho). Zebrafish Ripply2 has two independent
  reporter-repression results (PMID:18332117, PMID:37055428). Comparator check in QuickGO by
  gene product: zebrafish ripply3 (Q2WG78) has GO:0003714 (ISO/TAS), and Xenopus Ripply3
  (B7XDF1) has GO:0003712 by IDA. Zebrafish ripply1 (Q2WG80) and mouse Ripply2 (Q2WG76) have
  no MF besides protein binding/ND. The query was checked to return positives (GO:0003714 has
  269 zebrafish annotations). No NEW somitogenesis row was added: the term is already present
  (ISS) and accepted with the zebrafish evidence. GO has no "somite boundary formation" term
  (QuickGO search).
- No NEW row for Tbx6 protein degradation: the proteasome mechanism is shown only in mouse.

## Not verified / limitations
- PANTHER/PAINT trees could not be read (`just phylo` cannot run here). The IBA verdicts rest on
  on-gene literature, not on reading the node.
- PMID:18332117 full text was not available. Whether that paper also shows zebrafish Ripply2
  binding Tbx24 or Groucho is unknown to me.
- No direct subcellular-localisation data for zebrafish Ripply2 were found. Nucleus rests on the
  paralog, the family and the activity.
- PMID:29879477 (Kinoshita et al. 2018) was read only as an abstract.

## Deep research

No deep-research provider file (`ripply2-deep-research-*.md`) was generated for this review: the deep-research providers were not run in this environment. These notes and the cached publications under `publications/` are the literature record. Generate a provider file with `just deep-research DANRE ripply2` where the providers are available.
