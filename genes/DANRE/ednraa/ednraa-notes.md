# Notes for DANRE ednraa

## 2026-12-13 first review

### Gene and accession

- UniProt B3DLG5 (B3DLG5_DANRE, unreviewed TrEMBL, 422 aa, PE 2), gene `ednraa`
  (ZFIN:ZDB-GENE-010906-2, NCBI Gene 114550). QuickGO also carries a newer TrEMBL
  entry for the same gene, A0AC58JL85, with the same ZFIN rows; this review covers B3DLG5 only.
- Aliases: NCBI Gene lists `Ednra2, ednr-a, ednra, parade, pde` (E-utilities esummary,
  checked 2026-12-13). So ednraa is the "ednra2" of Nair et al. 2007 and the `parade`
  pigment-pattern mutant. Gordon et al. 2015 states the same mapping
  [source: PMID:25772936 "ednraa (previously known as ednra2 ) and ednrab (previously known as ednra1 )"].
  This matters: in Nair et al. 2007 the single-knockdown jaw-joint fusion is reported for
  Ednra1, which is ednrab, not ednraa.

### How the source files were made

Provided by the coordinator (not re-fetched): `ednraa-uniprot.txt` from the EBI Proteins API
(rest.uniprot.org is blocked here), entry version 131 (04-NOV-2026); `ednraa-goa.tsv` from the
repo's `fetch_goa_data` against QuickGO (23 rows). Publications for all GOA PMIDs were already
cached. I added PMID:30811380, PMID:40171762, PMID:38078652 and PMID:20684004 with
`ai-gene-review fetch-pmid`.

Not run here: `just phylo` (PANTHER host blocked) and the `--terms` ontology check. GO ids
I authored were checked against QuickGO's ontology endpoint (all live, labels match):
GO:0004962, GO:0086100, GO:0005886, GO:0051216, GO:0048066, GO:0004930, GO:0007186.
ZFIN (zfin.org) is blocked, so I could not open the morpholino or genotype records.

### Sequence features (UniProt record, computational)

Signal peptide 1-25 (SignalP), seven Phobius TM helices (78-103 ... 341-369), PROSITE GPCR
family 1 profile 94-366, InterPro IPR002175 (ETA receptor) and IPR000499 (endothelin
receptor), CDD cd15975 7tmA_ET-AR. The FUNCTION and SUBCELLULAR LOCATION comments are ARBA
predictions and are not used as support.

### Literature

**Craniofacial (pharyngeal arch) patterning**
- Nair et al. 2007 (abstract only cached; no PMC copy) identified two zebrafish ednra genes
  expressed in skeletogenic neural crest that act partially redundantly
  [source: PMID:17166927 "We show that they play partially redundant roles in lower-jaw formation and development of the jaw joint."]
  [source: PMID:17166927 "Knockdown of Ednra1 leads to fusions between upper- and lower-jaw cartilages, whereas the combined loss of Ednra1 and Ednra2 eliminates the lower jaw"].
  Conclusion: [source: PMID:17166927 "Edn1 from the pharyngeal ectoderm signals through Ednra proteins to direct early dorsoventral patterning of the skeletogenic neural crest."]
- Clouthier review summarises the same work: ednra2 (= ednraa) is mesenchymal and is
  sufficient for ventral fates, while extra signalling via ednra1 is needed for the intermediate
  (joint) domain [source: PMID:20684004 "As ventral arch fate is unaffected, Ednra2 appears sufficient to pattern this domain"].
- Gordon et al. 2015 (full text): double ednraa+ednrab morphants lose or shorten Meckel's
  cartilage, and human EDNRA mRNA rescues
  [source: PMID:25772936 "MO knockdown of both EDNRA orthologs in zebrafish recapitulated the reported loss of function of edn1"]
  [source: PMID:25772936 "We observed a significant rescue of the morphant phenotype by co-injecting both MOs with mRNAs encoding wild-type human EDNRA"].
  Orthology: [source: PMID:25772936 "EDNRA has two known orthologs in zebrafish: Ednraa (73% identity to human EDNRA protein) and Ednrab (72% identity)."]
- Kanai et al. 2025 (full text): Gq/11 (gna11a, gna11b) mediates Edn1/Ednra-dependent jaw
  patterning in zebrafish; it treats "Ednra" generically and does not test ednraa alone
  [source: PMID:40171762 "Ednra signaling is mediated by heterotrimeric G proteins"].

**Morpholino-target question (could not resolve).** QuickGO shows ZFIN's three IMP rows for
PMID:17166927 on ednraa only (MO 070829-1 alone, -2 alone, both) and no row on ednrab, while
the IGI row from PMID:25772936 cites the same two MOs on both ednraa and ednrab. If, as the IGI
suggests, one of the two MOs targets ednrab, then one single-MO IMP row on ednraa would belong
to ednrab. This is a lead, not proof: ZFIN may register a MO against both genes, and the
curator read the full text. Recorded as a suggested question, not a source defect.

