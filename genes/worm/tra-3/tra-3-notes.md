# tra-3 (worm, UniProtKB:Q22036) — Research & Curation Notes

## Identity and architecture
- *Caenorhabditis elegans* `tra-3` (`WB:WBGene00006606`, `UniProtKB:Q22036`, 648 aa calpain-5 / clp-5) encodes an atypical calpain cysteine protease lacking calcium-binding EF hands [source: PMID:8887539 "member of the calpain family of calcium-regulated cytosolic proteases"] [source: PMID:10783162 "TRA-3 has calcium-dependent proteolytic activity"].
- UniProt architecture: calpain catalytic domain 28–353 (catalytic Cys-83), domain III 354–509, C2 domain 502–625; InterPro IPR001300/IPR022684. Calcium cofactor binding in UniProt is by similarity; calcium dependence of activity is assayed directly (below).

## Direct protease evidence — strength stated honestly
- Calcium-dependent autolysis of in vitro-translated TRA-3 in reticulocyte lysate, abolished by catalytic C83S [source: PMID:10783162 "after adding calcium, a TRA-3 cleavage product"].
- TRA-2A cleavage in heterologous Sf9 co-expression: 55-kD carboxy-terminal peptide only with wild-type TRA-3, not C83S [source: PMID:10783162 "These data strongly indicate that TRA-3 can cleave TRA-2A"].
- In vivo: C83S fails to rescue XX tra-3 female development; excess TRA-3 feminises XO intestine only with wild-type tra-2 [source: PMID:10783162 "wild-type tra-2 is required for tra-3 function"]. Endogenous TRA-2A cleavage product in the worm was **not** detected in the cached papers — in vivo cleavage is genetic inference, not direct detection.
- Autolysis purpose unclear; authors speculate it inactivates TRA-3, hence GO:0016540 KEEP_AS_NON_CORE.

## Cascade position and sign
- Female-promoting potentiator of TRA-2: TRA-2A represses masculinising FEM-3; predicted TRA-3 cleavage peptide may bind/inactivate FEM-3 or act TRA-2B-like [source: PMID:10783162 "Cleavage of TRA-2A by TRA-3 generates a peptide predicted to"]. Loss transforms XX hermaphrodites into pseudomales, no XO male effect. No sign inversion in GOA rows; compare tra-2 review (FEM-3 inhibition, TRA-1A binding).

## Localisation calls
- Cytoplasm IBA (is_active_in): KEEP_AS_NON_CORE — never ACCEPT/core in eukaryote, and no child location asserted that would make it TOO_GENERAL; no direct TRA-3 localisation assay in cached references, only family "cytosolic proteases" description.
- Membrane TAS (PMID:8887539): MARK_AS_OVER_ANNOTATED — abstract describes cytosolic family, no TM feature, Sokol & Kuwabara only speculate C2-mediated membrane localisation. REMOVE is the stated alternative; transient recruitment to cleave TRA-2A is plausible but unshown. Judgement choice for reviewer.

## Necrosis role (not in seeded GOA)
- Neuronal necrotic degeneration requires TRA-3 and CLP-1 calpains plus ASP-3/ASP-4 [source: PMID:12410314 "requires the activity of the calcium-regulated CLP-1 and"] (abstract-only cache).
- tra-3(e1107) reduces Cry6Aa/heat-stroke sensitivity in intestinal necrosis [source: PMID:26795495 "mutations in itr-1(sa73), tra-3(e1107), and vha-12(ok821) reduced the sensitivity of nematodes to Cry6Aa"].
- No NEW necrotic-cell-death row proposed in this pass: conservative NEW policy, term choice/comparator check not done; recorded as suggested question. WormBase/UniProt both assert this role, so it is a real curation gap to adjudicate, not a knowledge gap.

## IBA / phylo
- Three IBA rows (GO:0004198, GO:0005737, GO:0006508), PANTHER:PTN000021568. Proteolysis IBA is self-seeded (WB:WBGene00006606); activity/cytoplasm IBAs are family-seeded and corroborated by direct assay/family description. Phylo tree not inspected in this pass; no REMOVE/MODIFY rests on a propagated row (membrane row is TAS).

## Verdict summary
17 seeded rows: 8 ACCEPT (GO:0004198 x3, GO:0019099, GO:0031293, GO:0042001 x2, GO:0042004), 2 MODIFY (GO:0004197 x2 to GO:0004198, own IDA/IMP evidence reaches the child per 2026-11-14 ruling), 4 TOO_GENERAL (GO:0006508 x4, imprecise on its own), 2 KEEP_AS_NON_CORE (cytoplasm, autoprocessing), 1 MARK_AS_OVER_ANNOTATED (membrane, REMOVE stated alternative). No NEW rows. Core: GO:0004198 calcium-dependent cysteine-type endopeptidase activity, directly involved in GO:0031293, GO:0042001, GO:0019099, GO:0042004; no core location asserted.
