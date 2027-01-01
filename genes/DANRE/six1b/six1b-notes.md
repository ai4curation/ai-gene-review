# six1b (Danio rerio) review notes

UniProtKB:Q6NZ04 (SIX1B_DANRE, Swiss-Prot, 284 aa), ZFIN:ZDB-GENE-040426-2308, Ensembl
ENSDARG00000026473, chromosome 20. Paralog: six1a, UniProtKB:Q6DHF9, ZFIN:ZDB-GENE-040718-155
(reviewed in parallel by another agent).

## Source files

- `six1b-uniprot.txt`: UniProt flat file from the EBI Proteins API (rest.uniprot.org is blocked in
  this environment), fetched by the coordinator.
- `six1b-goa.tsv`: GOA rows from the repo's fetch_goa_data against QuickGO (24 rows).
- Publications cached under `publications/`. PMID:15254912 (Bessarab 2004) was missing from the
  cache despite being cited by UniProt; fetched with `ai-gene-review fetch-pmid` (abstract only).
  Also fetched PMID:31023879 (Talbot 2019, abstract only; Europe PMC full-text XML not served) and
  PMID:40311730 (Duong 2025, full text).
- Literature search: Europe PMC REST, queries `six1b AND zebrafish` (57 hits),
  `"six1b" AND (hair cell OR lateral line OR neuromast OR otic)` (17 hits) and
  `six1 AND zebrafish AND (eya1 OR "hair cell")` 2010-2026. Titles screened; abstracts read for
  PMID:31023879, 40311730, 36212030, 42290293 (the last is Xenopus Six1, not used).

## Nomenclature: which papers are about this gene

This is the critical issue for this gene. The gene now called six1b by ZFIN is the gene first
cloned as "six1" and later renamed "six1a" by the Korzh lab, then renamed six1b by ZFIN.

- Bessarab et al. 2004 cloned "six1" [source: PMID:15254912 "we describe the cloning and expression of a zebrafish homolog of sine oculis, six1"].
- Bricaud and Collazo 2006 used ORF AY254196 [source: PMID:17035528 "The full-length open reading frame (ORF) (GenBank accession number AY254196 ) was amplified"]. AY254196 is one of the two mRNAs on
  the Q6NZ04 record (EMBL AAO83592.1), so the 2006 paper is about six1b.
- Bessarab et al. 2008 renamed it [source: PMID:18789916 "In zebrafish, there are two close homologs of Six1: six1a (known earlier as six1) and six1b identified in this study."] Their "six1a" = ZFIN
  six1b (this gene); their new "six1b" = ZFIN six1a. ZFIN attaches the 2008 morpholino rows
  (ZDB-MRPHLNO-081211-1, -2) to six1b, consistent with this.
- Lin et al. 2009 "Six1a" craniofacial paper: ZFIN attaches its morpholino ZDB-MRPHLNO-060606-5
  to six1b; the same MO is used by Nica et al. 2006 for "six1" (only one six1 known then). Abstract
  only; identity rests on ZFIN's MO record, which I did not open (zfin.org not checked).
- Bricaud and Collazo 2011 "Six1a": the full text says "the transcription factor Six1a (formerly
  named Six1 (Bessarab et al., 2008))" and gives the eh1 motifs as "6-SFGFTQEQVACV-17 and
  73-HQFSPHNHPKL-83". I compared these with both UniProt sequences: residues 6-17 are identical in
  both paralogs, but residues 73-83 are HQFSPHNHPKL in Q6NZ04 (six1b) and YQFSTHNHPKM in Q6DHF9
  (six1a). So the 2011 paper studied six1b. UniProt Q6NZ04 cites it (FUNCTION, MUTAGEN R110W,
  Y129C, del E133). **ZFIN, however, files its two rows from PMID:21745464 (GO:0000981 IMP and
  GO:2000980 regulation of inner ear receptor cell differentiation IMP) on six1a
  (ZDB-GENE-040718-155), not on six1b.** This looks like a paralog mis-attribution caused by the
  paper's use of the name "Six1a"; flagged for the six1a reviewer and as a curation gap here
  (NEW GO:2000980 on six1b).
