# Notes for DANRE mef2ca

## 2026-12-13 first review

### Gene and source files

mef2ca (ZFIN:ZDB-GENE-980526-253) is one of the two zebrafish co-orthologs of mammalian
MEF2C (the other is mef2cb). The UniProt entry is the unreviewed TrEMBL record Q6PCS3
(465 aa, PE 2), with an N-terminal MADS-box (residues 1-61, PROSITE PS50066) and
InterPro MEF2-like N-terminal (IPR033896) and MADS-box (IPR002100, IPR036879) matches.
Its only CC comment is an ARBA/ProRule nucleus line; it has no curated FUNCTION text.

- `mef2ca-uniprot.txt`: EBI Proteins API flat file (rest.uniprot.org is blocked here),
  entry version 157 (04-NOV-2026).
- `mef2ca-goa.tsv`: the repo's `fetch_goa_data` against QuickGO; 32 rows.
- All PMIDs in both files were cached except PMID:24269905 (cached here with
  `fetch-pmid`, full text from PMC). Two further papers were cached for the review:
  PMID:17574232 (Miller et al. 2007, abstract only; Europe PMC full-text XML returned
  HTTP 500) and PMID:31790396 (Sucharov et al. 2019, full text).
- GO ids authored in this review (core functions, NEW row, replacements) were checked
  against QuickGO on 2026-12-13: GO:0000981, GO:0000977, GO:0045944, GO:0006355,
  GO:0005634, GO:0048703, GO:0055007, GO:0030241, GO:0045668, GO:0072498 are all live with
  the labels used. The `--terms` check and `just phylo` were not run (hosts blocked). There
  are no IBA rows for this gene.

### Allele names

The hoover (hoo) ENU mutant from the Tubingen screen [PMID:9007254] and the b1086 allele
from the Oregon screen are both mef2ca. Hinits et al. 2012 label the allele that way
[source: PMID:22750409 "mef2ca+/b1086 (hoover)"], and Hinits and Hughes saw loss of Mef2c protein
in hoover muscle [source: PMID:17537787 "noticed a loss of Mef2c-specific immunoreaction and mRNA in skeletal muscle of fish carrying the hoover (hoo) mutation"]. DeLaurier et al. describe
b1086 as likely null [source: PMID:24269905 "This mutation, mef2cab1086 (hereafter mef2ca−), likely causes complete loss of function"].

### Molecular function

- Ticho et al. 1996 cloned three zebrafish MEF2 genes and showed that they act as
  activators [source: PMID:8951797 "DNA-binding transcriptional activators of muscle specific promoters"]. Abstract only in the cache; ZFIN's IDA rows (GO:0000976, GO:0045944) are
  taken on trust for the assay details.
- Ganassi et al. 2014: zebrafish Mef2ca splice isoforms transactivate a MEF2-site
  luciferase reporter in COS-1 cells, the full-length 4-5-6 isoform most strongly, and
  all isoforms are nuclear [source: PMID:24844180 "Immunofluorescence analysis revealed that all Mef2ca and Mef2cb splice variants efficiently localized to the nucleus (data not shown)"]. Isoform lacking exon 5 has half the activity.
- Raices et al. 2017 (Nup210): the Nup210-Mef2C complex at the nuclear pore was shown in
  mouse C2C12 myotubes (co-IP, PLA). The zebrafish part of the paper is genetic: Mef2ca mRNA
  rescues Nup210 morphant muscle [source: PMID:28586646 "We determined that overexpression of Mef2Cα, but not control GST, significantly rescued the muscle defects of Nup210 morphants (Figures 5E and 5F)."]. So ZFIN's IDA row for GO:0090575 rests on mouse protein; I
  record this as a probable evidence-code defect (would be ISO), not a wrong claim.
- No zebrafish-specific DNA-binding (EMSA/ChIP) or dimerization assay was found; those
  rest on the MADS-box family and mammalian MEF2C.

### Craniofacial skeleton (cranial neural crest)

- Piotrowski et al. 1996: hoover is one of four genes whose mutants reduce ventral first-
  and second-arch cartilages [source: PMID:9007254 "In these mutants ventral components of the mandibular and hyoid arches are reduced"].
- Miller et al. 2007: mef2ca acts in cranial neural crest within the Edn1 pathway
  [source: PMID:17574232 "mef2ca interacts genetically with edn1, arguing that mef2ca functions within the edn1 pathway"] [source: PMID:17574232 "Proper expression of many edn1-dependent target genes including hand2, bapx1, and gsc, depends upon mef2ca function."]. Mosaics show the
  requirement is in CNC. Not annotated in GOA; basis of the NEW
  embryonic viscerocranium morphogenesis row.
- Kimmel et al. 2003 (abstract only) describe Edn1-dependent dermal bone phenotypes; ZFIN
  annotated the hoover genotypes from the full text. Deferred to the curator.
