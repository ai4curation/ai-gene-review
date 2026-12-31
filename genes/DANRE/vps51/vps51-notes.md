# vps51 notes (DANRE, Q155U0; gene fat-free/ffr, ZFIN:ZDB-GENE-030131-6008)

## 2026-12-27 session log

- Prepared before this session (not edited here): `vps51-uniprot.txt` (EBI dbfetch), `vps51-goa.tsv`
  (QuickGO via the repo's code, 24 rows), the stub `vps51-ai-review.yaml` (22 deduplicated rows), the
  cached papers `publications/PMID_16581006.md` (full text) and `publications/PMID_20816853.md`
  (abstract only), the PANTHER family metadata and `PTHR15954-entries.csv` (12 reviewed members), and
  a table made from QuickGO in the session and not committed: `vps51-PTN000409559-members.tsv` / `PTHR15954-iba-nodes.tsv`.
- Papers cached in this session with `pubs.py`: 20685960, 21613545, 24757006 (abstract only),
  12446664, 12686613, 12377769 (abstract only), 30624672, 26157166, 34161137, 36578782, 40100055,
  36239632, 19056761, 11359013 (abstract only), 18583349 (abstract only), 31207318 (abstract only),
  22177957 (abstract only). PMID:25799061 was already cached.
- Literature search: Europe PMC REST. Queries used (all title/abstract unless noted):
  `VPS51 OR "Vps51p" OR "VPS51/ANG2"`; `GARP AND Golgi AND (glycosylation OR "Golgi structure" OR
  morphology OR knockout OR fragmentation)`; `("fat-free" OR vps51) AND zebrafish`;
  `(UNHINGED OR VPS51 OR VPS52 OR VPS53 OR VPS54 OR GARP) AND Arabidopsis AND Golgi`;
  `(vps54 OR vps53 OR vps52) AND Golgi`; `(VPS51 OR "Ang2/Fat-free" OR "Vps51p") AND ("Golgi
  morphology" OR "Golgi structure" OR "Golgi fragmentation" OR "Golgi ultrastructure")`;
  `(Plasmodium OR Trypanosoma OR Toxoplasma OR Entamoeba OR Dictyostelium) AND GARP AND (Golgi OR
  tethering)` (0 hits).
- Other members' UniProt records read by dbfetch (Q9UID3 human, Q0WQ75 Arabidopsis, O01839 worm,
  P36116 *S. cerevisiae*, O14146 *S. pombe*, Q54KG3 *Dictyostelium*, Q3UVL4 mouse, Q8MSY4 fly) and
  their GO annotations by QuickGO. These live outside the repo, so they are not cited as `file:`
  sources; claims taken from them are cited to the publications behind them.
- `just phylo` / `just phylo-family` could not run (data.pantherdb.org blocked), so there is no
  `vps51-phylo.yaml` and no `PTHR15954-paint.tsv`/`-tree-nodes.yaml`. zfin.org and rest.uniprot.org
  are blocked too, so ZFIN's own records were not consulted.
- GO ids authored here were checked live on QuickGO (all current, not obsolete): GO:0005802,
  GO:0032588, GO:0034498, GO:0034499, GO:0042147, GO:0048193, GO:0007030, GO:7770062, GO:0055037,
  GO:0000938, GO:1990745. GO:0010519 negative regulation of phospholipase activity is **obsolete**
  (checked in `go-basic.obo`), which is why the PLD row was not refined; GO has no ARF-specific child
  of GO:0031267 small GTPase binding (the obo lists no children for it at all).

## Identity

- 827 aa, coiled coils at 99-131 and 254-278, Pfam PF08700 (VPS51_Exo84_N), PANTHER PTHR15954:SF4
  [source: file:DANRE/vps51/vps51-uniprot.txt "Belongs to the VPS51 family"]. Single ortholog per genome in
  most eukaryotes [source: PMID:20685960 "Most eukaryotes, including fish, fruit flies, nematodes, amoebae, plasmodia, trypanosomae, and plants, have a single ortholog of human Ang2"], so there is no a/b
  paralogue problem here.
