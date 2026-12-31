# tbx6 (Danio rerio) review notes

UniProtKB Q8JIS6 (TBX6_DANRE, Swiss-Prot, 874 aa); ZFIN:ZDB-GENE-020416-5; synonym tbx24.
Module: zebrafish segmentation clock and somite boundary formation.

## Source files

- `tbx6-uniprot.txt`: fetched from the EBI Proteins API (rest.uniprot.org is blocked in this
  environment), entry version 135 (04-NOV-2026).
- `tbx6-goa.tsv`: from the repo's `fetch_goa_data` against QuickGO; 41 rows. A QuickGO
  annotation search for Q8JIS6 returned 41 hits, matching the file.
- Seeded stub had one `existing_annotations` entry per GOA row (41).
- Most PMIDs were pre-cached. Added with `fetch-pmid`: PMID:12021786 (Nikaido 2002; it was
  in the UniProt record but missing from the cache), PMID:10725246 (Durbin 2000). Also used
  the already-cached PMID:10725245, 10887161, 16326386, 18332117.

## Nomenclature check

- The fss gene was cloned as tbx24 [source: PMID:12021786 "We show here that the fss gene encodes a T-box transcription factor that is expressed in intermediate to anterior presomitic mesoderm (PSM) and is involved in PSM maturation."] and later renamed tbx6
  [source: PMID:23213474 "The fused somites (fss) gene is the zebrafish ortholog of tbx6."]
  [source: PMID:25259583 "By utilizing an antibody against zebrafish Tbx6/Fss, previously referred to as Tbx24, we found that the anterior border of Tbx6 domain coincided with the presumptive intersomitic boundary"].
- The older zebrafish "tbx6" is now tbx6l/tbx16l: P79742, ZFIN:ZDB-GENE-980526-171 (checked
  via EBI Proteins API; gene designation tbx16l, synonym tbx6). It is not a seed of any IBA
  on this gene. The IBA seeds that are zebrafish are tbx6 itself (ZDB-GENE-020416-5),
  tbxta (ZDB-GENE-980526-437), tbx16 (ZDB-GENE-990615-5), eomesa (ZDB-GENE-001228-1),
  tbx2b (ZDB-GENE-990726-27) and tbx5a (ZDB-GENE-991124-7) (ids resolved via EBI Proteins
  API dbxref lookup).
- Papers that say "tbx24" (PMID:13678588, 16607654, 18332117, 22566537) are about this gene;
  the 16p11.2 paper lists tbx24 next to ppp4cb/aldoab, i.e. the TBX6 locus of human 16p11.2.
  Papers on Tbx16 / old tbx6 (tbx6l) were not used.
- PTN002601294 (somitogenesis and morphogenesis of embryonic epithelium IBAs) is seeded by
  mouse Tbx18 (MGI:1923615, checked) and zebrafish tbx6. The tree could not be read here.

## Literature findings

Phenotype and cloning
- fss mutants lack somite formation along the entire axis [source: PMID:12021786 "The fifth mutant, fused somites (fss), shows a different phenotype characterized by complete lack of somite formation along the entire antero-posterior axis."].
- Founding screen [source: PMID:9007237 "Mutations in fused somites (fss) and beamter (bea) affect all somites"]; intrasomitic A-P patterning abnormal [source: PMID:9007237 "Skeletal stainings and the expression pattern of myoD and snail1 suggest that anteroposterior patterning within individual somites is abnormal."].
- [source: PMID:9706695 "Mutations of one class, the fss-type mutants, disrupt the formation of the anterior-posterior somite boundaries during somitogenesis."]
- Segments posteriorized; boundaries rescued by EphA4 [source: PMID:10725246 "In fss(-), there is a loss of anterior segment markers, such that all segments appear posteriorized"].
- mesp genes downstream of fss [source: PMID:10725245 "This suggests that these genes are downstream targets of fss at the segmentation stage."].
- Clock still runs but anterior output is lost [source: PMID:10887161 "fss embryos form stripes of her1 expression but always lack the anterior-most stripe."] [source: PMID:29624170 "the tbx6 mutant retains a dynamic segmentation clock in the posterior of the PSM"] [source: PMID:29624170 "Somite boundaries could not be discerned in tbx6 or her1;her7;tbx6 triple mutants"].
- Holley et al. 2002 (PMID:11874913) was checked; its abstract is about her1/notch and does not
  mention fss, so it was not cited. The fss wavefront data are in Holley et al. 2000
  (PMID:10887161, full text cached), used instead.