**Pigment pattern (parade)**
- Camargo-Sosa et al. 2019 (full text): parade mutants from the 1996 Tübingen screen
  (Kelsh et al. 1996, PMID:9007256) are ednraa alleles
  [source: PMID:30811380 "In a large-scale ENU mutagenesis screen performed in 1996, we identified two zebrafish mutant alleles, pdetj262 and pdetv212, that defined the parade (pde) gene [19]."]
  Phenotype: ectopic and supernumerary melanocytes and iridophores in the ventral trunk.
  The gene is expressed in blood vessels, not trunk neural crest, and the effect is
  non-cell-autonomous
  [source: PMID:30811380 "the supernumerary and ectopic pigment cells in the ednraa mutants result from a non-cell autonomous effect of endothelin signalling in the blood vessels"].
  Enteric neuron numbers are normal in mutants
  [source: PMID:30811380 "neither DRG sensory neuron nor enteric neuron numbers differed between ednraa mutants and their WT siblings"].
- The Kelsh et al. 1996 abstract does not name parade; ZFIN's IMP rows citing it rest on the
  alleles isolated there, which Camargo-Sosa later mapped to ednraa.

**Behaviour**
- Carreño Gutiérrez et al. 2019 (full text) used pde tj262 homozygotes
  [source: PMID:30816294 "Here we show that zebrafish harbouring a mutation in"] ... less cohesive
  shoals, more aggression, lower cortisol, fewer parvocellular AVP neurons; AVP or 5-HT
  manipulation rescues shoaling.

**Ion regulation**
- Guh et al. 2014 (abstract only): ednraa morphants have reduced EDN1- and acid-induced H+
  secretion by skin ionocytes
  [source: PMID:24424055 "EDNRAa loss of function"] ... "significantly decreased EDN1- and acid-induced H⁺ secretion".

**Vascular physiology**: no zebrafish study of ednraa in vasoconstriction or blood pressure
was found (Europe PMC queries combining zebrafish, endothelin, ednra and vasoconstriction /
blood flow / vascular returned only reviews and mammalian work). The vascular rows rest on
conservation with mammalian EDNRA and on vascular expression.

### Decisions in brief

- Core: endothelin receptor activity, endothelin receptor signalling, plasma membrane;
  cartilage development (pharyngeal arch DV patterning) as the best-supported organismal role.
- Non-core: developmental pigmentation, social behaviour, proton transport regulation, the
  vascular IBA/IEA rows.
- REMOVE: enteric nervous system development (family-level InterPro mapping that reflects the
  EDNRB/EDN3 role; ednraa mutants have normal enteric neuron numbers).
- No NEW rows: the existing rows already cover the supported biology.

## Second review fixes (2026-12-13)

- GO:0051216 IMP PMID:17166927 with ZDB-MRPHLNO-070829-1 alone: ACCEPT -> UNDECIDED, with a
  source_defects entry (WRONG_GENE_PRODUCT, ZFIN, PROBABLE, CHECK, candidate ednrab
  ZFIN:ZDB-GENE-040426-2364). Basis: the Gordon et al. 2015 morpholino sequences, the genomic
  sequence match recorded in genes/DANRE/ednrab/ednrab-notes.md (AGTGG... matches only ednrab,
  ATCAGA... only ednraa), and ZFIN's own ednrab rows for PMID:23951404 citing 070829-1. The ZFIN
  morpholino record itself was not opened. This resolves the "morpholino-target question" above
  as far as it can be resolved here.
- GO:0051216 IMP with 070829-2 alone: this is the ednraa morpholino, so the gene is right. Reason
  rewritten (the old one suggested the opposite); notes that the abstract reports no ednraa-only
  phenotype; kept on deference to the curator. The suggested question it answered was replaced by
  one asking ZFIN to confirm 070829-1's target, and a question on any ednraa-only cartilage defect.
- Cartilage convention: all GO:0051216 rows that were ACCEPT are now KEEP_AS_NON_CORE (the 070829-2
  row is KEEP_AS_NON_CORE rather than ACCEPT for this reason). ednraa has no accepted GO:0048703 row,
  so the second core function (cartilage development) was removed and its content folded into the
  signalling core function's description. No NEW GO:0048703 row was added.
- Description: ednraa specifies ventral (lower-jaw) fates redundantly with ednrab; the jaw-joint
  requirement is ednrab's [PMID:17166927; PMID:20684004].
- Added PMID:23951404 to references (morpholino identity only).
- Validation: no errors; one expected warning for mixed actions on GO:0051216 (UNDECIDED on the
  probable wrong-gene row, KEEP_AS_NON_CORE on the others).

### PR review fixes (2026-12-13)

- The UNDECIDED GO:0051216 row's reason now says its action deliberately differs from the other cartilage rows, because it is the only one whose gene attribution is in doubt.
