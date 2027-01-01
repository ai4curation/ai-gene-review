# cpfC (P32396, BSU10130, hemH, hemF) notes

## 2026-12-09 review session

Folder name follows the current UniProt gene name (`GN   Name=cpfC`; synonyms
hemF, hemH) and the mnemonic CPFC_BACSU.

Deep research: the perplexity provider could not run in this session (no key;
client not resolvable offline); no provider file exists. The review rests on
PMID:25646457 (full text in cache), the abstracts of PMID:8119288, PMID:1459957
and PMID:25908396, and the curated UniProt record.

### Function
- B. subtilis CpfC (HemH) is a soluble monomeric ferrochelatase
  [source: PMID:8119288 "It was found to be a monomeric, water-soluble enzyme of molecular mass 35 kDa"].
- Historically characterised with protoporphyrin IX
  [source: PMID:8119288 "Bacillus subtilis ferrochelatase is encoded by the hemH gene of the hemEHY gene cluster and catalyses the incorporation of Fe2+ into protoporphyrin IX."] [source: PMID:1459957 "It encodes a water-soluble ferrochelatase which catalyzes the final step in protoheme IX synthesis, the insertion of ferrous iron into protoporphyrin IX."].
- Dailey et al. 2015 showed that Firmicutes and Actinobacteria do not make
  protoporphyrin; heme is made by the coproporphyrin-dependent route
  (HemY -> CpfC/HemH -> HemQ/ChdC):
  - "we show that the Actinobacteria and Firmicutes (high-GC and low-GC Gram-positive bacteria) are unable to synthesize protoporphyrin." [PMID:25646457]
  - "they oxidize coproporphyrinogen to coproporphyrin, insert ferrous iron to make Fe-coproporphyrin (coproheme), and then decarboxylate coproheme to generate protoheme." [PMID:25646457]
  - Kinetics: "For B. subtilis ferrochelatase, we determined that the K m for coproporphyrin III is 7.8 μM and that the k cat is 0.11 min −1 ." and "In our hands, the activity of B. subtilis ferrochelatase for protoporphyrin is too low to measure, although it has previously been reported that the K m for protoporphyrin is 8.0 μM ( 38 )." [PMID:25646457]
  - "All proteobacterial and eukaryotic ferrochelatases examined to date do not catalyze the insertion of iron into coproporphyrin at measurable rates." [PMID:25646457]
  - Structural basis: Gram-positive ferrochelatases lack the active-site lip [source: PMID:25646457 "Ferrochelatases are structurally well conserved, with the exception that the enzymes from Gram-positive organisms lack a small loop that forms one lip of the active site mouth"].
- S. aureus HemH likewise inserts iron into coproporphyrin III [source: PMID:25908396 "insertion of iron into coproporphyrin III via ferrochelatase HemH"].
- Physiological direction: right to left of RHEA:49572 (RHEA:49574).

### Judgement on protoporphyrin ferrochelatase (GO:0004325)
- Protoporphyrin metallation by CpfC is real in vitro (Hansson & Hederstedt;
  crystal structures with N-methylmesoporphyrin), but low or unmeasurable in later
  hands, and B. subtilis makes no protoporphyrin, so it has no physiological
  substrate in the cell. By the promiscuous-activity tiers this is real in vitro
  activity without established relevance. The ferrochelatase claim itself is
  sound (CpfC is inside the seed clade of the LUCA-level IBD), so both GO:0004325
  rows are corrected laterally (MODIFY) to the proposed coproporphyrin term: the IBA
  row with a propagation_review (the node cannot see the Gram-positive substrate
  switch), and the IEA row because the same HAMAP rule gives this entry the
  coproporphyrin reaction (RHEA:49572) in UniProt. (A first draft marked the IBA
  row over-annotated; changed for consistency between the two rows on the same
  claim.)
- The InterPro2GO mappings IPR001015/IPR019772 -> GO:0004325 (checked in
  rules/arba/_interpro2go.txt) are right for the protoporphyrin-dependent lineages
  and wrong for the coproporphyrin-dependent ones; recorded as a CHECK source defect.

### GO term gap (RHEA:49572)
Searched go-ontology master `src/ontology/go-edit.obo` (copy of origin/master
1fa35227b, 2026-12-08) with a stanza-aware awk search (`stanza_grep.sh REGEX FILE`,
case-insensitive; obo-grep.pl not installed here):

| query | hits |
|---|---|
| `RHEA:49572` | none |
| `RHEA:49574` (directional form) | none |
| `EC:4\.99\.1\.9` | none |
| `coproporphyrin III\|Fe-coproporphyrin\|coproheme` | none |
| `coproporphyrin` | GO:0004109 coproporphyrinogen oxidase, GO:0004853 uroporphyrinogen decarboxylase, GO:0051989 coproporphyrinogen dehydrogenase (all on coproporphyrinogen, none a chelatase) |
| `ferrochelatase` | GO:0004325 protoporphyrin ferrochelatase, GO:0051266 sirohydrochlorin ferrochelatase (plus obsolete/complex terms); no coproporphyrin term and no generic ferrochelatase parent |
| positive control `RHEA:22584` (protoporphyrin ferrochelatase) | GO:0004325 |
| positive control `RHEA:24360` (sirohydrochlorin ferrochelatase) | GO:0051266 |

Conclusion: no GO term for coproporphyrin ferrochelatase. Both existing
ferrochelatase terms are direct children of GO:0016829 lyase activity, so the
proposal follows them: "coproporphyrin ferrochelatase activity", parent GO:0016829.

### Annotation decisions
- GO:0004325 IBA and IEA: MODIFY to NTR (tree quotes on the IBA, including that
  the gene is inside the seed clade; propagation_review recorded).
- heme biosynthetic process (IBA, IEA): ACCEPT; CpfC makes coproheme, the
  substrate of the final decarboxylation to protoheme.
- porphyrin-containing compound biosynthetic process (IEA): TOO_GENERAL (ancestor
  of GO:0006783).
- cytoplasm (IEA, EXP): ACCEPT (bacterium; soluble enzyme).

## 2026-12-09 revision after PR 8020 review

- Proposed definition rewritten in the insertion direction: "coproporphyrin III +
  Fe2+ = Fe-coproporphyrin III + 2 H+". UniProt records RHEA:49572 with
  "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:49574", and the Rhea API
  gives RHEA:49574 as "coproporphyrin III + Fe(2+) => Fe-coproporphyrin III + 2 H(+)".
  Mapping: exactMatch RHEA:49572 (master, undirected), narrowMatch RHEA:49574
  (directional, physiological), exactMatch EC:4.99.1.9. Caveat: GO:0004325's own
  definition in go-edit.obo ("heme B (protoheme) + H+ = Fe(2+) + protoporphyrin IX")
  follows its Rhea master text in the iron-release direction, so GO precedent is the
  master text, not the insertion direction. The justification says so; the side
  order of an "=" equation does not change the activity.
- References added: PMID:25826316 (Mielcarek et al. 2015, full text cached) shows
  Fra binds HemH and is "a specific ferrous iron donor for the ferrochelatase HemH";
  its assays used protoporphyrin IX, so it supports the Fra partnership, not the
  physiological substrate. PMID:28123057 (Dailey et al. 2017 MMBR review, abstract
  only) states that "Gram-positive organisms oxidize coproporphyrinogen III to
  coproporphyrin III, insert iron to make coproheme, and finally decarboxylate
  coproheme to protoheme"; it is the source of the CpfC naming.
