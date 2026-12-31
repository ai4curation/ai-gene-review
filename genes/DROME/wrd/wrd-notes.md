# wrd (well rounded / PP2A-B', Drosophila melanogaster) curation notes

Accession: Q8IN89 (TrEMBL, FBgn0042693). `just fetch-gene DROME wrd` resolved to A0A0B4KHB9 (13 GOA rows);
the expected accession Q8IN89 has 23 GOA rows and was used, as instructed.

Deep research: `wrd-deep-research-falcon.md` (falcon; completed after a wrapper timeout message). It confirms Wrd as a non-catalytic B56 targeting subunit with S6K as the best-supported direct substrate, notes that Wrd (unlike Wdb) was not detected on meiotic chromosomes by immunofluorescence, and reports 2024 evidence that PP2A-Wrd stabilizes Expanded and can promote Hippo signaling, i.e. a context-dependent sign that conflicts with the negative regulation of hippo signaling IMP row; that row is therefore kept as non-core rather than accepted.

## Literature journal

- Insulin/TOR: [source: PMID:20444422 "PP2A-B' knockout flies have elevated S6K phosphorylation and exhibit phenotypes typical of elevated insulin signaling such as reduced total body triglycerides and reduced longevity"] [source: PMID:20444422 "specifically targets the PP2A holoenzyme to dephosphorylate S6K"].
- Synapses: [source: PMID:16957085 "Endogenous Wrd protein is present in the larval nervous system and muscle and is enriched at central and neuromuscular synapses"] [source: PMID:16957085 "wrd is required for normal synaptic development; in its absence, there are fewer synaptic boutons and there is a decrease in synaptic strength"] [source: PMID:24948803 "we demonstrate that it mediates the interaction of Liprin-α with PP2A holoenzyme and the Liprin-α-dependent synaptic localization of PP2A"].
- Meiosis: [source: PMID:34297127 "PP2A-B56, which has a B subunit encoded by two partially redundant paralogs, wdb and wrd, is also required for maintenance of sister chromatid cohesion, establishment of end-on microtubule attachments, and metaphase I arrest in oocytes"] [source: PMID:33382409 "Fbxo42 depletion increases PP2A-B56 (Wrd) levels, which destabilize the synaptonemal complex"].
- NOT sex comb: [source: PMID:19563886 "Adults and larvae homozygous for PP2A-B'(Delta) showed no decrease in SCR activity"].

## Decisions

- Signal transduction (InterPro2GO) marked over-annotated; organismal/contextual processes kept as non-core; NMJ development, insulin pathway, PP2A complex, regulator/activator activity accepted.
