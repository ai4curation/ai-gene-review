# ripply1 (Danio rerio, Q2WG80 / RIPP1_DANRE) — curation notes

Module: zebrafish segmentation clock and somite boundary formation.

## Source files

- `ripply1-uniprot.txt`: Swiss-Prot RIPP1_DANRE (140 aa), fetched from the EBI Proteins API
  (`https://www.ebi.ac.uk/proteins/api/...`) because rest.uniprot.org is blocked here.
- `ripply1-goa.tsv`: 16 GOA rows from QuickGO via the repo's `fetch_goa_data`.
- No deep-research provider file was generated (provider hosts are not reachable here); these
  notes are the literature record.

## Protein

- 140 aa nuclear protein; WRPW motif at 28-31 and a Ripply homology domain (71-106) carrying
  the FPVQ stretch; acidic C-terminal tail. Pfam PF14998 (Ripply), PANTHER PTHR16770.
- WRPW binds Groucho/TLE: [source: file:DANRE/ripply1/ripply1-uniprot.txt "The WRPW motif is required for binding to tle/groucho proteins."] The interacting "gro2" is UniProt O13166, now named
  TLE3A_DANRE (tle3a; synonyms grg2/gro2), checked with the EBI Proteins API.

## Literature findings

### Kawamura et al. 2005 (PMID:16326386; abstract only in cache)
- [source: PMID:16326386 "ripply1, encoding a nuclear protein associated with the transcriptional corepressor Groucho, is required for this transition"]
- [source: PMID:16326386 "Ripply1 represses mesp-b expression in the PSM through a Groucho-interacting motif."]
- [source: PMID:16326386 "In ripply1-deficient embryos, somite boundaries do not form, the characteristic gene expression in the PSM is not properly terminated, and the initially established rostrocaudal polarity in the segmental unit is not maintained, whereas paraxial mesoderm cells become differentiated."]
- [source: PMID:16326386 "termination of the segmentation program in the PSM and maintenance of the rostrocaudal polarity"]
- Expression: anterior PSM and newly formed somites.

### Kawamura et al. 2008 (PMID:18332117; abstract only; newly cached)
- [source: PMID:18332117 "Ripply1 associates with Tbx24 and converts it to a repressor."] Tbx24 is the
  old name of zebrafish tbx6 (fss).
- [source: PMID:18332117 "suppress the transcriptional activation mediated by the T-box protein Tbx24"]
- [source: PMID:18332117 "A mutant form of Ripply1 defective in association with Tbx24 also lacks activity in zebrafish embryos."]
- [source: PMID:18332117 "act as specific adaptors that recruit the global corepressor Groucho/TLE to T-box proteins"]
- No GO annotation in QuickGO cites this paper (reference search returned 0 hits), so the
  transcription corepressor activity is a curation gap, not a declined annotation. No Ripply
  protein in human/mouse/zebrafish carries GO:0003714 (checked Q0D2K3, Q2WG77, Q5TAB7, Q2WG76);
  the query shape returns positives (269 zebrafish GO:0003714 annotations).

### Moreno et al. 2008 (PMID:18261720; abstract only)
- [source: PMID:18261720 "RA represses the zebrafish Mesp genes. We show that this repression is mediated, in part, by RA-mediated activation of the Ripply genes, which together with Mesp genes form an RA-responsive negative feedback loop."]

### Retnoaji et al. 2014 (PMID:24284210; abstract only)
- [source: PMID:24284210 "The AP difference is attributable to spatiotemporal inhibition of the clock gene her1 via retinoic acid (RA) regulation of the transcriptional repressor ripply1."]

### Wanglar et al. 2014 (PMID:25259583; full text cached)
- Ripply1/2 knockdown expands the Tbx6 protein domain more than the mRNA domain:
  [source: PMID:25259583 "Injection of antisense morpholino oligos specific for zebrafish ripply1 and ripply2 caused severe expansion of the Tbx6 domain in zebrafish embryos (Figure 4D)."]
- Ripply1 lowers Tbx6 protein: [source: PMID:25259583 "The amount of zebrafish Tbx6 protein was severely decreased by injection of zebrafish ripply1 mRNA, indicating that Ripply possessed strong activity to reduce the Tbx6 protein level (Figure 5A)."]
- Binding: [source: PMID:25259583 "The zRipply1-6Myc co-immunoprecipitated with ztbx6-Flag, but the mutated zRipply1-mutFPVQ-6Myc did not."] (293T cells). The GOA partner ZFIN:ZDB-GENE-020416-5 is tbx6
  (Q8JIS6, TBX6_DANRE), checked in genes/DANRE/tbx6/tbx6-uniprot.txt.
