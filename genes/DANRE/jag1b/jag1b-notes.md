# Notes for DANRE jag1b (Q90Y54, JAG1B_DANRE)

## 2026-12-13 first review

### How the source files were made

- `jag1b-uniprot.txt`: UniProt flat file for Q90Y54 from the EBI Proteins API
  (`https://www.ebi.ac.uk/proteins/api/proteins/Q90Y54`, flat-file format), entry version 158
  (04-NOV-2026), because rest.uniprot.org is blocked here. Swiss-Prot reviewed, PE 2
  (transcript level); the FUNCTION and plasma-membrane lines are "By similarity" to human JAG1
  (P78504).
- `jag1b-goa.tsv`: written by the repo's own `fetch_goa_data` against QuickGO (44 rows).
- The stub review and the publication caches for every PMID in those two files were made before
  this session. `just fetch-gene` was not re-run. Re-run it on a normal machine before merge.
- Not possible here: `just phylo` (PANTHER bundle host blocked) and the `--terms` ontology check.
  Every GO id I wrote (core functions, replacement terms) was checked against QuickGO
  (label, aspect, not obsolete) on 2026-12-13. Ancestor checks for the TOO_GENERAL and MODIFY
  calls were done with the QuickGO `ancestors?relations=is_a,part_of` endpoint:
  - GO:0035622 intrahepatic bile duct development has ancestors GO:0001889 liver development and
    GO:0061008 hepaticobiliary system development.
  - GO:0042472 inner ear morphogenesis has ancestors GO:0090596 sensory organ morphogenesis,
    GO:0048568 embryonic organ development and GO:0048598 embryonic morphogenesis.
  - GO:0048752 semicircular canal morphogenesis has ancestor GO:0035239 tube morphogenesis.
  - GO:0060117 auditory receptor cell development has ancestors GO:0048666 neuron development,
    GO:0042491 inner ear auditory receptor cell differentiation and GO:0009913 epidermal cell
    differentiation.
  - GO:0007219 Notch signaling pathway has ancestor GO:0007154 cell communication.
  - GO:0031017 exocrine pancreas development has ancestor GO:0031016 pancreas development.
- Molecular-function convention: human JAG1 (P78504) carries GO:0005112 Notch binding by IPI and
  IBA in QuickGO; there is no separate "Notch receptor ligand activity" term (QuickGO search
  "notch ligand" returns Notch binding, receptor ligand activity and process terms only).

### Literature search

Europe PMC query `(jag1b OR "jagged1b" OR "jagged 1b") AND zebrafish` (160 hits, 2026-12-13),
plus narrower queries adding `joint`, `kidney OR pronephros` and
`notochord OR "neural progenitor" OR hematopoietic`. Papers read for this review are the 15
GOA-cited PMIDs plus PMID:31790396, PMID:20680491 and PMID:34569629 (fetched with
`fetch-pmid`). Full text cached for PMID:20431122, 23052906, 27058748, 28974684, 34962934,
36578958, 37255715, 31790396 and 34569629; the others are abstract-only.

### Protein

- 1213 aa type I transmembrane Notch ligand of the Jagged/Serrate family: signal peptide 1-26,
  extracellular 27-1064 with MNNL, DSL (182-226) and EGF-like repeats, TM 1065-1087,
  cytoplasmic tail 1088-1213 (UniProt FT, sequence analysis). One of two zebrafish
  co-orthologues of human JAG1 [source: PMID:23008514 "The two orthologues to the single jagged1 gene (JAG1) in humans, jag1a and jag1b"].
- No direct binding assay with a zebrafish Notch receptor has been published that I found. The
  b1105 nonsense allele truncates in the DSL domain [source: PMID:20431122 "The jag1b b1105 mutation converts tryptophan 223 to a premature stop codon, truncating the Jag1b protein within the extracellular DSL domain required for Notch binding"].

### Craniofacial (dorsal/ventral patterning of the pharyngeal arches)

