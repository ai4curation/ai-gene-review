# WNT10A (Q9GZT5) curation notes

## Summary
WNT10A is a secreted, lipid-modified Wnt-family ligand (417 aa precursor, signal peptide 1-35,
PORCN O-palmitoleoylation at Ser268, conserved Wnt disulfide cysteine framework). It acts
extracellularly as a Frizzled-family ligand that activates canonical Wnt/beta-catenin signaling.
Its best-characterized human physiology is in ectodermal-appendage development: tooth, hair
follicle, nail, sweat/eccrine duct, tongue papillae and skin/epidermis. Biallelic and
heterozygous loss-of-function variants cause a spectrum of ectodermal dysplasias
(odonto-onycho-dermal dysplasia, Schopf-Schulz-Passarge syndrome, selective tooth agenesis
STHAG4) — WNT10A is a major tooth-agenesis / ectodermal-dysplasia disease gene.

## Molecular function
- Ligand for Frizzled receptors; canonical Wnt/beta-catenin ligand.
  [source: file:human/WNT10A/WNT10A-uniprot.txt "Ligand for members of the frizzled family of seven transmembrane receptors"] (CC:FUNCTION) [source: file:human/WNT10A/WNT10A-uniprot.txt "Functions in the canonical Wnt/beta-catenin signaling pathway"].
- Direct receptor-ligand / Frizzled engagement shown experimentally: in a multiplex-CRISPR
  Wnt-Frizzled interaction map, "Wnt10a induced signaling via FZD5 and FZD8"
  [source: PMID:28733458 "Wnt10a induced signaling via FZD5 and FZD8."]. This grounds the IDA
  GO:0048018 receptor ligand activity and IDA GO:0060070 canonical Wnt rows (assigned by WB).
- Palmitoleoylation at Ser268 by PORCN is required for efficient Frizzled binding
  [file:genes/human/WNT10A/WNT10A-uniprot.txt PTM].
- Secreted; forms a soluble 1:1 complex with afamin/AFM that keeps the lipidated ligand
  water-soluble [PMID:26902720].

## Core physiological roles (human disease-supported)
- Tooth development / odontogenesis: required for normal tooth development
  [source: file:human/WNT10A/WNT10A-uniprot.txt "Required for normal tooth development"] (CC:FUNCTION);
  WNT10A mutations are a frequent cause of isolated oligodontia/hypodontia and the tooth-agenesis
  phenotype of OODD [PMID:17847007; PMID:19559398].
- Ectoderm / skin development: "normal ectoderm development"
  [file:genes/human/WNT10A/WNT10A-uniprot.txt CC:FUNCTION]; palmoplantar keratoderma,
  hyperkeratosis in OODD [PMID:17847007].
- Tongue papillae / sweat ducts: "maintenance of tongue papillae and sweat ducts"
  [file:genes/human/WNT10A/WNT10A-uniprot.txt CC:FUNCTION]; smooth tongue with reduced fungiform
  and filiform papillae in OODD [PMID:17847007].
- Hair follicle: "Required for normal hair follicle function"
  [file:genes/human/WNT10A/WNT10A-uniprot.txt CC:FUNCTION]; dry/sparse hair in OODD and across
  the phenotypic spectrum [PMID:17847007; PMID:20163410].

## Annotation review decisions
- Core MF = GO:0005109 frizzled binding (ACCEPT); GO:0048018 receptor ligand activity (ACCEPT,
  IDA). GO:0005102 signaling receptor binding (IEA, InterPro) is TOO_GENERAL vs frizzled binding.
- GO:0005125 cytokine activity (IBA) is a family-root PTN000246517 mis-scoping; MODIFY to
  GO:0048018 receptor ligand activity (mirrors merged WNT1).
- GO:0016055 Wnt signaling pathway (IEA) TOO_GENERAL vs the asserted descendant
  GO:0060070 canonical Wnt signaling pathway (ACCEPT, IBA+IDA).
- GO:0048513 animal organ development (IEA/ARBA) TOO_GENERAL vs asserted descendants
  (odontogenesis, tongue development, skin development).
- Ectodermal-appendage developmental IMP rows (odontogenesis, hair follicle development, skin
  development, tongue development) are kept as WNT10A-specific physiological roles (ACCEPT), each
  named in the UniProt FUNCTION statement and supported by human disease genetics. More specific
  refinements (hair follicle morphogenesis, epidermis morphogenesis, sebaceous gland development)
  are KEEP_AS_NON_CORE.
- Conserved pan-Wnt IBA developmental terms (neuron differentiation, cell fate commitment) are
  KEEP_AS_NON_CORE: real family-level processes but broader than WNT10A's core activity.
- GO:0071560 cellular response to TGF-beta stimulus (IEP, PMID:15040835) is KEEP_AS_NON_CORE:
  WNT10A expression is upregulated by TGF-beta in marrow stromal cells, a transcriptional response
  context rather than the core ligand function.
- GO:0005576 extracellular region: ACCEPT (secreted ligand; EXP + IBA + IEA + Reactome TAS).

## Phylogeny
All IBA rows derive from PANTHER family PTHR12027 node PTN000246517 (the Wnt-family root;
interpro/panther/PTHR12027/PTHR12027-paint.tsv). No IBA row is removed or marked, so the
PAINT seed lists are cited directly as supporting_text (the WNT1 precedent).