- The proteasome step is inferred from mouse MG132 data, not shown in zebrafish:
  [source: PMID:25259583 "it seems highly plausible that a ubiquitin-proteasome machinery is involved in the Ripply-mediated reduction of Tbx6 protein level"].

### Windner et al. 2015 (PMID:25725067; abstract only, not OA in Europe PMC)
- [source: PMID:25725067 "We show that Tbx6 directly regulates mesp-b and ripply1 expression in vivo"]
- [source: PMID:25725067 "Ripply1 induces a negative-feedback loop by promoting Tbx6 protein degradation"]
- [source: PMID:25725067 "suggesting that Ripply1 promotes myogenesis by terminating Tbx6-dependent inhibition of myogenic maturation"]
- Muscle role: dermomyotome/myotome markers reduced in ripply1 morphants with persistent Tbx6. No
  slow- vs fast-fibre specific claim is in the abstract; full text was not retrievable (Europe
  PMC fullTextXML returned HTTP 500; not open access). Decision: the muscle role is a downstream
  consequence of Tbx6 termination, so non-core.

### Kinoshita et al. 2018 (PMID:29879477; abstract only)
- [source: PMID:29879477 "Zebrafish ripply1-/- embryos failed to form the somite boundaries as was observed in knockdown embryos."]
- [source: PMID:29879477 "somite segmentation defects in ripply1 mutants were suppressed by heterozygous mutation of tbx6"]
- [source: PMID:29879477 "stronger suppression of the segmentation gene expression by Ripply is required for proper myogenesis in zebrafish embryos"]

### Yabe et al. 2023 (PMID:37055428; full text cached)
- [source: PMID:37055428 "Ripply1/Ripply2-mediated removal of Tbx6 protein defines somite boundary and also leads to cessation of clock gene expression in zebrafish embryos."]
- ripply1 mutants confirm her1/her7 derepression: [source: PMID:37055428 "We confirmed this result by generating ripply1 mutants and found that sustained expansion of her1 and her7 was enhanced by loss of ripply2"]
- In ripply1;ripply2 double mutants [source: PMID:37055428 "Tbx6 protein was highly stabilized"].
- Heat-shock HA-Ripply1 in ripply dKO cells: Ripply1 is short-lived but Tbx6 repression persists
  [source: PMID:37055428 "transiently expressed HA-tagged Ripply1 protein was not stable, like endogenous Ripply proteins, and was cleared within the 90-min after heat shock treatment, but repression of Tbx6 persisted more than 150 min"].

## Decisions

- Core: transcription corepressor activity (NEW, GO:0003714) as a Groucho-recruiting adaptor for
  Tbx6; negative regulation of transcription by RNA Pol II; somitogenesis; somite rostral/caudal
  axis specification; nucleus.
- Second core function: binding Tbx6 (DNA-binding TF binding) and lowering its protein level
  (NEW protein destabilization, GO:0031648). Proteasomal terms not proposed: the proteasome step is
  shown only for mouse Ripply2 (PMID:29761784, not cited) and inferred, not tested, in zebrafish.
- Protein-binding IPIs modified: gro2/tle3a -> transcription corepressor binding (GO:0001222);
  tbx6 -> RNA polymerase II-specific DNA-binding transcription factor binding (GO:0061629).
- embryonic pattern specification rows (2 IMP + IBA) -> somite rostral/caudal axis specification.
  The IBA was first accepted as a family-level statement, but the term-consistency check requires
  one action per term; the node's seeds (mouse Ripply1, Ripply2, zebrafish ripply1) carry
  experimental somite rostral/caudal annotations, so MODIFY is defensible for ripply1 too. The
  tree itself was not read.
- somite specification IMP rows -> somitogenesis (evidence is boundary formation and termination of
  the PSM programme, not establishment of individual somite identity).
- somite development (mutant) -> somitogenesis.
- regulation of skeletal muscle tissue development: non-core.

## Not checked

- PANTHER tree (`just phylo`) cannot run here; IBA rows judged on the biology only.
- Full texts of PMID:16326386, 18332117, 25725067, 29879477, 24284210 not available; quotes are
  from abstracts. ZFIN pages (zfin.org) are blocked, so morpholino/genotype ids were not opened.
- Ripply1 roles outside the PSM (a 2023 preprint on prechordal plate/anterior endoderm) were not
  used: no peer-reviewed PMID found.
