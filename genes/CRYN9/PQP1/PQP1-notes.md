# PQP1 manual notes

## Scope and scaffold

- Target: *Cryptococcus neoformans* H99 PQP1 / CNAG_00150, UniProtKB:J9VDC2.
- `just fetch-gene CRYN9 PQP1` created seven GOA rows: S8-family serine endopeptidase MF, extracellular region from Homer et al., extracellular region from UniProtKB-SubCell, extracellular region from Eigenheer et al., InterPro proteolysis BP, broad InterPro serine peptidase MF, and an InterPro `membrane` CC row.
- PQP1 is in PANTHER family `PTHR43806`, but there is no terminal PAINT IBA row for *Cryptococcus neoformans* H99. The review therefore uses the PANTHER/InterPro records as domain evidence and Homer et al.'s PQP1-specific experiments as the decisive local evidence.
- I attempted `just deep-research CRYN9 PQP1 --provider perplexity --timeout 60`; the uvx deep-research client failed because it could not find `templates/gene_research_go_focused.md` in that runtime. I did not create a provider-named research file by hand.

## Literature read

PMID:27212659 is the central Pqp1 paper. Homer et al. found CNAG_00150 in their dry-colony screen, named it proQsp1 Protease 1, showed that a `qsp1 pqp1` double mutant can be rescued by mature Qsp1 but not proQsp1, showed that synthetic proQsp1 is processed by wild-type and `qsp1` cells but not `qsp1 pqp1` cells, and found mature Qsp1 LC-MS/MS peaks in wild type but not `qsp1` or `pqp1` culture supernatants. They also measured most proQsp1-like substrate cleavage in intact cells rather than cell-free supernatants.

PMID:17233760 is the Eigenheer et al. extracellular-proteome paper cited for prior Pqp1 extracellular surface association. The local cache is abstract-only and does not name Pqp1, so the review treats it as corroborating location evidence and relies on the Homer et al. Pqp1 experiments for the cellular-component decision.

## Curation decisions

- ACCEPT `GO:0004252 serine-type endopeptidase activity` from the combined S8/PANTHER inference because Homer et al. directly showed Pqp1-dependent proQsp1 cleavage.
- ACCEPT all three `GO:0005576 extracellular region` rows. Homer et al. directly assayed Pqp1 as an extracellular cell-associated protease; the UniProtKB-SubCell IEA row faithfully projects the curated Secreted location; the Eigenheer et al. NAS row is supported by Homer et al.'s summary of that full-text proteomics result.
- ACCEPT broad `GO:0006508 proteolysis`, but MODIFY the broad `GO:0008236 serine-type peptidase activity` row to the more precise `GO:0004252 serine-type endopeptidase activity`.
- MARK_AS_OVER_ANNOTATED the `GO:0016020 membrane` InterPro row. Pqp1 is surface associated, but the fetched UniProt record has no transmembrane segment, GPI anchor or curated membrane location.
- Propose a NEW `GO:0009372 quorum sensing` row because the processed product of Pqp1 is the secreted Qsp1 peptide signal.
