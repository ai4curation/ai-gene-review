# FD curation notes

## Evidence summary

FD/Q8IED5 is the Plasmodium falciparum apicoplast [2Fe-2S] ferredoxin. The
UniProt record curates it as a nucleus-encoded precursor with an apicoplast
transit peptide, one 2Fe-2S cluster, the mature chain and binding residues from
the 1IUE structure, and membership in the 2Fe2S plant-type ferredoxin family.

`just fetch-gene` found twelve current GOA rows and fetched PANTHER family
`PTHR43112` as a generated side effect for local triage only. That PANTHER
family is an InterPro LLM-generated family record, not a reviewed PAINT family
review, so the curation below uses the GOA, UniProt and publication evidence.

All five FD publications in the local cache are abstract-only, so the review
quotes only their abstracts plus UniProt's curated Swiss-Prot comments. The
2005 FEBS Letters paper reconstituted P. falciparum LytB/IspH activity with the
FNR/Fd redox system and reports that LytB and ferredoxin form a stable complex
[PMID:16289098]. The 2007 Journal of Biochemistry paper cloned and
characterized the P. falciparum FNR/Fd pair, solved the Fd backbone structure
and showed that PfFNR can reduce PfFd in an NADPH-dependent system
[PMID:17251200]. The 2009 FEBS Journal paper treats plastidic FNR/Fd as a
short apicoplast electron transport chain that supplies reducing power to
isoprenoid precursor synthesis [PMID:19523113].

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005515 protein binding` | `REMOVE` | The FNR-Fd and LytB-Fd interactions are true, but bare protein binding adds no information beyond FD's electron-transfer activity. |
| `GO:0009055 electron transfer activity` | `ACCEPT` | Core molecular function; GO has no exact small-ferredoxin donor activity. |
| `GO:0020011 apicoplast` | `ACCEPT` | Correct location for the apicoplast ferredoxin precursor. |
| `GO:0022900 electron transport chain` | `ACCEPT` | FNR/Fd is a short apicoplast redox chain. |
| `GO:0051536 iron-sulfur cluster binding` | `MODIFY` to `GO:0051537` | Correct but less specific than the 2Fe-2S cluster curated on FD. |
| `GO:0051537 2 iron, 2 sulfur cluster binding` | `ACCEPT` | Exact cofactor for this ferredoxin. |
| `GO:0071949 FAD binding` | `ACCEPT` | The negative row is consistent with Fd being the [2Fe-2S] carrier and FNR being the FAD-containing reductase; the abstract-only cache does not show the direct negative assay, so the review defers to UniProt's full-text read. |

## PANTHER and PAINT note

The current PLAF7 QuickGO snapshot has no IBA rows for FD even though UniProt
places the entry in `PTHR43112:SF3`. If PAINT already has electron-transfer and
2Fe-2S nodes in this family, FD is another PLAF7 IBA export-gap example. If
not, the candidate request is to place `GO:0009055 electron transfer activity`
and `GO:0051537 2 iron, 2 sulfur cluster binding` on the node covering
apicoplast/plastid small ferredoxins, with `GO:0020011 apicoplast` restricted
to an apicomplexan branch.

## Deep research

`just deep-research-falcon PLAF7 FD --fallback perplexity-lite` failed in this
checkout because neither the Falcon nor Perplexity provider was available. The
manual review therefore used the current UniProt and QuickGO fetches, the
cached PMID abstracts, and the already merged PLAF7 FNR and LytB reviews for
context about the other members of the FNR/Fd/LytB redox chain.
