# QSP1 manual notes

## Scope and scaffold

- Target: *Cryptococcus neoformans* H99 QSP1 / CQS1 / CNAG_03012, UniProtKB:J9VPP4.
- `just fetch-gene CRYN9 QSP1` created a three-row GOA scaffold. All existing rows assert `GO:0005576 extracellular region`: two UniProtKB EXP rows from PMID:17462010 and PMID:27212659 plus one UniProtKB-SubCell IEA row from GO_REF:0000044.
- The fetched UniProtKB record has no PANTHER `DR` line, and the scaffold has no PAINT IBA rows. The review therefore rests on primary Cryptococcus experiments and the UniProt SubCell mapping, not PAINT.
- I attempted `just deep-research CRYN9 QSP1 --provider perplexity --timeout 60`; the uvx deep-research client failed because it could not find `templates/gene_research_go_focused.md` in that runtime. I did not create a provider-named research file by hand.

## Literature read

PMID:17462010 is the Qsp1 discovery paper. The repository cache is abstract-only, so the review uses only abstract-level statements. The key extracellular evidence is that a low-cell-density `tup1Delta` growth defect "was rescued by the culture filtrate from a high cell density tup1Delta culture and the active molecule in this culture filtrate was identified to be an oligopeptide composed of 11 amino acids."

PMID:27212659 is the main H99 functional paper. It directly detected Qsp1 in wild-type culture supernatants by immunoblotting, quantified density-dependent accumulation in culture supernatants by ELISA, mapped Pqp1 as the extracellular processing protease, showed that Opt1 is required for the Qsp1 response, and showed that intracellular expression of the mature peptide complements multiple `qsp1` null phenotypes.

PMID:21402362 is upstream context only. It defined part of the Gat201 virulence-regulatory network but did not directly characterize QSP1.

PMID:29784977 extends Qsp1 quorum-sensing biology to Cryptococcus sexual reproduction. It supports the Qsp1/Cqs2 signaling branch during bisexual and unisexual mating but is not needed for the extracellular localization rows.

PMID:32956370 refines the intracellular response after Qsp1 uptake by showing that Qsp1 controls the genomic association of Cqs2, Liv3 and Nrg1. It still leaves the direct intracellular target of mature Qsp1 unresolved.

## Curation decisions

- ACCEPT both experimental `extracellular region` rows. Lee et al. identified the active peptide in high-density culture filtrate, and Homer et al. directly detected Qsp1 in H99 supernatants.
- ACCEPT the UniProtKB-SubCell `extracellular region` projection because it maps the reviewed UniProt `Secreted` location, which cites the same direct culture-filtrate and supernatant studies.
- Propose `GO:0009372 quorum sensing` from Homer et al.'s H99 deletion and rescue experiments. The term captures the core autoregulatory cell-density signaling process better than narrower downstream phenotypes such as cell-wall stress sensitivity, secreted protease changes or mating.
- Do not propose a direct molecular-function term. Mature Qsp1 acts after Opt1-dependent import, but the intracellular target that reads the peptide remains unknown.
