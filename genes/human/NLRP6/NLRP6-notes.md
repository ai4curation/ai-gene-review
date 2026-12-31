# NLRP6 (human, UniProt P59044) — review notes

Curation journal for `NLRP6-ai-review.yaml`. Status DRAFT. All 69 GOA rows reviewed, covering 33
distinct GO terms, plus one proposed `NEW` row; every row carries its own review block and rows
sharing a term share a verdict.

## What the gene is

NLRP6 (PYPAF5, NALP6) is a cytosolic pattern recognition receptor of the NLRP family: pyrin domain
(1–103), NACHT ATPase (196–513) with winged-helix and helical extensions, C-terminal leucine-rich
repeats, and an intrinsically disordered poly-lysine stretch between the pyrin and NACHT domains
(human K352–356; mouse K350–354) [source: file:human/NLRP6/NLRP6-uniprot.txt "The poly-Lys disordered region (352-356) mediates the formation of liquid-liquid phase separation (LLPS), an essential step for nucleation and formation of the NLRP6 inflammasome complex"]. It senses lipoteichoic acid from
Gram-positive cell walls [source: PMID:30392956 "We find that lipoteichoic acid (LTA), a molecule produced by Gram-positive bacteria, binds and activates NLRP6."] and viral double-stranded RNA, the latter with
the helicase DHX15 [source: PMID:34161762 "Mechanistically, DHX15 interacts with NLRP6 to trigger NLRP6 inflammasome assembly and activation for inducing IL-18 secretion in IECs."].

The mechanism that distinguishes NLRP6 from other sensors is ligand-driven phase separation
[source: PMID:34678144 "NLRP6 undergoes liquid-liquid phase separation (LLPS) upon interaction with double-stranded RNA (dsRNA) in vitro and in cells, and an intrinsically disordered poly-lysine sequence (K350-354) of NLRP6 is important for multivalent interactions, phase separation, and inflammasome activation"]. Within the condensate the pyrin domain polymerises
[source: PMID:30674671 "We show that NLRP6 PYD alone is able to self-assemble into filamentous structures accompanied by large conformational changes and can recruit the ASC adaptor using PYD-PYD interactions."] and ASC recruitment solidifies it [source: PMID:34678144 "Recruitment of ASC via helical assembly solidifies NLRP6 condensates, and ASC further recruits and activates caspase-1."]. In human
barrier cells the effector is often caspase-4 [source: PMID:33377178 "After LPS priming, cytosolic Streptococcus mutans LTA triggered NLRP6-caspase 4 inflammasome activation."], while mouse
macrophages recruit caspase-11 and caspase-1 [source: PMID:30392956 "In response to cytosolic LTA or infection with Listeria monocytogenes, NLRP6 recruited caspase-11 and caspase-1 via the adaptor ASC."].

## Sources read

- `NLRP6-uniprot.txt` (P59044): FUNCTION, SUBUNIT, SUBCELLULAR LOCATION, ALTERNATIVE PRODUCTS, TISSUE
  SPECIFICITY, INDUCTION, DOMAIN, PTM, feature table and family cross-references. DE names, keywords
  and `DR GO` lines are not cited as support anywhere.
- `publications/PMID_*.md` for all seven PMIDs cited by GOA rows. Four have full text cached
  (30392956, 30674671, 31932628, 34161762, 34678144); 12387869 and 33377178 are abstract-only, and
  each `reference_review` says so.
- The rat entry Q63035 was read from UniProt's REST service for the ortholog-transfer rows, and the
  mouse donor Q91WS2 identified, but neither donor's own annotations nor PMID:18413781 were read.
- Related reviews at HEAD (`genes/human/NLRP1`, `NLRP3`, `PYCARD`, `CASP1`, `GSDMD`, and
  `genes/mouse/Nlrp3`, `Casp1`) were consulted for consistency on shared terms.

## Calls worth recording

- **Vasopressin receptor activity (GO:0005000) and its GPCR pathway row.** Human NLRP6 carries
  `GO:0005000` twice (ISS from rat Q63035, and IBA at an NLRP node whose only extant seed is the same
  rat gene) and `GO:0007186` by automatic mapping from it. The rat entry's alternative name
  "Angiotensin II/vasopressin receptor" comes from a report of two overlapping genes at the Nalp6
  locus; the protein has no transmembrane architecture and everything assayed is cytosolic sensing.
  The ISS row and the derived pathway row are REMOVEd with a `WRONG_TERM` source defect
  (`PROBABLE`, `DELETE_ROW`, resource UNIPROT) that says plainly the rat paper was not read. The IBA
  row is **UNDECIDED, not removed**: overruling it means arguing with a PAINT node placement, and
  `data.pantherdb.org` is unreachable here, so `just phylo` could not be run. Its
  `propagation_review` records both sources as unresolved or weak rather than asserting a placement.
- **`GO:0042277` peptide binding (IBA)** shares that seed set and no peptide ligand is known for any
  NLRP6 orthologue, so it is UNDECIDED on the same grounds.
- **Membrane locations.** `GO:0005886` plasma membrane and `GO:0031965` nuclear membrane arrive twice
  each (UniProt subcellular keyword mapping, curator transfer) and both trace to the same rat
  observation; the human statements are flagged `{ECO:0000250|UniProtKB:Q63035}`. Both are
  MARK_AS_OVER_ANNOTATED, not REMOVE, since the rat data itself was not read.
- **Lipopolysaccharide binding (GO:0001530)** is KEEP_AS_NON_CORE: the binding was measured directly
  on purified protein, but UniProt cautions that "LPS is probably not a major activator of the NLRP6
  inflammasome".
- **Cytoplasm** rows are TOO_GENERAL under the cytoplasm policy (cytosol is asserted with
  `is_active_in` on direct rows, and the condensate `GO:0043228` is accepted); both cytoplasm rows are
  propagated, so MODIFY does not apply.
- **`GO:0007165` signal transduction** (ARBA) is TOO_GENERAL against a proposed `NEW`
  `GO:0002221` pattern recognition receptor signaling pathway row. Participation test: NLRP6 performs
  the first step of that pathway itself. Comparator: human NLRP1 carries `GO:0002221` (NAS,
  PMID:22258606), so the term is used for sensors of this family.
- **NF-kappaB direction conflict.** `GO:0043124` (negative regulation, Compara from mouse) is kept as
  non-core, with the opposite human result recorded [source: PMID:12387869 "Co-expression of PYPAF5 with ASC results in a synergistic activation of NF-kappaB and the recruitment of PYPAF5 to punctate structures in the cytoplasm."]. Raised as a question rather than resolved.
- **Compara transfers from mouse Q91WS2** (eighteen rows) are kept as peripheral with the doubt
  stated: the donor annotations were not read, so none is accepted as an established human function
  and none is removed.

## Limits of this review

- No provider deep research file exists for this gene and none was generated.
- No PANTHER tree: `data.pantherdb.org` is blocked, so `NLRP6-phylo.yaml` does not exist, no node
  placement is asserted and no IBA row is overruled.
- The mouse (Q91WS2) and rat (Q63035) donor annotations behind the ISS and Compara rows were not read.
