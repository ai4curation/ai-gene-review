# WNT4 (P56705) curation notes

Human WNT4, a secreted lipid-modified Wnt-family ligand (signal peptide 1-22, CHAIN 23-351,
palmitoleoylation at Ser212; UniProt P56705). Belongs to the Wnt family (PTHR12027,
PTN000246517). Binds Frizzled-family seven-transmembrane receptors
[source: file:human/WNT4/WNT4-uniprot.txt "Ligand for members of the frizzled family of seven"].

## Core molecular function
- GO:0005109 frizzled binding is the family-defining extracellular ligand activity (IBA/IEA, and
  IDA receptor-ligand activity GO:0048018 from PMID:16959810). Core.
- Secreted, extracellular region / extracellular matrix (UniProt SUBCELLULAR LOCATION: Secreted,
  extracellular space, extracellular matrix).

## Biology
- **Female sex determination / anti-male factor.** WNT4 suppresses male sexual differentiation and
  represses gonadal androgen biosynthesis in females
  [source: PMID:15317892 "WNT4, a secreted protein that suppresses male sexual differentiation"];
  mouse knockout masculinizes XX pups [source: PMID:11283799 "targeted deletion of Wnt-4 causes the masculinization of XX pups"]. Overexpression/gain represses testosterone synthesis via
  disrupting SF1/beta-catenin synergy [source: PMID:12949260 "Wnt4 signaling antagonizes expression of male hormones and effectively blocks male development in the female embryo"] [source: PMID:12949260 "Wnt4 repressed steroidogenesis in adrenocortical and Leydig cell lines"]. Human loss-of-function causes
  Müllerian-duct regression/virilization (MULLAPL) with androgen excess
  [source: PMID:16959810 "signs of androgen excess"] (PMID:18182450). SERKAL (46,XX sex reversal) from
  recessive WNT4 variants (UniProt DISEASE).
- **Canonical Wnt signaling IS documented for WNT4** (unlike WNT5A/5B/11): WNT4 acts through
  beta-catenin in sex determination and Müllerian/renal contexts (IDA GO:0060070 from
  PMID:15317892, PMID:16959810, PMID:18182450). So GO:0060070 is accepted here.
- **Non-canonical Wnt signaling** also documented: WNT4 activates p38 MAPK independent of
  beta-catenin stabilization in MSC osteogenesis
  [source: PMID:17720811 "it activated p38 MAPK in a novel noncanonical signaling pathway"] (GO:0035567).
- **Kidney/urogenital development**: WNT4 is required for mesenchyme-to-epithelium transition in
  nephrogenesis, downstream of PAX2 [PMID:16368682]; ureteric/metanephric roles.
- **Steroidogenesis in adrenal/gonad**: context-dependent regulation of aldosterone/cortisol/
  androgen biosynthesis [PMID:16981135; PMID:16959810; PMID:12949260].
- Bone/skeletal: positive regulation of osteoblast differentiation, collagen biosynthesis, bone
  mineralization via noncanonical p38 MAPK [PMID:17720811].

## Review decisions of note
- GO:0003714 transcription corepressor activity (IEA+ISS from mouse P22724): REMOVE. A
  demonstrably wrong electronic/orthology mapping - a secreted extracellular ligand cannot act as a
  nuclear transcription corepressor; the transcriptional repression WNT4 mediates (steroidogenic
  genes) is indirect via signaling and captured by the kept negative-regulation-of-transcription
  rows.
- GO:0005102 signaling receptor binding: TOO_GENERAL (entailed by the accepted, more-specific
  GO:0005109 frizzled binding rows).
- GO:0016055 Wnt signaling pathway (IEA): TOO_GENERAL (entailed by the specific canonical and
  non-canonical Wnt pathway rows).
- GO:0005125 cytokine activity (IBA, family root): MODIFY -> GO:0048018 receptor ligand activity;
  Wnt is a secreted receptor ligand, not a cytokine (TERM_SCOPING_PROBLEM at family root).
- GO:0005737 cytoplasm (IDA): KEEP_AS_NON_CORE — eukaryotic cytoplasm is non-core; staining of a
  secreted protein reflects the biosynthetic/secretory pool.
- GO:0071560 cellular response to TGF-beta stimulus (IEP, PMID:15040835): MARK_AS_OVER_ANNOTATED —
  IEP records WNT4 expression as a response output, not WNT4 acting upstream.
- ER/Golgi lumen and endocytic vesicle Reactome rows: MARK_AS_OVER_ANNOTATED (secretory transit,
  not a signaling compartment). Plasma membrane / exosome / cell surface / ECM: KEEP_AS_NON_CORE
  (carrier/release contexts).
