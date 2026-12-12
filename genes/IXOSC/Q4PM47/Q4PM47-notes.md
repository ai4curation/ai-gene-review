# RpS29 / Q4PM47 review notes

## 2026-12-11 curation

`just fetch-gene IXOSC Q4PM47` seeded 19 GOA rows for the reviewed UniProtKB/Swiss-Prot entry Q4PM47, whose record names the Ixodes scapularis gene RpS29 and the protein as small ribosomal subunit protein uS14 / 40S ribosomal protein S29. UniProt traces the 56 amino acid sequence to the Ribeiro et al. salivary-gland EST catalog (PMID:16431279), where the cached abstract reports a transcriptomic survey of Ixodes scapularis salivary glands rather than a direct molecular assay of RpS29 function.

`just deep-research IXOSC Q4PM47 --provider perplexity` failed because this Rosalind runtime exposed only the `claude_code` provider, and `just mod-description-deep-research IXOSC Q4PM47` skipped the gene because no MOD provider is configured for IXOSC. `just fetch-gene-pmids IXOSC Q4PM47` found no PMIDs in the GOA-derived review.

I found no paper that directly assayed I. scapularis RpS29/Q4PM47 molecular activity, small-subunit incorporation, zinc binding, or cytoplasmic-translation function; the only accession-specific publication in UniProt is the Ribeiro et al. salivary-gland EST catalog.

`gene_phylo` placed Q4PM47 in PANTHER PTHR12010:SF2, 40S ribosomal protein S29. All four IBA rows descend from the family root PTN000244187. The structural-constituent row is seeded by six eukaryotic leaves in the Eukaryota branch that contains Q4PM47; the cytosolic-small-ribosomal-subunit row is seeded by eight opisthokont leaves; the cytoplasmic-translation and zinc-ion-binding rows are each single-seeded from the human RPS29 ortholog P62273. `just paint-losses IXOSC Q4PM47` reported no IRD or IKR loss on the Q4PM47 lineage.

The core rows are the conserved uS14 structural molecular function, membership in the cytosolic small ribosomal subunit, and direct participation of that complex in cytoplasmic translation. The zinc-binding rows are also accepted because UniProt transfers one Zn(2+) ion per subunit from human RPS29 and predicts the four corresponding cysteine ligands in Q4PM47.

The broad cytoplasm rows are marked TOO_GENERAL under the eukaryotic cytoplasm policy because this review accepts the more specific cytosolic small ribosomal subunit rows. Cytosol is kept as a true but non-core location; rough endoplasmic reticulum is also kept as non-core because the pig-based rough-ER transfer describes uS14 in ribosomes associated with the rough ER, while the core functional complex remains the cytosolic 40S subunit.

The generic InterPro2GO `ribosome` and `translation` rows are correct but too broad for a eukaryotic small-ribosomal-subunit uS14 protein, so they are modified to `GO:0022627` cytosolic small ribosomal subunit and `GO:0002181` cytoplasmic translation respectively.