- Nord et al. 2013 knocked down both paralogs under the ZFIN names [source: PMID:23444384 "In both six1a and six1b morphant embryos, Pax7(+) cells are initially formed but fail to proliferate"].
- O'Brien et al. 2014 use ZFIN names [source: PMID:24634509 "there are two SIX1 orthologs in zebrafish, six1a and six1b (that latter of which was formerly known as six1a ; hereafter"].
- Duong et al. 2025 and Talbot et al. 2019 use ZFIN names; six1b mutant allele from Talbot 2019
  [source: PMID:40311730 "Both the six1b and six2a mutant alleles are predicted to cause protein truncations that eliminate the homeodomain"].

## Literature findings

### Molecular function
- Transcription factor that needs its DNA-binding homeodomain in vivo [source: PMID:21745464 "These results strongly suggest that the DNA-binding domain of Six1a is crucial for its function in both sensory and neuronal lineages."]
- Transactivates a Six-responsive (ARE) luciferase reporter in COS-7 cells, lost with BOR-type
  homeodomain mutations [source: PMID:21745464 "When Six1a is expressed in our reporter system, the absolute luciferase activity (ALA) is increased by 35% compared to the baseline luciferase activity observed when the reporter construct is transfected alone (Fig. 2A), showing that Six1a can act as a transcriptional activator."] [source: PMID:21745464 "Furthermore, this trans-activation is impaired when a Six1a DNA-binding site is mutated"].
- Binds Eya1 (coactivator) and Gro1 (corepressor) by GST pulldown, with opposite effects on
  reporter output [source: PMID:21745464 "Direct interactions between Six1a and Eya1 were confirmed by GST-pulldown experiments (Fig. S5)."] [source: PMID:21745464 "The direct binding of Gro1 to Six1a was also confirmed by GST-pulldown experiments (Fig. S5)."] [source: PMID:21745464 "showing that Eya1 and Six1a can act synergistically to activate the transcription of Six1a targets"] [source: PMID:21745464 "demonstrating that Six1a and Gro1 can act synergistically to repress the transcription of Six1a targets"].
- Eya-binding (R110W) needed in hair cell lineage, eh1/Gro-binding in neuronal lineage
  [source: PMID:21745464 "These results show that Six1a interaction with an Eya factor is necessary for Six1a function in the sensory but not neuronal lineage."] [source: PMID:21745464 "These results show that Six1a interaction with a Gro factor is necessary for Six1a function in the neuronal lineage but not sensory lineage."]. The GST pulldowns are in supplementary Fig. S5, not in the cached text.
- Subcellular location: no zebrafish localisation data found; nucleus and cytoplasm on the record
  are by similarity to human SIX1 (Q15475).

### Inner ear
- Opposing roles in hair cell vs statoacoustic ganglion (SAG) neuron lineages [source: PMID:17035528 "Gain- and loss-of-function experiments show that six1 has opposing roles in hair cell and neuronal lineages."] [source: PMID:17035528 "It promotes hair cell fate and, conversely, inhibits neuronal fate by differentially affecting cell proliferation and cell death in these lineages."]
- MO halves utricular (anterior macula) hair cells and doubles SAG neurons; posterior macula
  unaffected; other cranial ganglia unaffected [source: PMID:17035528 "At 3 dpf in six1 -MO-injected embryos, there are more HuC-positive cells"] [source: PMID:17035528 "Therefore, it seems that six1 is only involved in the formation of neurons in the SAG."]
- Upstream of neurog1 (epistasis), acts via dacha/dachb in hair cells; expression depends on
  pax2b, pax8, foxi1 [source: PMID:17035528 "We also showed that six1 expression in the inner ear is controlled by pax2b , pax8 , and foxi1"].
- Expression in cranial placode, olfactory/otic/lateral line placodes, inner ear, neuromasts
  [source: PMID:15254912 "in situ hybridization showed their subsequent expression in the cranial placode and later in the olfactory, otic, and lateral line placodes, inner ear, and neuromasts"]. No
  functional study of six1b in the lateral line was found.

