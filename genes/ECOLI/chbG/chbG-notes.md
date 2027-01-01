# chbG (P37794, b1733, ydjC) notes

## 2026-12-09 review session

Deep research: the perplexity provider could not run in this session (no key;
client not resolvable offline); no provider file exists. The primary paper
PMID:22797760 (J Bacteriol) is abstract-only in the cache, and PMC returned no
full text (publisher does not release XML). The review rests on that abstract,
PMID:9405618 (abstract) and the curated UniProt record, whose catalytic
activities cite PMID:22797760 with ECO:0000269.

### Function
- chb operon (chbBCARFG) is the E. coli system for N,N'-diacetylchitobiose
  [source: PMID:9405618 "wild-type Escherichia coli can grow on the chitin disaccharide, N,N'-diacetylchitobiose (GlcNAc)2, as the sole source of carbon"].
- ChbG is a monodeacetylase "essential for growth on the acetylated chitooligosaccharides chitobiose and chitotriose but is dispensable for growth on cellobiose and chitosan dimer" [PMID:22797760].
- Metal-binding active site validated by mutagenesis [source: PMID:22797760 "The predicted active site of the enzyme was validated by demonstrating loss of function upon substitution of its putative metal-binding residues that are conserved across the YdjC family of proteins."].
- Deacetylation of the PTS-phosphorylated sugars is needed for ChbR induction and
  for ChbF hydrolysis [source: PMID:22797760 "deacetylation of chitobiose-6-P and chitotriose-6-P is necessary for their recognition by ChbR as inducers"].
- UniProt (curated): removes one acetyl group from chitobiose-6-P to give
  monoacetylchitobiose-6-P (RHEA:35083), and also acts on free chitobiose
  (RHEA:27469, EC 3.5.1.105). Cytoplasmic (ECO:0000269 PubMed:22797760).

### Regiochemistry and GO:0052773
- RHEA:35083 product is N'-monoacetylchitobiose-6'-phosphate: the acetyl stays on
  the primed (non-reducing, phosphorylated) residue, so ChbG removes the acetyl of
  the reducing-end GlcNAc. Same regiochemistry as RHEA:27469 (product
  GlcNAc-beta(1->4)-GlcN), which is GO:0036311 chitin disaccharide deacetylase
  activity (EC 3.5.1.105).
- GO:0052773 diacetylchitobiose deacetylase activity is now defined with
  RHEA:62168 / EC 3.5.1.136, product GlcN-beta(1->4)-GlcNAc, i.e. the non-reducing
  end deacetylase (archaeal type). The EcoCyc IDA row (2021) to GO:0052773 therefore
  names the opposite regiochemistry from the reaction UniProt curated from the
  same paper. Without the full text I cannot see which product the paper
  determined; UniProt's curators did read it and assigned EC 3.5.1.105. Recorded
  as MODIFY to GO:0036311 with a SUSPECTED source-defect CHECK, not a removal.

### GO term gap (RHEA:35083)
Searched go-ontology master `src/ontology/go-edit.obo` (copy of origin/master
1fa35227b, 2026-12-08) with a stanza-aware awk search (`stanza_grep.sh REGEX FILE`):

| query | hits |
|---|---|
| `RHEA:35083` | none |
| `chitobiose-6\|chitobiose 6\|6'-phosphate.*chitobiose\|monoacetylchitobiose` | GO:0090562 (a PTS transporter that produces the 6'-phosphate; not a deacetylase) |
| `chitobiose` | 15 terms; the deacetylases are GO:0036311 and GO:0052773, both defined on non-phosphorylated N,N'-diacetylchitobiose |
| positive control `RHEA:27469` (ChbG's other reaction) | GO:0036311 chitin disaccharide deacetylase activity |
| positive control `EC:3\.5\.1\.105` | GO:0036311, GO:0052773 |

Conclusion: no GO term for the phosphorylated-substrate reaction. Proposed:
"diacetylchitobiose-6-phosphate deacetylase activity", parent GO:0016811 (see
the 2026-12-09 revision below; the first draft used GO:0019213).

### Annotation decisions
- deacetylase activity IBA and IMP: ACCEPT (see revision below; an early draft
  had the IMP row as MODIFY).
- GO:0016811 IEA: TOO_GENERAL (GO:0036311 accepted and is_a GO:0016811).
- GO:0036311 IEA and EXP: ACCEPT.
- GO:0052773 IDA: MODIFY to GO:0036311 (lateral regiochemistry correction).
- diacetylchitobiose catabolic process (IBA, IEA, IMP): ACCEPT.
- polysaccharide catabolic process (IEA, IPR022948 InterPro2GO) and chitin
  catabolic process (IEA, UniPathway): MARK_AS_OVER_ANNOTATED; ChbG acts on di- and
  trisaccharides, E. coli K-12 grows on chitobiose, and neither term's input
  (polysaccharide, chitin polymer) is ChbG's substrate.
- carbohydrate metabolic process (IEA, IPR011330): KEEP_AS_NON_CORE; not entailed
  by GO:0052777 in the ontology (that term sits under carbohydrate derivative
  catabolism), and the fold-level mapping supports nothing narrower.
- cytoplasm (IEA, EXP): ACCEPT (bacterium; informative).

## 2026-12-09 revision after PR 8020 review

- Ontology check of GO:0019213 vs GO:0016811 (reasoned go.db snapshot plus
  go-edit.obo master 1fa35227b): GO:0036311 is_a* GO:0016811 = true, is_a*
  GO:0019213 = false; GO:0052773 likewise (GO:0016811 true, GO:0019213 false).
  GO:0019213 deacetylase activity sits only under GO:0160215 deacylase activity.
- Proposed parent moved from GO:0019213 (the staged broader term) to GO:0016811,
  so the new term sits with its two sibling chitobiose deacetylase terms.
- Row actions made consistent on ontology grounds only: GO:0016811 is TOO_GENERAL
  because the asserted GO:0036311 is its descendant; both GO:0019213 rows (IBA,
  IMP) are ACCEPT because no asserted GO term is a descendant of GO:0019213. The
  IMP row is ACCEPT (it was MODIFY in an early draft; the journal line above was
  stale). The IBA reason no longer claims the family has diverse substrates:
  PANTHER 19.0 places it in one subfamily (PTHR31609:SF1).
- GO:0052773 verified in go-edit.obo master: product
  beta-D-glucosaminyl-(1->4)-N-acetyl-D-glucosamine, xrefs EC:3.5.1.136,
  RHEA:62168, MetaCyc:RXN-12543. Added GO-directed questions on whether older
  annotations predate that regiochemistry and on placing chitobiose deacetylases
  under GO:0019213.
