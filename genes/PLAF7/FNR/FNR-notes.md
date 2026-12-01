# FNR curation notes

## Evidence summary

FNR/C6KT68 is the P. falciparum apicoplast ferredoxin-NADP(+) reductase. The
enzyme has a predicted apicoplast transit peptide, a ferredoxin reductase
FAD-binding domain, an FNR nucleotide-binding domain and a curated EC 1.18.1.2
ferredoxin-NADP(+) reductase reaction in `FNR-uniprot.txt`.

All four FNR publications in the local cache are abstract-only, so this review
quotes only the abstracts and UniProt's curated Swiss-Prot comments. The 2005
FEBS Letters paper reconstituted P. falciparum LytB/IspH activity with an
NADPH-dependent electron-transfer system made of ferredoxin and FNR
[PMID:16289098]. That supports direct participation in MEP-pathway isoprenoid
precursor synthesis, not the existing `GO:0010322` regulation wording.

The two 2007 papers support the exact reductase activity and cofactor logic:
Kimata-Ariga et al. showed that recombinant PfFNR selectively transfers
electrons to P. falciparum ferredoxin in an NADPH-dependent reconstituted assay
[PMID:17251200], while Milani et al. characterized recombinant PfFNR
kinetically and crystallographically and found an inactive disulfide-linked
homodimer that can be reduced back to the active enzyme [PMID:17258767].
Balconi et al. later compared the FNR/Fd electron-transfer system and discussed
redox-dependent monomer/dimer interconversion as a possible apicoplast
regulatory mechanism, still needing in vivo testing [PMID:19523113].

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0004324 ferredoxin-NADP+ reductase activity` | `ACCEPT` | Exact EC/Rhea activity for the apicoplast NADPH-to-Fd reductase. |
| `GO:0008937 ferredoxin-[NAD(P)H] reductase activity` | `MODIFY` to `GO:0004324` | Direct biochemical evidence resolves the broader ferredoxin reductase term to the NADPH-dependent reaction. |
| `GO:0009055 electron transfer activity` | `MODIFY` to `GO:0004324` | True, but the same paper supports the exact FNR reaction. |
| `GO:0010322 regulation of isopentenyl diphosphate biosynthetic process, methylerythritol phosphate pathway` | `MODIFY` to `GO:0019288` | FNR provides electrons to the MEP-pathway LytB/IspH enzyme rather than regulating the pathway. |
| `GO:0016491 oxidoreductase activity` | `TOO_GENERAL` | Broad InterPro2GO parent of the exact FNR activity. |
| `GO:0020011 apicoplast` | `ACCEPT` | Correct location for the bipartite-targeted plastidic FNR. |
| `GO:0005515 protein binding` | `REMOVE` | The FNR-Fd interaction is part of the reductase reaction, but bare protein binding is uninformative. |
| `GO:0042802 identical protein binding` | `MODIFY` to `GO:0042803` | The self-interaction is oxidative homodimerization, producing an inactive dimer whose physiological relevance is unconfirmed. |
| `GO:0071949 FAD binding` | `ACCEPT` | FAD is the curated cofactor and is resolved in PfFNR structures. |

## PANTHER and PAINT note

UniProt places FNR in `PTHR43314`, but the current PLAF7 GOA snapshot has no IBA
rows for FNR. If PAINT already has a `GO:0004324` node in this family, PfFNR is
another example of the PLAF7 IBA export gap. If not, PTHR43314 is a candidate
for a conservative FNR molecular-function assertion, while the MEP-pathway
biological-process annotation should be placed only on a node whose descendants
are apicoplast/plastid reductases known to feed LytB/IspH rather than all type 1
FNR homologs.
