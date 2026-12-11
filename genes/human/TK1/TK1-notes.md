# TK1 (Thymidine kinase, cytosolic) - review notes

UniProtKB: P04183 (KITH_HUMAN). HGNC:11830. EC 2.7.1.21.

Deep-research providers were not available in this workstream, so this compact review is
grounded in the seeded GOA, UniProt/Swiss-Prot, Reactome and the GOA-cited cached
publications.

## Core biology

TK1 is the cytosolic thymidine kinase. Reactome states the direct reaction exactly:
"Cytosolic thymidine kinase 1 (TK1) catalyzes the reaction of thymidine and ATP to
form TMP (thymidine 5'-monophosphate) and ADP." UniProt records the same Rhea
reaction, `thymidine + ATP = dTMP + ADP + H(+)`.

This is the dTMP salvage step for cytosolic pyrimidine deoxyribonucleotide salvage.
The structural paper by Segura-Pena et al. reports that "Human thymidine kinase 1
(hTK1) and structurally related TKs from other organisms catalyze the initial
phosphorylation step in the thymidine salvage pathway." Reactome places the reaction
in the cytosol, matching the UniProt `SUBCELLULAR LOCATION: Cytoplasm.` comment.

The same active site also phosphorylates nucleoside-analogue prodrugs. UniProt notes
AraC and AZT activation, and PMID:22385435 reports that AZT is a measurable human TK1
substrate in the same comparative active-site work that supports the direct TK1 activity.

## Oligomeric regulation

TK1 is active as a homotetramer. Li et al. tested the mitotic Ser-13 phosphosite with
the S13D phosphomimetic, finding that it decreased ATP activation and thymidine
substrate affinity and "perturbed ATP-induced tetramerization of TK1." The abstract
also states that "the dimeric form of TK1 is less active than the tetrameric," which
supports keeping homotetramerization as a non-core regulatory/assembly process.

FZR1/CDH1 recognition is the second well-characterized cell-cycle control arm.
PMID:14701726 showed that the C-terminal KEN box is required for human TK1 mitotic
degradation and interaction with Cdh1/FZR1, and UniProt records APC/C-FZR1-dependent
polyubiquitination and proteasomal degradation. I did not add `GO:0031625 ubiquitin
protein ligase binding`: FZR1 recognizes TK1 as a degradation substrate, not as TK1's
own adaptor or effector.

PMID:20554529 reports TK1 nuclear localization after genotoxic insults in tumor cells.
That makes the GOC-inferred `nucleus` row biologically credible as a stress-associated
non-core location, even though the inference currently comes from a UniProt
`GO:1904860 DNA synthesis involved in mitotic DNA replication` row that overstates TK1's
role: TK1 supplies dTMP upstream of replication but does not directly catalyze DNA
synthesis.

## Annotation review summary

The five thymidine kinase activity rows all describe the core molecular function and
are accepted. The PANTHER dTMP salvage IBA from PTN000154158 is also accepted because
it names the direct process made by the TK1 reaction. The generic `nucleobase-containing
compound metabolic process` row is true but too general beside dTMP salvage. The
`thymidine metabolic process` row is accepted because it directly names metabolism of
TK1's nucleoside substrate. The `thymidine biosynthetic process` row has the direction
backwards and is modified to dTMP salvage because TK1 consumes free thymidine to make
dTMP.

The Reactome cytosol row is accepted; the UniProt cytoplasm mapping is true but too
general, and the GO_REF:0000108 nucleus inference is kept only as a non-core
stress-associated localization because it is generated from the over-annotated
DNA-synthesis row rather than from direct localization evidence.

The four `protein binding` IPI rows are kept as four distinct rows with their original
WITH/FROM partners and removed under the bare-binding policy. The two
`identical protein binding` and two `protein homotetramerization` rows are retained as
non-core claims because homotetramerization regulates catalytic efficiency.
