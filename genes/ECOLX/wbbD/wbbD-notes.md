# wbbD (Q03084, UDP-Gal:GlcNAc-PP-undecaprenol beta-1,3-galactosyltransferase, E. coli O7:K1) notes

## Session 2026-12-19: new review, RHEA:36747 backing

### Backer choice

Q03084 is the entry named in the staged SSSOM comment for RHEA:36747 and is the
right backer: the reaction is in CC CATALYTIC ACTIVITY with experimental
evidence from two papers (`Evidence={ECO:0000269|PubMed:15625181,
ECO:0000269|PubMed:18536883}`), the EC number on the DE line carries the same
two citations, and the entry is PE1. WbbD is a single-subunit GT-2 enzyme: no
SUBUNIT line, no complex partner, and the activity was assayed in membrane
preparations and traced to this gene by mutant complementation, so the entry
carries the activity alone.

Folder: the entry's ID line is `WBBD_ECOLX`, with OS "Escherichia coli" and
NCBI_TaxID 562 (not one of the strain-specific E. coli proteomes), so the review
lives in `genes/ECOLX/`, beside the other ECOLX entries, rather than in
`genes/ECOLI/`.

### Deep research

`just deep-research ECOLX wbbD --provider perplexity` is unavailable in this
environment (the provider is not registered), so no deep-research file exists.
The review is built from the UniProt record (fetched 2026-12-19) and the cited
papers, all cached abstract-only. Nothing was fabricated in place of the
missing provider output.

### Biology

- Reaction: [source: file:ECOLX/wbbD/wbbD-uniprot.txt "Reaction=N-acetyl-alpha-D-glucosaminyl-di-trans,octa-cis-undecaprenyl diphosphate + UDP-alpha-D-galactose = beta-D-Gal-(1->3)-alpha-D-GlcNAc-di-trans,octa-cis-undecaprenyl diphosphate + UDP + H(+);"] (RHEA:36747, EC 2.4.1.303).
- Function: [source: file:ECOLX/wbbD/wbbD-uniprot.txt "Catalyzes the addition of Gal, the second sugar moiety of the O7-antigen repeating unit, to GlcNAc-pyrophosphate-undecaprenol."]
- Direct assay and linkage: [source: PMID:15625181 "The galactosyltransferase catalyzed the transfer of Gal from UDP-Gal to the GlcNAc residue of a GlcNAc-pyrophosphate-lipid acceptor."] and [source: PMID:15625181 "followed by HPLC and NMR analyses, revealed a disaccharide with the structure Gal beta1-3GlcNAc."]
- Genetics: [source: PMID:15625181 "A mutant strain with a defective wbbD gene was unable to form O7 LPS and lacked this specific galactosyltransferase activity."] The
  normal phenotype was restored by the cloned gene.
- Acceptor specificity: [source: PMID:18536883 "The enzyme utilizes undecaprenol-pyrophosphate-GlcNAc as a natural acceptor substrate, but can also transfer Gal to GlcNAcalpha-PO(3)-PO(3)-(CH(2))(11)-O-phenyl (GlcNAc-PP-PhU)."]
  and [source: PMID:18536883 "The results indicate that the bacterial WbbD enzyme has a distinct specificity for GlcNAc-PP-lipid, and that WbbD recognition of its acceptor substrate is very different from that of the ubiquitous mammalian beta4-galactosyltransferase I."] This is why the proposed term is
  acceptor-specific rather than a generic GlcNAc beta-1,3-galactosyltransferase
  term: analogues without the pyrophosphate or the lipid are not substrates and
  do not bind.
- Metal and pH: Mn(2+) with ECO:0000269, "Can also use other divalent metal
  cations", optimum pH 7. No metal-binding site is annotated, so no manganese
  ion binding row is added; raised as a question instead.
- Location: [source: file:ECOLX/wbbD/wbbD-uniprot.txt "SUBCELLULAR LOCATION: Cell inner membrane"], Peripheral membrane protein, [source: file:ECOLX/wbbD/wbbD-uniprot.txt "Cytoplasmic side"], all ECO:0000269 PubMed:15625181. There is no
  transmembrane segment in the record.
- Family: glycosyltransferase family 2 (ECO:0000305), CAZy GT2, InterPro
  IPR001173. That signature has no InterPro2GO mapping (checked in
  `rules/arba/_interpro2go.txt`: no IPR001173 line), which is why GOA has no
  molecular-function row for this protein at all.

