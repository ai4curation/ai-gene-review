# Notes for DANRE nkx3-2 (nkx3.2, bapx1), UniProt Q803Z6

## 2026-12-13 first review

### Source files

- `nkx3-2-uniprot.txt`: UniProt flat file for Q803Z6 (unreviewed TrEMBL, 245 aa, entry
  version 169, 04-NOV-2026) from the EBI Proteins API
  (`https://www.ebi.ac.uk/proteins/api/proteins/Q803Z6`, flat-file format), because
  rest.uniprot.org is blocked here.
- `nkx3-2-goa.tsv`: written by the repo's own `fetch_goa_data` against QuickGO (16 rows).
- Publications for the three GOA PMIDs were pre-cached. I cached seven more with
  `ai-gene-review fetch-pmid`: 33462117, 32527964, 36377467 (full text), 23698351,
  12746429, 11702952 (abstract only). 26555055 was already cached (full text).
- Not run (hosts blocked): `just phylo` and the `--terms` ontology check. GO ids I authored
  were checked on QuickGO (`/QuickGO/services/ontology/go/terms/<id>`): GO:0000981,
  GO:0000978, GO:1990837, GO:0006357, GO:0060272, GO:0048703, GO:0005634, GO:1902731,
  GO:0001501, GO:0060349, all live with the expected labels. GO:0000978 has GO:1990837
  among its is_a ancestors (QuickGO ancestors call).
- No deep-research provider file exists; this notes file is not one.

### Protein

Unreviewed entry, PE 2 (transcript level). Single homeodomain (FT DNA_BIND 120..179,
PROSITE-ProRule PRU00108), PANTHER PTHR24340:SF34 "HOMEOBOX PROTEIN NKX-3.2", an
N-terminal disordered acidic region (MobiDB-lite 49..98). Two-exon gene; the homeodomain
is encoded by exon 2 [source: PMID:34411150 "the black box labelled ... HD ... marks the location of the homeodomain-coding sequence in the second exon"]. No zebrafish-reactive antibody
exists [source: PMID:33462117 "lack of a zebrafish-reactive Nkx3.2 antibody did not allow us to test this directly"], so no zebrafish protein localization or DNA-binding data exist.

### Molecular function (ortholog evidence only)

- Chick Nkx3.2 binds DNA sequence-specifically and represses a reporter
  [source: PMID:12746429 "identified TAAGTG as a high affinity Nkx3.2 binding sequence"]
  [source: PMID:12746429 "the expression of a reporter gene containing reiterated Nkx3.2 binding sites was repressed in vivo by Nkx3.2 co-expression"].
- Chick Nkx3.2 repressor activity is essential for its pro-chondrogenic action
  [source: PMID:11702952 "The transcriptional repressor activity of Nkx3.2 is essential for this factor to promote chondrogenesis."].
- No zebrafish biochemistry. I did not add a NEW repressor-activity row, since the only
  evidence is chick, and the IBA rows already carry the TF activity.

### Biological process (zebrafish)

- Morpholino knockdown: Edn1-dependent intermediate-domain expression, required for jaw
  joint, retroarticular process and retroarticular bone; required for joint expression of
  chd and gdf5 [source: PMID:12588851 "bapx1 is expressed in an intermediate domain, which later marks the jaw joint, and this expression requires edn1 function"]
  [source: PMID:12588851 "hand2 specifies ventral pharyngeal cartilage of the lower jaw and bapx1 specifies the jaw joint"]. Abstract only.
- moz mutants: bapx1 ectopic in second arch; bapx1 knockdown removes first and second arch
  joints in moz mutants [source: PMID:15128673 "Reduction of bapx1 function in moz mutants causes loss of both first and second arch joints"]. Abstract only.
- CRISPR null uu2803 (p.Lys95*, homeodomain absent): jaw joint lost from 3 dpf, RAP missing;
  occipital bone fusions; Weberian apparatus changes; parapophyses absent
  [source: PMID:34411150 "The jaw joint was lost in nkx3.2uu2803/uu2803 fish as Meckel’s cartilage and the palatoquadrate were fused from 3 dpf onwards"]
  [source: PMID:34411150 "mutants displayed a dramatic fusion between the basioccipital and exoccipital"] [source: PMID:34411150 "the parapophyses were absent"]. Full text read.
