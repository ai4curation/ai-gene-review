# edn1 (zebrafish endothelin 1, sucker) - review notes

UniProt Q9I8G3 (TrEMBL, unreviewed, PE 2), ZFIN:ZDB-GENE-000920-1, 188 aa.

## Source files

- `edn1-uniprot.txt`: fetched from the EBI Proteins API (rest.uniprot.org is blocked in this
  environment), entry version 119 (04-NOV-2026). All CC text on the entry is ARBA-derived
  (`ECO:0000256|ARBA`), so the FUNCTION and SUBCELLULAR LOCATION comments are unvetted
  predictions and are not used as support. The signal peptide (FT SIGNAL 1..16,
  SAM:SignalP) and the InterPro/Pfam/PROSITE endothelin signatures are usable
  computational evidence.
- `edn1-goa.tsv`: 39 rows, from the repo's fetch_goa_data against QuickGO.
- Publications: every PMID in the GOA/UniProt files was pre-cached. I additionally used
  PMID:17166927, PMID:12588850, PMID:24424055 and PMID:40171762 (already present in
  `publications/`). Full text is cached for PMID:16759393, 20431122, 21073867, 23826316,
  27058748, 27880803, 28109039 and 40171762; the rest are abstract-only.
- The PANTHER tree (`just phylo`) and the `--terms` ontology check cannot run here. GO ids
  I authored were checked on QuickGO (2026-12-13): GO:0086100 endothelin receptor signaling
  pathway, GO:0060272 embryonic skeletal joint morphogenesis, GO:1905294 positive regulation
  of neural crest cell differentiation, GO:0048703, GO:0005179, GO:0031707, GO:0005576 (all
  live). GO:0005615 extracellular space is reported obsolete by QuickGO, so I did not propose
  it as a sub-location of extracellular region.

## Gene product

- Preproendothelin with a SignalP signal peptide (1..16) and two endothelin-like toxin
  domains (40..61, 92..113); residues 41-61 (CSCASFLDKECVYFCHLDIIW) are the 21-residue
  mature ET-1 peptide. Processing requires furin and Ece1:
  [source: PMID:16678149 "both furin genes may function partially redundantly to activate Edn1 signaling"],
  [source: PMID:28109039 "A rate-limiting step in this crucial signaling pathway is the conversion of immature EDN1 into a mature active form by Endothelin converting enzyme-1"].
- Secreted signal: [source: PMID:12588850 "Endothelin 1 (Edn1), a secreted peptide expressed ventrally in the primordia of the zebrafish pharyngeal arches"].

## Expression and source tissue

- [source: PMID:10934026 "suc/et-1 is expressed in a central core of arch paraxial mesoderm and in arch epithelia, both surface ectoderm and pharyngeal endoderm, but not in skeletogenic neural crest"] (line wraps in the cache).
- Ectoderm is the crucial source: [source: PMID:17166927 "a crucial source of Edn1 is the surface ectoderm"].
- Endodermal edn1 is a direct Grhl3 target (ChIP), PMID:24915580.

## Signalling mechanism (zebrafish evidence)

- Receptor: Ednra1/Ednra2 (ednraa/ednrab) knockdown phenocopies edn1:
  [source: PMID:17166927 "the combined loss of Ednra1 and Ednra2 eliminates the lower jaw, similar to edn1-/- mutants"],
  [source: PMID:17166927 "Edn1 from the pharyngeal ectoderm signals through Ednra proteins to direct early dorsoventral patterning of the skeletogenic neural crest"].
- Downstream: Plcb3 required in neural crest and genetically interacts with edn1 (PMID:17239364); Gq/11 necessary and sufficient:
  [source: PMID:40171762 "Genetic loss of Gq/11 activity fully recapitulated the edn1-/- phenotype"],
  [source: PMID:40171762 "the craniofacial phenotypes in edn1−/− mutant embryos can be rescued by inducing expression of a constitutively active form of Gq during craniofacial patterning"].
  PMID:40171762 is not cited by any GOA row for edn1; it is the basis of the NEW
  endothelin receptor signaling pathway row. Human EDN1 carries GO:0086100 by IDA/IMP, and
  zebrafish ednraa/ednrab/ednrba carry it by IBA/IEA (QuickGO 2026-12-13), so the term is
  conventional for ligand and receptor alike.
