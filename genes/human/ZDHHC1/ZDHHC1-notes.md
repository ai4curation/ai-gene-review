# ZDHHC1 (Q8WTX9) review notes

Reviewed 2026-12-23 in the inflammasome batch: ZDHHC1 is the palmitoyltransferase that primes NLRP3 for trafficking
and NEK7-dependent activation. No provider deep-research file was present; PANTHER was unreachable, so there is no
`ZDHHC1-phylo.yaml` and no PAINT node placement is asserted.

## Two separable functions

1. **Acyltransferase.** NLRP3 is palmitoylated at two cysteines by ZDHHC1, which moves it between mitochondria, the TGN
   and endosomes to the MTOC where LATS1/2 and NEK7 finish the job [PMID:39173637]; Zdhhc1-deficient mice are protected
   from LPS-induced inflammation and mortality (same paper). NCDN is a further reported substrate (UniProt, by
   similarity to mouse Q8R0N9).
2. **Catalysis-independent STING activation.** [source: PMID:25299331 "ZDHHC1 constitutively associated with MITA/STING and mediates dimerization/aggregation of MITA/STING and recruitment of the downstream signaling components TBK1 and IRF3."]; Zdhhc1-null cells fail to respond to DNA but not RNA viruses, and Zdhhc1-null mice have higher HSV-1 brain
   titres and lethality. UniProt records this arm as activity-independent, so it is given its own `core_functions` entry
   with no molecular function attached.

## Calls that needed a judgement

- **`GO:0003677` DNA binding (NAS, PMID:10395086) REMOVED.** The 1999 paper is a sequence analysis of the then-new
  cysteine-rich domain; its only relevant sentence is a speculation, "possibly related to protein-protein or protein-DNA
  interactions". No binding is assayed, and the domain is now known to be the catalytic DHHC motif. A `WRONG_TERM` /
  DELETE_ROW source defect is filed to UniProt (cause SPECULATION_AS_ASSERTION, confidence PROBABLE), and the reference is
  marked MISCITED. This is a judgement the abstract alone can settle, per the "wrong reference" guidance: the paper
  predates any functional work on ZDHHC1 and nothing in the unread part could show DNA binding that twenty-five years of
  DHHC work has not.
- **Sixteen bare `GO:0005515` rows removed** with the partner named: STING1 from PMID:25299331, and fifteen HuRI
  yeast-two-hybrid partners (keratins, KRTAPs, CYSRT1, GOPC, MDFI, NOTCH2NLC) from PMID:32296183. The hair-keratin cluster
  is the usual Y2H sticky set; removal under the protein-binding policy does not dispute the measurements.
- **`GO:0070062` extracellular exosome (HDA, PMID:19056867) MARK_AS_OVER_ANNOTATED.** Mass-spectrometric detection in a
  1132-protein urinary exosome preparation; a four-pass ER/Golgi/endosome membrane enzyme in such a fraction says nothing
  about where it acts, but it may well be present, so over-annotated rather than removed.
- **ER rows ACCEPT, Golgi and endosome rows non-core.** Every source calls ZDHHC1 ER-associated; Golgi is directly seen
  (PMID:25299331) and endosome membrane comes from the mouse protein and the NCDN claim.
- **`GO:0016409` (2 rows) TOO_GENERAL** against accepted `GO:0019706`.
- **`GO:0006612` protein targeting to membrane (IBA) kept as non-core** — the enzyme contributes the modifying step, not
  the transport, and the node was not read.