- Zuniga et al. 2010 [source: PMID:20431122 "we identified a loss-of-function mutation in jagged 1b ( jag1b ) that results in dorsal expansion of ventral gene expression and partial transformation of the dorsal hyoid skeleton to a ventral morphology"]; acts through Notch2 and hey1
  [source: PMID:20431122 "We further show that jag1b is expressed specifically in dorsal skeletal precursors, where it acts through the Notch2 receptor to activate hey1 expression."];
  necessary and sufficient [source: PMID:20431122 "we conclude that Jag1b is both necessary and sufficient for dorsal skeletal morphology in the hyoid and, to a lesser extent, the mandibular arches."]; cell autonomy within neural crest by transplantation [source: PMID:20431122 "We therefore conclude that Jag1b and Notch2 function predominantly in CNCCs, and not in the surrounding endoderm or ectoderm, to pattern the dorsal facial skeleton."]; antagonism with Edn1
  [source: PMID:20431122 "reduction of Jag1b or Notch2 function partially rescues the ventral defects of edn1 mutants"].
- Jaw-joint relevance is indirect: the joint marker bapx1 (nkx3.2) expands dorsally in mutants
  [source: PMID:20431122 "The expression of the mandibular joint marker bapx1 was also expanded dorsally in jag1b b1105 mutants and lost in JAG1-misexpression embryos"], and the jaw joint is lost on
  human JAG1 misexpression (gain of function). No paper shows a jag1b loss-of-function joint
  defect, so I did not add a joint-formation term.
- Barske et al. 2016 [source: PMID:27058748 "In jag1b mutants, barx1 expression expands into the dorsal-posterior regions of both the first and second arch"]; Jagged-Notch acts upstream of
  barx1 [source: PMID:27058748 "indicating that Jagged-Notch signaling functions largely upstream of barx1 and not vice versa."].
- Stenzel et al. 2022: her6/her9 act downstream [source: PMID:36578958 "her9 also functions redundantly with her6 downstream of Jagged1b-induced Notch activation during dorsoventral craniofacial patterning."].
- Sucharov et al. 2019: jag1b dosage modifies mef2ca penetrance [source: PMID:31790396 "Removing functional copies of jag1b decreased mef2ca mutant penetrance."].

### Liver, biliary and pancreas

- Lorent et al. 2004 (MO, compound knockdowns; abstract only) [source: PMID:15509774 "Compound jagged and notch gene knockdowns alter zebrafish biliary, kidney, pancreatic, cardiac and craniofacial development"]. Zuniga 2010 did not reproduce the ventral cartilage MO phenotype in the mutant
  [source: PMID:20431122 "Contrary to previous jag1b -MO studies ( Lorent et al., 2004 ), we observed no defects in the ventral Ch, Sy and M cartilages or in the Br bone in jag1b b1105 larvae."].
- Zhang et al. 2017 (mutants, jag1b;jag2b) [source: PMID:28974684 "jagged1b (jag1b) and jagged2b (jag2b) exhibit a complete loss of canonical Notch activity and duct cells within the liver and exocrine pancreas, whereas hepatocyte and acinar pancreas development is not affected"]; the
  ligand acts non-autonomously from endoderm [source: PMID:28974684 "wild-type endoderm cells within the liver and pancreas can rescue Notch activity and duct lineage specification in adjacent cells lacking jag1b and jag2b expression"].
- Zhao et al. 2022: jag1b;jag2b cholestasis model, IHD regeneration when Jagged returns
  [source: PMID:34569629 "cholestasis due to developmental loss of IHD cells can be consistently phenocopied in zebrafish with compound jagged1b and jagged2b mutations or knockdown."].
- Bai et al. 2023 (MO) [source: PMID:37255715 "found these ducts were significantly reduced in both jag1a and jag1b morphants compared with the embryos injected with control MO"].
- Yee et al. 2005 (abstract) [source: PMID:15963491 "analyses of mind bomb mutants and jagged morpholino-injected larvae suggest that Notch signaling principally regulates ductal differentiation of bipotential exocrine progenitors."].

### Inner ear

