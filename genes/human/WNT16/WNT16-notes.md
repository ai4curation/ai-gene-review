# WNT16 (Q9UBV4) curation notes

## Identity
- Human WNT16 (HGNC:16267), UniProt Q9UBV4, 365 aa precursor, chromosome 7q31.
- Secreted, lipid-modified (O-palmitoleoyl-Ser227 by PORCN) and N-glycosylated Wnt-family
  ligand. PANTHER family PTHR12027 (WNT RELATED), subfamily PTHR12027:SF70 (Protein Wnt-16);
  PAINT node PTN000246517.
- Two splice isoforms (WNT16b/Q9UBV4-1 displayed; WNT16a/Q9UBV4-2 = VSP_006797) with different
  N-termini and tissue distribution (WNT16b in spleen/appendix/lymph node/kidney; WNT16a in
  pancreas).

## Core molecular function
- Frizzled-family ligand [file:genes/human/WNT16/WNT16-uniprot.txt CC:FUNCTION "Ligand for
  members of the frizzled family of seven transmembrane receptors. Probable developmental
  protein. May be a signaling molecule which affects the development of discrete regions of
  tissues. Is likely to signal over only few cell diameters"]. UniProt hedges this function
  (Probable/May be/likely/By similarity), so the description is hedged accordingly.
- Palmitoleoylation is required for Frizzled binding (UniProt PTM). Secreted, extracellular
  space / extracellular matrix [UniProt CC:SUBCELLULAR LOCATION]; directly detected in
  conditioned medium / as a secreted protein [PMID:10500199, PMID:19951988; quoted from the paper, not in our copy: WNT16B, a member of the WNT family of secreted proteins].

## Pathway usage is context-dependent
- WNT16 engages BOTH canonical and non-canonical outputs depending on cell type.
  - Canonical (beta-catenin/TCF): the family IBA places WNT16 on GO:0060070; in bone,
    osteoblast WNT16 signals through both canonical and non-canonical pathways
    [Movérare-Skrtic et al. 2014, PMID:25038830 (PMC4392888), not cached: "The signaling
    pathway activated by WNT16 in osteoclast progenitors is noncanonical, whereas the pathway
    activated in osteoblasts is both canonical and non-canonical"].
  - Non-canonical: in primary human epidermal keratinocytes WNT16B did NOT stabilise
    beta-catenin or activate LEF/TCF reporters, but activated the JNK cascade
    [PMID:17200136 "Cellular expression of WNT16B neither stabilised beta-catenin nor activated
    the lymphoid enhancer factor or T-cell factor transcriptional reporter ... WNT16B activated
    the Jun-N-terminal kinase cascade suggesting the activation of a non-canonical WNT signalling
    pathway"].
  - Senescence: WNT16B is overexpressed in replicative/stress/oncogene-induced senescence,
    is required for p21(WAF1) transactivation, and regulates the PI3K/AKT pathway
    [PMID:19951988].

## Physiological roles (context, non-core)
- Bone: WNT16 is a major GWAS-validated determinant of cortical bone thickness and fracture
  risk; osteoblast-derived WNT16 represses osteoclastogenesis [PMID:25038830, not cached].
  Not currently in GOA; noted but not asserted as a NEW term (canonical Wnt signaling, the
  mechanism, is already annotated).
- B-lymphopoiesis / leukemia: WNT16 is activated by the E2A-Pbx1 fusion in t(1;19) pre-B ALL
  and proposed to drive an autocrine growth loop [PMID:10500199]; inhibiting WNT16 in t(1;19)
  ALL cells induces apoptosis and changes gene expression [PMID:16007226].
- Epidermis: WNT16B drives keratinocyte proliferation/differentiation and anti-apoptotic
  signaling via JNK [PMID:17200136].
- Eye: ISS transfer of optic-cup formation from a chick ortholog (Q3L248) [PMID:16258938].

## Annotation decisions (summary)
- Core MF = GO:0005109 frizzled binding (ACCEPT, IBA). GO:0005102 signaling receptor binding
  (IEA/InterPro) TOO_GENERAL.
- GO:0005125 cytokine activity (IBA) MODIFY -> GO:0048018 receptor ligand activity
  (TERM_SCOPING_PROBLEM at the PTHR12027 root), mirroring WNT1.
- GO:0016055 Wnt signaling pathway: the IEA (InterPro) row -> TOO_GENERAL, because WNT16 is
  curated to two specific descendants of GO:0016055, namely GO:0060070 canonical Wnt signaling
  pathway (osteoblasts, leukemia) and GO:0035567 non-canonical Wnt signaling pathway
  (keratinocyte JNK). The IMP (PMID:19951988) row -> MODIFY to GO:0035567 non-canonical Wnt
  signaling pathway, anchored on the PMID:17200136 beta-catenin-independent JNK evidence.
  (GO:0046330 JNK cascade and GO:0051897 PI3K/AKT are kept separately as downstream outputs;
  they are NOT descendants of GO:0016055, so they do not themselves justify TOO_GENERAL.)
- GO:0060070 canonical Wnt signaling pathway ACCEPT (IBA; canonical in osteoblasts).
- GO:0005737 cytoplasm (IDA, keratinocytes, PMID:17200136) MARK_AS_OVER_ANNOTATED: cytoplasmic
  staining of a secreted ligand reflects biosynthesis/secretory transit, not a functional
  cytoplasmic location (CYTOPLASM.md: cytoplasm is never core in a eukaryote).
- Extracellular region rows ACCEPT.
- keratinocyte prolif/diff, JNK cascade, PI3K/AKT, senescence, gene-expression, apoptosis,
  optic-cup rows KEEP_AS_NON_CORE (context-specific signaling outputs).

## IBA phylogeny
- No IBA row was removed or marked down, so no adverse tree argument is required. Frizzled
  binding, extracellular region, neuron differentiation, cell fate commitment and canonical
  Wnt signaling IBAs are PTHR12027 PTN000246517 root IBDs
  [file:interpro/panther/PTHR12027/PTHR12027-paint.tsv]; WNT16 (Q9UBV4) is itself a seed of the
  extracellular-region node.