- Gene names: zebrafish *fat-free*/*ffr*, human *VPS51*/*ANG2*/*C11orf2*. The 2006 paper calls the
  gene "ang2" before the human symbol settled.

## The 2006 paper and what later work did to it

- The cloning paper read the protein as COG8-like: [source: PMID:16581006 "The Ffr protein contains a Dor-1 like domain typical of oligomeric Golgi complex (COG) gene, cog8"], and supported that with partial
  colocalisation of Ffr-GFP and COG8-mRFP in blastomeres.
- That reading was refuted four years later, by the paper that found the protein biochemically:
  [source: PMID:20685960 "Hydrodynamic analyses show that Ang2 is not a component of COG, despite early sequence analyses that identified Cog8 as the most closely related homolog (Ho et al., 2006)."]
  Ang2/Ffr is the missing fourth GARP subunit [source: PMID:20685960 "human Ang2, Vps52, Vps53 and Vps54 form an obligatory 1:1:1:1 complex that strongly interacts with the regulatory Habc domain of the TGN SNARE, Syntaxin 6"], and it is the subunit that links the core to the SNARE, as in yeast
  [source: PMID:12686613 "Indeed, we find that Vps51p mediates the interaction between Vps52/53/54 and the t-SNARE Tlg1p."].
- Nothing in the 2006 **observations** depends on the COG reading: the gene identification (positional
  cloning plus morpholino phenocopy plus mRNA rescue) and the phenotypes stand, and the GARP field
  cites them as such [source: PMID:30624672 "the VPS51 subunit of GARP/EARP was shown to be defective in fat-free mutant zebrafish, which display abnormal Golgi structure and defective lipid transport in the intestinal tract"].

## Phenotypes in the seed paper

- Golgi: [source: PMID:16581006 "The Golgi was also markedly dilated in ffr mutant intestinal enterocytes and surviving biliary epithelial cells at 5 dpf"], but [source: PMID:16581006 "By contrast, Golgi morphology was normal in kidney epithelia, skeletal muscle and endocrine pancreas (data not shown)."] — the
  structural phenotype is restricted to high-throughput secretory tissues of the digestive tract.
- Trafficking: [source: PMID:16581006 "These results suggest that trafficking of endocytotic cargo is disrupted at the level of the Golgi in ffr mutant enterocytes."] and [source: PMID:16581006 "These data further suggest a role for Ffr in protein sorting."] (ApoA1-mRFP diffuse in morphants; carboxypeptidase A
  mislocalised in the exocrine pancreas).
- Localisation: [source: PMID:16581006 "supports the hypothesis that wild-type Ffr localizes to the TGN"];
  UniProt curates this as `SUBCELLULAR LOCATION: Golgi apparatus, trans-Golgi network` with
  ECO:0000269 for this paper.
- Organismal: [source: PMID:16581006 "ffr mutant larvae are morphologically indistinguishable from wild-type sibling larvae, but their absorption of fluorescent lipids is severely impaired"];
  [source: PMID:16581006 "Zymogen granules within acinar cells of the ffr exocrine pancreas were small"]; and
  the digestive defect is broader than lipid [source: PMID:19056761 "not only phospholipase but also protease activities"].

## The 2010 Arf / phospholipase D paper (abstract only)

- [source: PMID:20816853 "Further analysis indicated that Ffr contains a putative Arf binding motif and can bind GTP-bound Arfs."] -> the three GO:0031267 IPI rows (ZFIN filed one per zebrafish Arf:
  arf4b Q566Z9, arf6a/arf6b Q6P2U5, arf2b Q7ZUZ7 — identities confirmed by dbfetch).
- [source: PMID:20816853 "In addition, ffr exhibited increased transcript and activity levels of the Arf downstream effector phospholipase D (PLD)."] and [source: PMID:20816853 "Inhibition of PLD partially restored lipid and glucose metabolism in ffr, suggesting that Ffr is involved in a pathway regulating PLD activity by regulating Arfs."] -> the GO:0010517 IMP row. The effect is indirect (through Arfs) and
  its sign is negative (loss of Ffr raises PLD), but the negative-regulation child is obsolete, so the
  row is kept as non-core on the parent term rather than modified.
- Arf-family binding is not an oddity of the fish protein: GARP is recruited to the TGN by the Arf-like
  GTPase ARL5 in fly and human cells, and the shared Vps52 subunit binds GTP-Arf6 (PMID:32473257,
  abstract read on Europe PMC, not cached). Both rows are therefore plausible and kept, non-core.

## Does the phenotype carry to other members?

| member | GARP/EARP membership | Golgi structure after loss | other |
| --- | --- | --- | --- |
| *S. cerevisiae* Vps51p | yes (not in PTHR15954) | not reported | [source: PMID:12377769 "Yeast cells lacking VPS51 have defects in vacuole morphology and recycling of the SNARE Snc1p to the plasma membrane, but still assemble a core VFT complex consisting of Vps52p, Vps53p, and Vps54p that localizes properly to the Golgi."] |
| *C. elegans* vps-51 | yes | **no change** [source: PMID:21613545 "Using transgenic marker strains, we did not observe any differences in structures of the secretory pathway such as the ER and Golgi complex, nor did we detect alterations in the early endocytic pathway (early and late endosomes)"] | [source: PMID:21613545 "GARP mutants are viable but show lysosomal defects."] |
| *A. thaliana* VPS51/UNH | yes [source: PMID:24757006 "...a member of the Arabidopsis Golgi-associated retrograde protein (GARP) complex, and show that UNH interacts with VPS52..."] | not reported | [source: PMID:24757006 "We show that vacuolar targeting is reduced in unh-1."], leaf vein patterning |
| human VPS51/Ang2 | yes, GARP and EARP | KD: only "more compact" [source: PMID:20685960 "...was not altered in Ang2 KD cells, other than due to the more compact appearance of the Golgi complex."]; subunit KOs: swollen/fragmented [PMID:36578782] | CI-MPR retrieval, acid hydrolase sorting, autophagy [PMID:20685960]; glycosyltransferase loss [PMID:34161137]; PCH13 [PMID:30624672] |

- The newest acute-depletion work argues the swollen Golgi is downstream: [source: PMID:40100055 "The remainder of the Golgi stack appeared intact and not fragmented, indicating that the swollen Golgi in GARP‐KO cells is likely a secondary manifestation of GARP dysfunction"], while the primary defect is
  accumulated carriers [source: PMID:40100055 "Our analysis revealed a significant increase in small vesicle‐like structures (50–60 nm in diameter) near the Golgi"].
- Glycosylation is a GARP-specific, not EARP-specific, consequence [source: PMID:34161137 "The stability and localization of Golgi enzymes was unaltered in VPS50-KO cells, indicating that only GARP (VPS51-54), and not EARP (VPS50-53), is needed for the maintenance of the Golgi glycosylation machinery."].

## Seed and node

Node PTN000409559 carries eight IBD terms; the QuickGO rows show 92 receiving proteins in 73 species.
Two rows have zebrafish vps51 as their only seed, both from PMID:16581006. The members file confirms
the "only seed" claim for both (WITH/FROM = `PANTHER:PTN000409559|ZFIN:ZDB-GENE-030131-6008`).

- **GO:0048193 Golgi vesicle transport (seed ZFIN:ZDB-GENE-030131-6008, 20170228): the seed holds and
  the spread holds.** The fish evidence is real (endocytosed AM1-43 retained in enlarged perinuclear
  organelles at the Golgi, ApoA1 and carboxypeptidase A missorted), and the claim is independently true
  of the family regardless of the seed, because delivery of endosome-derived carriers to the TGN is what
  GARP does in yeast, worm, plant and human members. Two points worth recording: GO:0042147 is **not** a
  descendant of GO:0048193 (checked in `go-basic.obo`; they intersect only in GO:0034498 early endosome
  to Golgi transport and GO:0034499 late endosome to Golgi transport), so this row is not redundant with
  the retrograde row already at the node — it is coarser, not duplicative. And the yeast genetics would
  support the two children for all four subunits [source: PMID:12686613 "All four members of this tetrameric GARP (Golgi-associated retrograde protein) complex are required for two distinct retrograde transport pathways, from both early and late endosomes, back to the TGN."], but the seed's own data cannot
  separate the carrier classes, so no move is requested. Node verdict: SOUND.
- **GO:0007030 Golgi organization (same seed, 20170228): the seed holds as a tissue-restricted mutant
  phenotype; the family-wide spread is not established.** The dilation is well documented, and the
  phenotype recurs in human GARP-subunit knockouts, so this is not a case of a wrong gene or a wrong
  observation — the seed survives its own paper's refuted COG framing. But the term asserts
  `involved_in` for 92 proteins on the strength of (i) a phenotype absent from three of the same
  animal's own tissues, (ii) a single lineage, and (iii) a change that the field now reads as secondary
  to the transport block; and the one non-vertebrate member in which Golgi structure was examined,
  C. elegans vps-51, shows none. Whether this should be moved to a vertebrate clade, pruned off the
  nematode branch, or retired needs the tree, which could not be read here, so the node verdict is
  UNRESOLVED with no PAINT action, and the gene rows are kept as non-core rather than removed.
- Other rows at the node (a PTHR15954 family review is drafted but not in the repository yet): GO:0000938
  GARP complex, GO:0042147, GO:0007034 and GO:0016020 SOUND; GO:1990745 EARP complex UNRESOLVED,
  because EARP requires a VPS50/syndetin partner and [source: PMID:25799061 "A few groups, however, seem to have lost expression of Syndetin (e.g., fungi and entamoebida), or both Syndetin and Vps54 (e.g., rhizaria and non-bony fish), over the course of evolution"] while the receiving set includes two *Entamoeba
  histolytica* proteins and a chytrid fungus; GO:0032456 endosome to plasma membrane transport UNRESOLVED for the same
  members. A query of PANTHER:PTHR13258 (SYNDETIN) through the InterPro API returned no Entamoebidae
  members, consistent with that survey (online check, not citable as a repository file).
- Rows this seed affects elsewhere: human VPS51 (Q9UID3), mouse Vps51, fly Vps51, worm vps-51 and
  Arabidopsis VPS51 all carry GO:0007030 and GO:0048193 **only** by IBA from this node — there is no
  experimental Golgi organization annotation on any of them. So the fish mutant is the sole
  experimental basis for the Golgi organization claim on the whole family, human included.

## Decisions

22 GOA rows reviewed: 12 ACCEPT, 9 KEEP_AS_NON_CORE, 1 MODIFY, 0 REMOVE, plus 2 NEW rows.
MODIFY: GO:0016020 membrane (IBA) -> GO:0032588 trans-Golgi network membrane, matching the fly review.
NEW: GO:0005802 trans-Golgi network (IDA, PMID:16581006), added beside the root Golgi row under the
root-organelle policy; GO:7770062 vesicle membrane tethering activity (ISS, contributes_to), the only
term that names what the protein does — the gene otherwise has no molecular function annotation beyond
small GTPase binding, and PomBase has made the equivalent IC annotation on fission-yeast vps51.
Core functions: GARP subunit tethering endosome-derived carriers at the TGN (GO:0042147), and EARP
subunit supporting endocytic recycling at recycling endosomes (GO:0032456).

## What could not be checked

- The PANTHER tree (node taxon, event, where the seed sits, losses on the path): data.pantherdb.org is
  blocked. No statement about node position or taxon is made in either file.
- ZFIN's own annotation records and allele/genotype pages (ZFIN:ZDB-GENO-060602-1,
  ZFIN:ZDB-MRPHLNO-060606-1, ZFIN:ZDB-GENO-090216-1): zfin.org is blocked.
- Full text of PMID:20816853, PMID:24757006 and PMID:12377769 (abstract only in the cache), so which Arf
  paralogues were assayed, and whether the Arabidopsis or budding-yeast mutants were examined for Golgi
  ultrastructure, are unknown here.
- Whether zebrafish has a vps50/syndetin ortholog and therefore an EARP complex of its own: the EARP
  rows on this gene rest on the human ortholog, and this could not be settled without ZFIN.
- The membership of PANTHER subfamily PTHR15954:SF5.

## Second review, 2026-12-27

An independent agent reviewed the files. Changes: both GO:0048193 rows are ACCEPT (Golgi-directed traffic is what GARP does, and
the term holds family-wide); the EARP node verdict is UNRESOLVED until the tree is read; the cytosol row no longer
quotes a Golgi line. Zebrafish vps50 exists (ZFIN:ZDB-GENE-060503-325, in the GO Consortium zebrafish gene file).