- Segment polarity [source: PMID:15921674 "we have studied the zebrafish mutant fused somites (fss), because its paraxial mesoderm lacks segment polarity."].
- Epithelialization [source: PMID:13678588 "In the fused somites (fss/tbx24) mutant, lack of intersomitic boundaries and epithelial somites is accompanied by a lack of Eph receptor/Ephrin signaling interfaces."].

Molecular mechanism
- Activator, converted to repressor by Ripply [source: PMID:18332117 "suppress the transcriptional activation mediated by the T-box protein Tbx24, which is coexpressed with ripply1 during segmentation"] [source: PMID:18332117 "Ripply1 associates with Tbx24 and converts it to a repressor."].
- Direct targets [source: PMID:25725067 "We show that Tbx6 directly regulates mesp-b and ripply1 expression in vivo"]. Full text of PMID:25725067 could not be retrieved (Europe PMC
  fullTextXML for PMC4360180 returned HTTP 500), so the assay behind ZFIN's chromatin IDA
  (presumably ChIP) was not read.
- Autoregulation [source: PMID:31444219 "Additionally, Tbx6 is associated with TR1 and activates its own expression in the anterior PSM."].
- Ripply binding and degradation [source: PMID:25259583 "The zRipply1-6Myc co-immunoprecipitated with ztbx6-Flag, but the mutated zRipply1-mutFPVQ-6Myc did not."] [source: PMID:25259583 "Tbx6 is a positive regulator in this regulation because the expression of ripply1 and ripply2 is lost in tbx6/fss mutant zebrafish embryos"].

Other roles
- Central dermomyotome [source: PMID:23213474 "fss/tbx6 is also required for the specification of ABCs and subsequently the central dermomyotome"].
- Myogenesis timing [source: PMID:25725067 "Persistent Tbx6 expression in Ripply1 knockdown embryos correlates with a deficit in dermomyotome and myotome marker gene expression"].
- Vessel patterning is secondary [source: PMID:16607654 "suggesting that the vascular phenotype is due to loss of proper guidance cues provided by these factors."].

## Decisions worth flagging

- GO:0009952 anterior/posterior pattern specification (IMP, PMID:9007237): MODIFY to
  GO:0032525 somite rostral/caudal axis specification (QuickGO-checked, not obsolete).
- GO:0005515 protein binding (IPI, ripply1): MODIFY to GO:0001222 transcription corepressor
  binding (QuickGO-checked).
- GO:0021523 somatic motor neuron differentiation (IMP, PMID:9007237): UNDECIDED; the abstract
  ascribes motoneuron defects to you-too, not fss; full text not available.
- PMID:17849437 somitogenesis IMP: abstract does not mention fss; accepted on curator deference.
- NEW: GO:0001228 (IDA, PMID:18332117) and GO:0045944 (IMP, PMID:25725067).
- GO ids authored (GO:0001228, GO:0045944, GO:0032525, GO:0001222, GO:0001756, GO:0005634,
  GO:0000785) were checked on QuickGO (labels match, not obsolete).

## Could not check

- ZFIN (zfin.org) is blocked here, so ZFIN genotype ids in WITH/FROM were not resolved to alleles.
- PANTHER trees (`just phylo`) and the `--terms` ontology check could not run.
- Full texts of PMID:9007237, 9706695, 13678588, 16607654, 17849437, 25725067, 31444219,
  12021786, 18332117 are not cached (abstract only).

## Deep research

No deep-research provider file (`tbx6-deep-research-*.md`) was generated for this review: the deep-research providers were not run in this environment. These notes and the cached publications under `publications/` are the literature record. Generate a provider file with `just deep-research DANRE tbx6` where the providers are available.