- TALEN el802 and CRISPR ua5011 mutants (Crump lab): no jaw joint, loss of trps1:GFP
  articular chondrocytes, adult viable with fixed open jaw; pterosphenoid/orbitosphenoid
  fusion; spine defects; cartilage overgrowth with more BrdU+/PCNA+ chondrocytes at the
  presumptive joint; morpholino comparison argues for a post-embryonic requirement
  [source: PMID:33462117 "animals homozygous for either nkx3.2 mutant allele fail to develop a jaw joint"] [source: PMID:33462117 "These findings indicate post-embryonic roles for Nkx3.2 in restricting joint-associated cartilage growth and ensuring normal spine development."].
  Hypertrophic genes were not changed [source: PMID:33462117 "Rather than suppressing hypertrophic maturation, our results indicate post-embryonic roles for Nkx3.2 in restricting chondrocyte proliferation"]. Full text read.
- Expression in chondrocytes flanking the joint and in pre-hypertrophic chondrocytes of the
  ceratohyal growth plate [source: PMID:33462117 "we observed nkx3.2 expression in chondrocytes on either side of the jaw joint but not in the superficial zone"].
- Miyashita et al. 2020: two null alleles, functionally jawless by ankylosis; skull
  remodelling secondary to joint loss [source: PMID:32527964 "These mutations caused zebrafish to become functionally jawless via fusion of the upper and lower jaw cartilages (ankylosis)"].
- Upstream regulation: enhancer JRS1 drives early jaw joint expression; its deletion causes
  a transient jaw joint deformation (PMID:36377467). Irx7/5a and nkx3.2 are restricted to
  joint regions of the hyoid and mandibular arches by similar Edn1/Hand2 logic
  [source: PMID:26555055 "Similar dorsoventral signaling pathways therefore restrict irx7/5a and nkx3.2 to the joint-forming regions of the hyoid and mandibular arches, respectively"].

### Curation gap (not a knowledge gap)

QuickGO by reference returns 0 annotations for PMID:33462117 and PMID:32527964 (the query
shape works: PMID:34411150 returns 12). No zebrafish gene carries GO:1902731 negative
regulation of chondrocyte proliferation (0 rows for taxon 7955; 415 rows across all taxa),
so ZFIN does not routinely use this term; I propose it as NEW (IMP, PMID:33462117) because
the mutant/morpholino comparison isolates a post-embryonic requirement in chondrocytes.

### Not verified

- PANTHER tree for the five IBA rows (phylo tool blocked). All IBAs were kept; none argued
  against.
- Full text of PMID:12588851, PMID:15128673 (abstract only); I defer to ZFIN on assay details.
- Whether zebrafish Nkx3.2 is a repressor like the chick protein.

## Second review fixes (2026-12-13)

- NEW GO:1902731 negative regulation of chondrocyte proliferation (IMP, PMID:33462117): reason now
  names same-role comparators, each checked by paging all 415 QuickGO annotations to the term id:
  mouse Smad7 (IDA, PMID:29503843), human CCN3 (IMP, PMID:21871891) and mouse Dspp (IMP,
  PMID:25027178, acts_upstream_of_or_within); chick BMPR1B (IMP, PMID:9442116) is also there. Still
  0 rows in taxon 7955. The reason now says that the morphant control rests on few animals
  [source: PMID:33462117 "From 225 animals lacking the embryonic jaw joint, only four inflated their swim bladders and survived until adulthood"] (n=2 at 60 dpf, n=2 at 90 dpf). Added the two most direct
  quotes, both verified verbatim in the cached full text ("Rather than suppressing hypertrophic
  maturation, ... restricting chondrocyte proliferation"; "By comparing mutants to animals with
  transient, early knockdown of nkx3.2 function, ...").
- Second core function says nkx3-2 restrains chondrocyte proliferation, so GO:1902731 was added to its
  directly_involved_in list.
- GO:0003677 DNA binding (IEA) and GO:0006355 regulation of DNA-templated transcription (IEA): MODIFY
  (to GO:1990837 and GO:0006357) changed to TOO_GENERAL under the module convention. Neither row's own
  evidence goes past the general term: a homeodomain signature mapping, and an IPR017970 mapping whose
  co-mapping to a Pol II TF activity is not evidence on this row for the process child. The specific
  terms stay on the gene through the ARBA and IBA rows.

### PR review fixes (2026-12-13)

- Skeletal system development (GO:0001501) ARBA row moved from ACCEPT to KEEP_AS_NON_CORE, since the core functions name the specific joint and skeletal terms.
