---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ADAMTS20
affinage_run_date: 2026-06-09T22:02:41
uniprot_accession: P59510
self_evaluation_pairwise: win
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ADAMTS20 (human)

## Current model (mechanistic narrative)

ADAMTS20 is a secreted metalloprotease of a distinct ADAMTS subfamily defined by 15 thrombospondin type-1 repeats (TSRs) and a unique C-terminal GON domain, and it functions in extracellular matrix remodeling during development [PMID:12562771]. Its ancillary TSR-containing domains, rather than the catalytic domain alone, confer cell-surface/ECM localization and proteoglycan-directed proteolytic activity in this subfamily [PMID:12514189], and proper folding and secretion of ADAMTS20 depend on B3GLCT-mediated O-glucosylation of its TSRs, such that B3GLCT loss phenocopies ADAMTS20 deficiency [PMID:31600785]. Functionally, ADAMTS20 cleaves versican and is required for versican processing in vivo, supporting melanoblast survival and responsiveness to soluble Kit ligand, with loss causing increased melanoblast apoptosis and white spotting [PMID:18454205]. ADAMTS20, together with ADAMTS9, also sheds the cell-surface protease MT1-MMP at defined hinge and hemopexin-domain sites, thereby limiting MT1-MMP surface retention and pro-MMP2 activation [PMID:37169079]. Its C. elegans ortholog GON-1 is required for gonadal morphogenesis and for restricting presynaptic bouton growth, acting antagonistically to fibulin and perlecan respectively in ECM remodeling [PMID:10588887, PMID:15556862, PMID:25080592].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** GO:0005576 extracellular region, GO:0031012 extracellular matrix, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-1266738 Developmental Biology
- **partners:** ADAMTS9, B3GLCT
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | Medium | C. elegans GON-1 (ortholog of ADAMTS20) is a secreted metalloprotease required for gonadal morphogenesis: gon-1 mutants fail to extend gonadal arms because leader cells are specified but fail to migrate. GON-1 also independently controls morphogenesis of gonadal somatic structures. | PMID:10588887 | Developmental biology |
| 2003 | Medium | ADAMTS20 is an ortholog of C. elegans GON-1 and belongs to a distinct ADAMTS subfamily characterized by 15 TSRs and a unique C-terminal GON domain. The recombinant ADAMTS-20 protein hydrolyzed a synthetic peptide used for assaying matrix metalloproteinases, demonstrating proteolytic activity. | PMID:12562771 | The Journal of biological chemistry |
| 2003 | Medium | ADAMTS20 and ADAMTS9 are orthologs of C. elegans GON-1. ADAMTS9 (used as a surrogate for the subfamily) is retained near the cell surface and ECM; its ancillary domains including TSRs are required for cell-surface localization and for versicanase/aggrecanase activity, as the catalytic domain alone could not confer these activities. ADAMTS9 cleaves versican V1 at Glu441-Ala442 and aggrecan at Glu1771-Ala1772. | PMID:12514189 | The Journal of biological chemistry |
| 2004 | Medium | C. elegans GON-1 (ADAMTS20 ortholog) and fibulin (FBL-1) have antagonistic roles in controlling gonadal shape: GON-1 promotes tissue elongation while fibulin restricts it. Depletion of fbl-1 rescues gon-1 elongation defects, and removal of gon-1 rescues fbl-1 width defects, placing them in opposing pathways in ECM remodeling during morphogenesis. | PMID:15556862 | Current biology |
| 2008 | High | ADAMTS20 is required for melanoblast survival, not migration: bt/bt (Adamts20 mutant) embryos showed normal melanoblast distribution at E12.5 but a 7-fold higher rate of melanoblast apoptosis at E13.5. ADAMTS20 is expressed in dermal mesenchymal cells adjacent to migrating melanoblasts. Adamts20 and Adamts9 functionally overlap in melanoblast survival. ADAMTS20 is required for melanoblasts to respond to soluble Kit ligand (sKitl), as demonstrated by skin explant cultures; genetic interaction studies (bt/bt;Kit and bt/bt;Kitl compound mutants) showed synergistic spotting. ADAMTS20 cleaved versican in vitro and was necessary for versican processing in vivo. | PMID:18454205 | PLoS genetics |
| 2014 | Medium | C. elegans GON-1 (ADAMTS20 ortholog) is required for restriction of presynaptic bouton growth at neuromuscular junctions, functioning antagonistically to perlecan/UNC-52. GON-1 maintains basal lamina integrity surrounding synapses; loss of GON-1 leads to fragmented basement membrane and ectopic bouton growth. | PMID:25080592 | The Journal of neuroscience |
| 2019 | High | ADAMTS20 function depends on B3GLCT-mediated O-glucosylation of its thrombospondin type-1 repeats (TSRs): B3glct knockout mice phenocopy Adamts20 loss (white spotting, cleft palate, soft tissue syndactyly), and ADAMTS20 was more sensitive to B3GLCT inactivation than ADAMTS9. Biochemical evidence indicated that the glucose-fucose disaccharide modification on TSRs is essential for ADAMTS20 folding/secretion. | PMID:31600785 | Human molecular genetics |
| 2023 | High | ADAMTS20 (together with ADAMTS9) cleaves MT1-MMP (membrane type 1-matrix metalloproteinase) at the Tyr314-Gly315 bond in the MT1-MMP hinge region (between catalytic and hemopexin domains) and at a second site in the hemopexin domain, dependent on hinge O-glycosylation. This shedding was restored by re-expression of ADAMTS20 in gene-edited ADAMTS9/20-deficient RPE-1 cells. Loss of ADAMTS9/20 led to increased MT1-MMP retention on the cell surface and increased pro-MMP2 activation. | PMID:37169079 | Molecular & cellular proteomics |

## Citations

- PMID:10588887
- PMID:12514189
- PMID:12562771
- PMID:15556862
- PMID:18454205
- PMID:25080592
- PMID:31600785
- PMID:37169079