- DeLaurier et al. 2014: b1086 mutants have highly variable opercle/branchiostegal ray
  (OpBR) bone expansion [source: PMID:24269905 "The OpBR mutant phenotype variably includes bone expansion and fusion, Op duplication, and BR homeosis."]; the wild-type gene represses
  pre-osteoblast fate [source: PMID:24269905 "loss of mef2ca repression results in a markedly expanded region of runx2a-expressing pre-osteoblasts"]; mef2ca and mef2cb are partly
  redundant for cartilage but not bone.
- Nichols et al. 2016: the ectopic bone comes from a ligament fate switch
  [source: PMID:27789622 "we report evidence that a key component of this phenotype is variable fate switching from ligament to bone"]. Penetrance tracks mef2ca mutant transcript level
  and a transposon upstream of the locus.
- Sucharov et al. 2019: selective breeding tunes penetrance through Notch; jaw-joint and
  interhyal-joint fusions and a short symplectic are among the most dosage-sensitive
  phenotypes [source: PMID:31790396 "we only observe the shortened symplectic and jaw-joint fusion phenotypes in mef2ca heterozygotes (Fig 4B and 4C)"].
- Adriao et al. 2023: mef2ca;mef2cb double mutants have a much more severe craniofacial
  phenotype than mef2ca single mutants (PMID:37238675).

### Joints: considered, not added (superseded 2026-12-13, see Second review fixes)

The jaw-joint fusion phenotype would fit GO:0072498 embryonic skeletal joint development,
and ZFIN uses that term for joint genes such as irx7 and evx1 (QuickGO, taxon 7955,
2026-12-13). I did not add it. In mef2ca mutants the joint fusion appears with broad
ventral and intermediate arch defects, and Miller et al. show that mef2ca is needed for
bapx1 (nkx3.2) expression. So the fusion could follow from lost arch identity rather than a
role in the joint itself. That makes it a pleiotropic phenotype, which falls short of the
NEW bar. It is listed as a suggested question and experiment.

### Muscle and heart

- Skeletal muscle: Mef2d and Mef2c (mef2ca) are redundantly required for thick filament
  assembly [source: PMID:17537787 "zebrafish Mef2d and Mef2c proteins are required redundantly for assembly of myosin-containing thick filaments in nascent muscle fibres"].
- Heart: mef2ca and mef2cb are redundantly essential for cardiomyocyte differentiation
  [source: PMID:22750409 "Without Mef2ca and Mef2cb, the heart fails to form, and CMs are specified but developmentally arrested."]; mef2ca single mutants are only delayed [source: PMID:22750409 "Mef2ca single mutants have delayed heart development, but form an apparently normal heart."].
- Ghosh et al. 2009: morpholino tbx5/mef2c double knockdown in zebrafish disrupts heart
  looping and myh6 expression; this is morpholino-only and the mef2c MO target is
  assigned by ZFIN.

### Not verified

- Full text of PMID:17574232, PMID:12588850, PMID:8951797 and PMID:9007254 (abstract only).
- ZFIN genotype and morpholino ids (zfin.org blocked).
- No deep-research provider file exists; this notes file is not one.

## Second review fixes (2026-12-13)

- GO:1904888 IGI PMID:37238675: ACCEPT -> MODIFY to GO:0048703. Every element the double-mutant
  paper describes is pharyngeal arch skeleton (Meckel's, palatoquadrate, ceratohyal, basihyal,
  hyosymplectic, branchial arches, pharyngeal teeth). The separate NEW GO:0048703 row from
  PMID:17574232 was dropped as the same claim; its quotes now support the MODIFY row. Core
  function 2 lists GO:0048703 and GO:0060272 (GO:1904888 removed).
- GO:0003677 IEA: MODIFY -> TOO_GENERAL (MADS-box InterPro mapping stops at DNA binding;
  GO:0000977 is on other rows). GO:0006355 IEA (UniRule): ACCEPT -> TOO_GENERAL, since GO:0045944
  is carried on other rows. The GO:0006351 IEA row stays MODIFY -> GO:0006355 as a lateral
  correction to the level its own evidence supports; its reason now says that GO:0006355 is itself
  too general here.
- GO:0060536 cartilage morphogenesis IMP PMID:9007254: ACCEPT -> KEEP_AS_NON_CORE (convention).
- NEW GO:0060272 embryonic skeletal joint morphogenesis, IMP, acts_upstream_of_or_within,
  PMID:31790396. Sucharov et al. 2019 (full text) scores interhyal- and jaw-joint fusions as mef2ca
  mutant phenotypes; the joint fusion is one of the two phenotypes still seen in heterozygotes after
  selective breeding and the one that Jagged-Notch reduction does not rescue, and the authors relate
  it to sensitivity to partial loss of Edn1 signalling. With mef2ca required for bapx1 expression
  [PMID:17574232], this is the same reasoning that supports the term on edn1 and ednrab. The earlier
  "Joints: considered, not added" decision above is superseded.