### Muscle
- Fast muscle differentiation onset; myog initiation [source: PMID:18789916 "We conclude that Six1a plays an essential role at the onset of fast muscle differentiation."]
- Craniofacial muscles, myod downstream [source: PMID:19409884 "we demonstrated that Six1a was required for sternohyoideus, medial rectus, inferior rectus, and all pharyngeal arch muscle development"].
- Pax7+ dermomyotome progenitor proliferation, with six1a [PMID:23444384].
- Cooperates with six1a in primary myogenesis, target of miR-30a [source: PMID:24634509 "These data demonstrate that zebrafish six1a and six1b cooperate to mediate primary myogenesis."].
- Hypaxial/fin muscle precursor migration (with six1a, six4a, six4b) [source: PMID:31023879 "These genes are required for movement away from somites and later to partition two muscles within the fin bud."]. Abstract only; whether six1b alone is required is not stated in the abstract.

### Other
- Adenohypophysis: six1 MO alone has no effect, enhances eya1 mutant defects [source: PMID:16458879 "Some of the adenohypophyseal defects of eya1 mutants are moderately enhanced in combination with antisense-mediated loss of Six1 function, which per se does not affect pituitary cell differentiation."]
- Heart: six1b;six2a double mutants (not single) reduce surplus cardiomyocytes in RA-deficient
  embryos [PMID:40311730]. Not annotated; conditional phenotype, no NEW row.

## Annotation decisions (summary)

- MF: IBA/IEA TF-activity and DNA-binding rows accepted (luciferase data and homeodomain mutants in
  PMID:21745464). NEW: transcription coactivator binding (Eya1) and transcription corepressor
  binding (Gro1), IPI, PMID:21745464.
- BP: inner ear and muscle rows accepted; extraocular / pharyngeal muscle and adenohypophysis rows
  kept as non-core. NEW: GO:2000980 regulation of inner ear receptor cell differentiation (IMP,
  PMID:17035528, also supported by PMID:21745464).
- CC: nucleus accepted; cytoplasm kept as non-core (propagated from human SIX1).
- IBA rows: the PANTHER tree (`just phylo`) could not be run here (data host blocked); judged on
  family membership (PTHR10390:SF13 HOMEOBOX PROTEIN SIX1) and the zebrafish experimental data.

## Not checked

- ZFIN morpholino records (zfin.org not consulted) for ZDB-MRPHLNO-060606-5/-6, 081211-1/-2,
  130710-1, 140806-3; assignments taken from GOA WITH/FROM and the papers' own naming.
- Full text of PMID:18789916, 19409884, 23444384, 16458879, 15254912, 31023879 (abstract only).
- Supplementary Fig. S5 (GST pulldowns) of PMID:21745464.
- PANTHER tree reading for the IBA rows.

## 2026-12-13 changes after the second (independent) review

- GO:0003677 and GO:0006355 IEA (GO_REF:0000002): ACCEPT -> TOO_GENERAL, matching six1a and pax2a
  (GO:0000978 and GO:0006357 are accepted on the IBA rows).
- GO:0048839 IMP (PMID:17035528): ACCEPT -> KEEP_AS_NON_CORE with a reason that does not argue
  too-general; in the inner ear core function, GO:0048839 replaced by GO:0048935 (the ACCEPTed SAG
  neuron row). The module still lists GO:0048839 for six1b, which remains a retained (non-core) term.
- NEW GO:2000980: qualifier involved_in -> acts_upstream_of_or_within, as on ZFIN's row and the sibling
  IMP hair cell rows; no direct hair cell target of six1b is shown.
- NEW GO:0001222: supporting_entities ZFIN:ZDB-GENE-990415-85 (tle3b, synonyms gro1/groucho1;
  UniProtKB:O13168), looked up in the EBI Proteins API record.
- GO:0000981 IBA: noted that the six1a PAINT seed rests on the misfiled PMID:21745464 row; added a
  suggested question on changing the seed once ZFIN moves the row.
