# neurog1 notes (DANRE, UniProtKB:O42606, ZFIN:ZDB-GENE-990415-174)

## 2026-12-13 session log

- Source files were prepared before this session: `neurog1-uniprot.txt` from the EBI Proteins API
  (rest.uniprot.org is blocked here), `neurog1-goa.tsv` from the repo's fetch_goa_data against
  QuickGO (39 rows), and a seeded stub review. fetch-gene was not re-run.
- Not every UniProt-cited PMID was in the cache. Fetched this session with `ai-gene-review fetch-pmid`:
  9409673, 9469669 (UniProt references), 21034732, 19020048, 28537554, 37944224 (Europe PMC searches).
- Europe PMC queries: `TITLE:(neurogenin1 OR neurog1 OR ngn1 OR "neurogenin 1") AND zebrafish`;
  `(neurog1 OR ngn1) AND zebrafish AND (statoacoustic OR "otic vesicle" OR "inner ear") AND (mutant OR morpholino)`;
  `(neurog1 OR ngn1) AND zebrafish AND "lateral line" AND (ganglion OR glia OR "hair cell")`;
  `(neurog1 OR ngn1) AND zebrafish AND (E-box OR "binding site" OR ChIP OR enhancer OR target)`.
- Full text cached: PMID:16549779, 17035528, 18716202, 19962310, 27387288, 28537554. All others
  are abstract-only.
- GO ids authored here were checked on QuickGO (labels current, none obsolete): GO:0000981, GO:0070888,
  GO:0005634, GO:0045944, GO:0045666, GO:0048663, GO:0061550, GO:1905275, GO:0048935, GO:0071542,
  GO:0030182, GO:1990791.
- `just phylo` cannot run here, so no IBA node placement was read. No IBA row was overruled.
- Paralog check: zath3 = neurod4 (PMID:12890499 and 21965609 call it "zath3" and "neurod4").
  ash1a = ascl1a. Papers on neurod1 (nrd) or mouse/chick Neurog1 were not used as evidence for
  this gene.

## Identity

- bHLH proneural gene related to Drosophila proneural genes
  [source: PMID:9409673 "Zebrafish neurogenin1 encodes a basic helix-loop-helix protein which shares structural and functional characteristics with proneural genes of Drosophila melanogaster"].
- UniProt function text is partly "by similarity" for the DNA-binding part
  [source: file:DANRE/neurog1/neurog1-uniprot.txt "Transcriptional regulator. Activates transcription by binding"];
  heterodimerization is by similarity only
  [source: file:DANRE/neurog1/neurog1-uniprot.txt "Efficient DNA binding requires dimerization with another bHLH"].
  PE level is 2 (transcript level).

## Molecular activity

- Ngn1 activates deltaA through three E-boxes (reporter evidence; no EMSA/ChIP seen in abstract)
  [source: PMID:21034732 "regulation of deltaA by one such proneural factor, Ngn1, requires three clustered E-box binding sites that act in a non-redundant manner"].
- Misexpression generates neurons [source: PMID:9409673 "Misexpression of neurogenin1 in the embryo results in development of ectopic neurons."]
  and HuC [source: PMID:9469669 "Injection of neurogenin mRNA into early stage zebrafish embryos induced ectopic expression of HuC."].
- Not found: direct DNA binding assay, ChIP, or a zebrafish E-protein partner. So I kept the MF at
  GO:0000981 and did not add an activator-specific MF term (GO:0001228) as NEW.

## Peripheral sensory neurons

- Rohon-Beard and DRG: [source: PMID:12015292 "inhibiting Ngn1 activity prevents Rohon-Beard cell formation but not formation of other primary neurons"];
  [source: PMID:12015292 "Ngn1 activity is also required for later development of dorsal root ganglion sensory neurons"].
- DRG fate switch to glia without Neurog1
  [source: PMID:19020048 "When Neurog1 function is blocked, either by neurog1 morpholino antisense oligonucleotide injection or in neurog1 mutants, GFP expression initiates in neural crest cells, although they fail to form DRG neurons."].
- Cranial ganglia: [source: PMID:12413897 "A single neurogenin gene, neurogenin1 (ngn1), is required for the development of all zebrafish cranial ganglia"];
  glia and neuromasts spared [source: PMID:12413897 "Lateral line sensory neuromasts develop independently of ngn1 function"].
- Statoacoustic ganglion: [source: PMID:12413897 "ngn1 is expressed in a subset of cells within the otic vesicle that will delaminate to form the octaval (statoacoustic) ganglion"];
  [source: PMID:17035528 "When neurog1 is knocked down, fewer neurons are formed"]; six1 acts upstream of neurog1 (same paper, full text).
  Pioneer neurog1+ cells ingress into the otic placode
  [source: PMID:28537554 "We identify pioneer cells expressing neurog1 outside the otic epithelium that migrate and ingress into the epithelialising placode to become the first otic neuronal progenitors."].