### Related reviews checked

- genes/PSEAE/wbpL, wbpI, wbpA, wbpD, wbpE (Pseudomonas O-antigen biosynthesis).
  Those reviews accept GO:0009243 O antigen biosynthetic process and accept the
  plasma membrane row where the enzyme is membrane-associated. This review keeps
  GO:0009243 ACCEPT for consistency; it differs on the location row only because
  this entry's UniProt record states the cytoplasmic side explicitly, which the
  wbp entries do not, and the reason says so.
- genes/ECOLI/rfbA-rfbD (the E. coli dTDP-rhamnose pathway feeding the same
  class of repeat units) were read for terminology; no shared terms needed
  alignment.

### GOA rows (2) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005886 plasma membrane | IEA SubCell | MODIFY to GO:0009898 cytoplasmic side of plasma membrane |
| GO:0009243 O antigen biosynthetic process | IEA UniPathway | ACCEPT (core process) |

NEW row: GO:0048531 beta-1,3-galactosyltransferase activity (IDA) — the review
needs an existing MF term because GOA has none, and the linkage was determined
experimentally. The proposed acceptor-specific term would be its child.

No source defects: the two electronic mappings in the set (SubCell SL-0037 and
UniPathway UPA00281) are both correct, and the missing MF row is an absent
InterPro2GO mapping rather than a wrong one. A mapping request for IPR001173
would be inappropriate anyway: GT-2 is a fold-level family covering many
different sugar transfers.

### Gap check: is there a GO term for RHEA:36747?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every
`[Term]` stanza (stanza-aware Python grep; obo-grep.pl not installed here).

| query | hits |
|---|---|
| `RHEA:3674[7-9]\b\|RHEA:36750\b` (RHEA:36747 and its directional children) | 0 |
| `EC:2\.4\.1\.303\b` | 0 |
| `diphosphoundecaprenol` | 5 (GO:0047244, GO:0047245, GO:0047360, GO:0050511, GO:0051991 — other sugars onto the same carrier) |
| `GlcNAc-diphospho\|glucosaminyl-di.*undecaprenyl` | 8, all dolichol-linked N-glycan mannosyltransferases |
| `name: .*beta-1,3-galactosyltransferase` | 4 (GO:0010488, GO:0016263, GO:0047240, GO:0048531) |
| `name: .*galactosyltransferase.*(undecaprenyl\|lipid)` | 0 |
| `^is_a: GO:0048531\b` (existing children of the proposed parent) | 3 (GO:0008499, GO:0016263, GO:0047240) |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |

Conclusion: no GO term exists for RHEA:36747. The nearest existing term,
GO:0008499 N-acetyl-beta-D-glucosaminide beta-(1,3)-galactosyltransferase
activity, has a different acceptor (any N-acetyl-beta-D-glucosaminide, not a
GlcNAc alpha-linked to undecaprenyl pyrophosphate), and the specificity study
shows the two acceptor classes are not interchangeable for this enzyme.

### Proposal

`UDP-Gal:alpha-D-GlcNAc-diphosphoundecaprenol beta-1,3-galactosyltransferase
activity` (the name in the staged SSSOM comment and in EC 2.4.1.303), parent
GO:0048531 beta-1,3-galactosyltransferase activity, exactMatch RHEA:36747 and
EC:2.4.1.303. Parent checked in the snapshot: GO:0048531 is_a GO:0008378
galactosyltransferase activity, which is_a GO:0016758 hexosyltransferase
activity, which is_a GO:0016757 glycosyltransferase activity, which is_a
GO:0016740 transferase activity, which is_a GO:0003824 catalytic activity.
Nothing would be wrongly inherited. The new term sits beside the three existing
acceptor-specific children of GO:0048531. Definition written in the RHEA
left-to-right direction; the entry has no PhysiologicalDirection line. Naming:
Rhea's "N-acetyl-alpha-D-glucosaminyl-di-trans,octa-cis-undecaprenyl
diphosphate" is the same species the papers call "GlcNAc-PP-lipid" and EC and
UniProt call "alpha-D-GlcNAc-diphosphoundecaprenol"; the proposed name follows
EC, the definition follows Rhea, and the difference is recorded in the
justification.
