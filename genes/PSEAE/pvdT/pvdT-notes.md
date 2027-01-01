# pvdT (PA2390, Q9I190) review notes

No deep-research provider was available; notes compiled from UniProt, the cached full text of PMID:19906986, and cached abstracts.

- PvdRT-OpmQ is a tripartite MacB-type ABC exporter [source: PMID:19906986 "PvdRT-OpmQ displays the typical architecture of Gram-negative tripartite ABC-type exporters, consisting of an IM component with both ATPase and permease domains, a periplasmic membrane fusion protein, and a TolC-like OM protein"].
- Periplasmic accumulation in mutants [source: PMID:19906986 "nearly all intracellular PVD was associated with the periplasmic fraction of pvdR , pvdT , and opmQ mutants"].
- Secretion of new PVD [source: PMID:21035449 "Bacteria lacking this efflux pump accumulated PVD, or a fluorescent precursor, in the periplasm, due to their inability to efficiently secrete into the media newly synthesized PVD"]; recycling [PMID:23766114]; metal-complex export [source: PMID:22187978 "the PvdRT-OpmQ efflux pump exports unwanted metals complexed with PVD from the bacterium"].
- PMID:12686626 (pyoverdine biosynthesis row): mutant screen scored by pyoverdine production [source: PMID:12686626 "The candidate genes were mutated and the effects of the mutations on pyoverdine production were determined"]. Abstract only.

## PseudoCAP IBA-seed assessment

| PTN node | node term | n_seeds | leaf IBAs | seed annotation (term, evidence, PMID) | other seeds | IBD stands without this seed? | verdict | rationale |
|---|---|---|---|---|---|---|---|---|
| PTN001254814 | GO:0022857 transmembrane transporter activity | 2 | 118 (36 taxa) | GO:0015562, IDA/IMP, PMID:19906986, PMID:21035449, PMID:22187978, PMID:23766114 (PseudoCAP) | E. coli MacB P75831 | Yes (MacB is an experimentally characterized ABC exporter) | SOUND | Mutants of any pump component trap pyoverdine in the periplasm; PvdT is the energizing IM component. Generic node term suits a MacB-like clade exporting different substrates. |

Shared nodes: pvdR (membrane fusion protein) and opmQ (outer membrane factor) belong to other PANTHER families and do not share PTN001254814, so no node-level defect is shared.

Defects: PSEUDOCAP WRONG_TERM on GO:0002049 pyoverdine biosynthetic process (PROBABLE; indirect phenotype, row does not seed a worklist IBD). No GO_CENTRAL defect.

## 2026-12-25: re-review of REMOVE actions

- `GO:0002049 pyoverdine biosynthetic process` (IMP, PMID:12686626, PseudoCAP) is now MODIFY to `GO:0044718 siderophore transmembrane transport`, not REMOVE. The reading of the evidence is unchanged: the mutant phenotype is an export defect and not a step of the biosynthesis. The action changed so that the three subunits of the PvdRT-OpmQ pump are treated alike: the identical PseudoCAP row is MODIFY to GO:0044718 in the reviews of pvdR and opmQ. The source defect on the row already offered the re-point as the alternative to deletion. Its requested change is now REPOINT with GO:0044718 as the corrected value, and deletion is the fallback.
- The NEW `GO:0044718` row is kept. It rests on the papers that show the export defect directly, and its reason no longer speaks of a removed row.
- The defect line above still holds; only the requested change differs. The generated PseudoCAP defect reports under `projects/PSEUDOCAP/defects/` were not regenerated.

## 2026-12-26: the new row and the re-pointed row are one request

The review of the pull request for the REMOVE re-review noted that the review now asks for `GO:0044718` twice, as the replacement of the biosynthesis row and as the NEW row, while pvdR and opmQ carry only the MODIFY. The reason of the NEW row now says that the two are one claim: if PseudoCAP re-points the biosynthesis row, the gene carries the term and the proposal only adds the papers that show the export defect as references; it is a row of its own only if that row is deleted instead. Nothing else changed.

Correction to the entry of 2026-12-25 above: `projects/PSEUDOCAP/defects/PSEUDOCAP.md` was regenerated in the same change, so the report shows the re-point.