- Not required for MTN neurons [source: PMID:25179866 "neurogenin1 function is dispensable for MTN differentiation, unlike RB cells and all other sensory neurons"].

## Lateral line

- Mutants lack the PLL nerve [source: PMID:18716202 "we determined the polarities of hair cells in neurogenin1 mutant zebrafish, which lack the PLL nerve and possess supernumerary neuromasts"].
- Extra neuromasts are indirect, via glia
  [source: PMID:15677337 "Our results indicate that the development of these intercalary neuromasts occurs principally because of the absence of neural crest-derived peripheral glia"].
  This is why the "negative regulation of neurogenesis" rows are marked over-annotated while
  "neuromast development" is kept as non-core.
- PMID:17443814 (sox2 regeneration), PMID:20171200 (dermal control of neuromasts) and PMID:15097993
  (axon towing) do not mention neurog1 in their abstracts; the experiments could not be checked.

## CNS lineages

- Basal forebrain DA neurons (full text) [source: PMID:16549779 "Abrogation of Ngn1 activity by MO injection led to a severe loss of DA neurons in the ventral forebrain"];
  overexpression induces TH [source: PMID:16549779 "Overexpression of ngn1 is also sufficient to induce tyrosine hydroxylase expression in addition to the pan-neuronal marker Hu in nonneural ectoderm."].
- A11-type DA neurons [source: PMID:37944224 "both transcription factors are differentially required for the development of defined dopaminergic glutamatergic subpopulations in the zebrafish posterior tuberculum"].
  Comparator check for the NEW GO:0071542 row: otpa (IMP) and olig2 (IMP, IGI) carry it in zebrafish (QuickGO, goUsage=exact, taxon 7955).
- Olfactory with neurod4 [source: PMID:21965609 "the zebrafish Atonal genes neurogenin1 (neurog1) and neurod4 are redundantly required for development of both early-born olfactory neurons (EONs) and later-born olfactory sensory neurons (OSNs)"].
- Habenula with neurod4 (full text) [source: PMID:27387288 "HuC/D was not detected at 36 hpf in the habenulae of neurog1hi1059;neurod4 morphant embryos, confirming a requirement of Neurog1 and Neurod4 for habenular neurogenesis"].
- Epiphysis with ash1a [source: PMID:12702659 "We show that ash1a and ngn1 function in parallel redundant pathways to regulate neurogenesis downstream of flh."].

## Annotation-level observations

- PMID:19962310 (full text read) used ngn1 morphants only as hosts lacking somatosensory neurons
  [source: PMID:19962310 "we transplanted wildtype cells into neurogenin-1 morphants, which lack somatosensory neurons, generating zebrafish with a single trigeminal neuron"];
  the axon regeneration row describes the experimental tool, not a neurog1 function (MARK_AS_OVER_ANNOTATED).
- PMID:15590746 protein-binding rows: QuickGO by reference shows a reciprocal IPI panel among
  her5, her11, tp53, tbxta and neurog1 from this paper, so the tbxta partner is a deliberate curation,
  not a mapping slip. Both rows REMOVE under the protein-binding policy.
- GO:0007399 rows are split MODIFY (rows whose abstract names a specific process) / TOO_GENERAL
  (IEP row and the PMID:15097993 row, where the abstract gives nothing specific). The validator
  warns about this split; it is deliberate.
- Curation gaps (not knowledge gaps): no row yet for GO:0048890 lateral line ganglion development or
  GO:1903375 facioacoustic ganglion development; cranial ganglion development covers these.

## Could not verify

- Full text of the abstract-only papers, in particular PMID:15097993, 17443814, 20171200, 15659486.
- PANTHER tree placement of the seven IBA rows.
- Whether zebrafish Ngn1 binds DNA directly (only reporter evidence seen).

## 2026-12-13 changes after the second (independent) review

- GO:0048699 IMP (PMID:12015292) MODIFY: replaced GO:1990791 dorsal root ganglion development (organ-level,
  not under generation of neurons) with GO:0048935 peripheral nervous system neuron development; kept
  GO:1905275. Both checked in QuickGO as descendants of GO:0048699.
- GO:0007422 IMP (PMID:12413897) MODIFY to GO:0061550: reason now calls it a lateral refinement; QuickGO
  places cranial ganglion development under nervous system development, not under GO:0007422.
- GO:0061564 IBA: reason notes neurog1 is a seed of PTN000446010 with its own axon IMP rows, and why
  atoh1a's review of the same node is UNDECIDED.
- Description: rewrote the last sentence so Rohon-Beard and DRG neurons are stated as requiring neurog1.
- NEW GO:0048663: comparator check redone by term id in QuickGO; atoh1a/atoh1b/atoh7 carry it by IBA only;
  named mouse Ascl1 (IDA PMID:24243019; MGI IMP rows) and mouse Ptf1a (IDA PMID:16039563) as experimental
  same-role comparators.