- Schibler & Malicki 2007 screen (abstract only; jj59 allele later shown to be jag1b
  [source: PMID:23052906 "In accordance with ZFIN conventions, these alleles are now lmx1b jj410 , jag1b jj59 and cdh23 nl9 ."]).
- Obholzer et al. 2012 [source: PMID:23052906 "Using BSFseq we discovered that mutations in lmx1b and jagged1b cause abnormal ear morphogenesis."].
- Ma & Zhang 2015 (abstract only) [source: PMID:25617438 "Thus, Jag1b uses two distinct mechanisms to form three sensory cristae in zebrafish."]. Cristae hair cells are vestibular; the GO rows say
  "auditory receptor cell". The curators saw the full text, so I kept the rows and raised a
  question.

### Other tissues

- Thyroid [source: PMID:23008514 "Both jag1a and jag1b morphants, as well as jag1b mutant fish line, display thyroid hypoplasia and impaired T(4) production"]; [source: PMID:26760175 "In zebrafish, the knock-down of jag1a/b expression causes a primary thyroid defect"].
- Epidermal mucous cells [source: PMID:34962934 "agr2+ EMC numbers were diminished in jag1a morphants, jag1b mutants, jag2a mutants and dlc morphants, but not jag2b mutants."].
- Fin regeneration (abstract does not name jag1b; the GOA row cites a jag1b morpholino, which I
  could not check in full text) [source: PMID:23344707 "Chemical inhibition or morpholino-mediated knockdown of Notch signalling impairs fin regeneration via decreased proliferation"].
- CNS neural progenitors (MO, abstract only; not in GOA) [source: PMID:20680491 "In Jagged2 and Jagged1b knock-down embryos, the overall rate of cell division dramatically decreased, and the ectopic VeMe neurons were generated."]. Not proposed as NEW: morpholino-only and shared with jag2.
- Expression [source: PMID:15830385 "Coexpression is limited, however, to the notochord and lens (jagged1a and jagged1b) and to the otic vesicle and pronephros (jagged1b and jagged2)."].

### Decisions

- Core: Notch binding (IBA/IEA), Notch signaling pathway (IEA, supported by zebrafish genetics),
  plasma membrane, dorsal/ventral pattern formation of the pharyngeal-arch skeleton, intrahepatic
  bile duct development (duct lineage specification).
- MODIFY: liver development -> intrahepatic bile duct development (the row's own paper is about
  biliary development); pancreas development -> exocrine pancreas development (the row's own
  paper is about exocrine ductal differentiation).
- TOO_GENERAL: membrane x2, cell communication, sensory organ morphogenesis, embryonic organ
  development, embryonic morphogenesis, tube morphogenesis, neuron development (each entailed
  by a kept, more specific row; ancestry checked above).
- No NEW rows: Notch signalling and duct development are already carried; joint formation and
  neural progenitor maintenance lack mutant evidence on jag1b.

### Validation (2026-12-13)

- `ai-gene-review validate --verbose`: valid, no warnings (the only message seen was uv's own
  `UV_NATIVE_TLS` deprecation notice, an environment setting, which disappears with it unset).
- `backfill-record-sections` added `record_section` to 8 UniProt quotes; nothing mismatched.
- `validate_pmid_references.py` on this folder: nothing to check ("No pathway markdown files").
- Every `[source: PMID:n "..."]` quote in this notes file was checked as a whitespace-normalised
  substring of its `publications/` cache.

## Second review fixes (2026-12-13)

- GO:1904888 IMP PMID:27058748: KEEP_AS_NON_CORE -> MODIFY to GO:0048703; its evidence is dorsal
  first- and second-arch skeleton (palatoquadrate truncation, smaller dorsal cartilage domains).
- GO:1904888 IGI PMID:36578958: also MODIFY to GO:0048703, so the two rows on the term agree; the
  elements scored (dysmorphic foramen, reduced posterior palatoquadrate, small opercle) are arch
  skeleton too.
- GO:0048703 added to the dorsal/ventral patterning core function. Skeletal tissue rows
  (GO:0060351) were already KEEP_AS_NON_CORE.
