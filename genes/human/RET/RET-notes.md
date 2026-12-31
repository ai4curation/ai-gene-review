# RET (proto-oncogene tyrosine-protein kinase receptor Ret) review notes

## Literature search scope

No provider deep-research file exists for RET in this campaign; the notes below are
my own. Sources read (2026-12-11): every PMID cited in RET-goa.tsv as cached in
publications/ (abstract-only for most; full text for PMID:24560924, 31535977,
21357690, 23382219, 35044719, 39009827, 25416956), plus two mouse papers behind
ISS rows, fetched for this review: PMID:17322904 (Peyer's patch) and PMID:20237269
(nociceptors). PubMed E-utilities was used to resolve the titles of those two
papers. I did not run a broader literature search: RET biology is extensively
established and the GOA rows already cite the key primary papers.

## Key facts with provenance

- RET is a receptor tyrosine kinase activated by GDNF-family ligands only together
  with GPI-anchored co-receptors: GDNF/GFRalpha1, NRTN/GFRalpha2, ARTN/GFRalpha3 and
  GDF15/GFRAL [source: PMID:31535977 "Here, we report cryo-EM structures of the extracellular region ternary complexes of GDF15/GFRAL/RET, GDNF/GFRα1/RET, NRTN/GFRα2/RET and ARTN/GFRα3/RET."].
- Ligand recognition is composite: GFRalpha1 makes the key contacts and GDNF only a
  few direct ones [source: PMID:25242331 "The GFRα1-mediated contacts are crucial, particularly close to the invariant RET calcium-binding site, whereas few direct contacts are made by GDNF"]. So the ligand-binding claim belongs mainly to the
  co-receptor, but RET does contact GDNF directly [source: PMID:10545102 "several GDNF mutants deficient in GFRalpha1 binding retained the ability to bind and activate c-Ret at normal levels"].
- RET binds Ca2+ directly in its cadherin-like domains, needed for folding and GDNF
  binding [source: PMID:11445581 "RET, but not GFRalpha1, was found to bind Ca(2+) directly."].
- GDF15 signalling requires GFRAL plus RET [source: PMID:28846099 "GFRAL requires association with the coreceptor RET to elicit intracellular signaling in response to GDF15 stimulation"].
- Other roles: enteric nervous system (Hirschsprung disease loss-of-function
  mutations [PMID:8114939]), MEN2 gain of function [PMID:7824936], Peyer's patch
  organogenesis in mouse [PMID:17322904], nociceptor survival in mouse
  [PMID:20237269], caspase-cleaved ectodomain as cadherin accessory in sympathetic
  neurons [PMID:21357690].

## Review decisions worth flagging

- GOA uses GO:0004714 for RET; there is no ligand-named RTK term for RET (GO:0016167
  GDNF receptor activity is on the GFRalpha co-receptors). No receptor-term change.
- Protein binding to GDNF rows: MODIFY to growth factor binding (RET contacts GDNF in
  the ternary complex). GFRAL rows: MODIFY to co-receptor binding.
- ISS rows from mouse Artn (Q9Z0L2) to human RET: the WITH/FROM is the ligand, not a
  RET homolog. Peyer's patch row kept (the term holds for RET via the mouse Ret row);
  lymphocyte migration row removed. Source defects to UniProt.
- GO:0045893 positive regulation of transcription (ISS/IEA from mouse Ret, PMID:17047028):
  in that paper Pax2 activates the Ret promoter; Ret is the target. Removed, with a
  source defect on the mouse source row.
- GO:0033630 is obsolete (replaced_by GO:0045785); marked over-annotated.
- GO:0043235 IDA from PMID:23382219 (MGI batch over SNX17/SNX27 cargos): UNDECIDED,
  as for other RTKs in the corpus.