- Edn1 acts non-autonomously on neural crest: [source: PMID:10934026 "suc/et-1 functions nonautonomously in neural crest cells"] (wraps).

## Developmental roles

- Ventral pharyngeal arch identity / lower jaw: PMID:10934026, PMID:9007254 (sucker phenotype in the 1996 screen, before cloning).
- Dorsoventral patterning: induces ventral/intermediate genes (hand2, dlx3b/5a/6a, msxe, gsc, nkx3.2/bapx1, barx1) and represses dorsal jag1b/hey1:
  [source: PMID:22031546 "Edn1 promotes the expression of nkx3.2 and three Dlx genes (dlx3b, dlx5a and dlx6a) in intermediate precursors"],
  [source: PMID:20431122 "Endothelin 1 (Edn1) inhibits jag1b and hey1 expression in the ventral domain"].
- Jaw joint: [source: PMID:12588851 "(edn1 or sucker) is required for formation of ventral cartilages and joints in the anterior pharyngeal arches"] (wraps), [source: PMID:16678149 "with a loss of joints that normally form at an intermediate dorsal-ventral position"].
  Comparator: zebrafish nkx3-2 carries GO:0060272 by IMP (PMID:34411150); edn1 carries no joint term. Basis of the NEW embryonic skeletal joint morphogenesis row (acts_upstream_of_or_within).
- Outgrowth/proliferation: [source: PMID:23826316 "ventral-specific edn1-mediated proliferation of neural crest derived cells is required for DV expansion and outgrowth"].
- Dermal bones, dose-dependent: [source: PMID:12588850 "We propose that Edn1 acts as a morphogen"].
- Cartilage differentiation timing: [source: PMID:27058748 "cartilage forms first in regions of high Edn1 and low Jagged-Notch activity"].
- Alcama: edn1 raises Alcama protein in pouch endoderm via proteasome-dependent stabilization (MG-132 increases Alcama in edn1-/-); alcama rescues dlx5a in edn1-/- (PMID:21073867). The paper never mentions secretion (grep of cached full text for "secret" returns nothing), so the CACAO "positive regulation of protein secretion" row has no basis there.
- Lateral line: edn1 morphants have opercular bone defects with secondary neuromast budding/positioning errors (PMID:20171200); indirect.

## Non-craniofacial

- Acid-base: [source: PMID:24424055 "edn1 overexpression enhances H⁺ secretion in embryonic skin at 3 days post fertilization"]; loss of function was of ednraa, not edn1. Not annotated (gain-of-function only, receptor knockdown).
- No zebrafish loss-of-function study of edn1 in vascular tone, blood pressure or smooth muscle contraction was found (Europe PMC queries "zebrafish AND (edn1 OR endothelin-1) AND (vasoconstriction OR smooth muscle OR blood pressure OR pericyte)", 2026-12-13). PMID:34520802 injects exogenous ET-1 into adult zebrafish as a stroke model, which says nothing about the gene's function. The vascular IBA rows therefore rest on the mammalian seeds only.

## Could not check

- PANTHER tree/PAINT node placement for the IBA rows (`just phylo` cannot run).
- Full text of the abstract-only papers (10934026, 12588851, 16678149, 17239364, 20171200, 22031546, 24915580, 9007254, 17166927, 12588850). For those rows I defer to ZFIN for genotype/morpholino details.

## Second review fixes (2026-12-13)

- NEW GO:0060272 embryonic skeletal joint morphogenesis: re-cited to primary data. The
  original_reference_id is now PMID:20431122 (full text, "edn1 mutants exhibit nearly complete loss
  of ventral M, Ch and Sy cartilages, ventral Br bone and joints", verified verbatim), with
  PMID:12588851 ("bapx1 is expressed in an intermediate domain, which later marks the jaw joint, and
  this expression requires edn1 function"; "bapx1 function is required for formation of the jaw
  joint"). The PMID:16678149 background sentence was dropped from this row and from the second core
  function. The reason now argues that Edn1 is required for the intermediate-domain joint gene
  bapx1/nkx3.2 itself, a joint output separable from the hand2-mediated ventral output.
- Cartilage convention checked: GO:0051216, GO:0060351 and GO:0060536 rows are KEEP_AS_NON_CORE;
  GO:1904888 is already MODIFY to GO:0048703. No change needed.
