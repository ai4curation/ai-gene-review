# RRM2 notes

Manual evidence synthesis for the PTHR23409 RNR small-subunit review. Automated deep research was not available in this workspace without launching the configured `claude_code` provider, so the review below is based on the cached GOA, UniProt, PAINT, Reactome and publication records.

## Core RNR chemistry

- Human RRM2 is the cell-cycle-regulated R2 small subunit of class I ribonucleotide reductase. The UniProt FUNCTION section summarizes the core division of labor: RRM1/RR1 is the large catalytic subunit and RRM2/RR2 is the small beta subunit whose diferric-tyrosyl radical cofactor is required for catalysis and radical transfer.
- PMID:16376858 directly reconstituted human RRM1/RRM2 and RRM1/RRM2B and found that recombinant hRRM2 and p53R2 both form functional RNR holoenzymes with hRRM1 in a CDP-reduction assay.
- RRM2 functions as a homodimeric beta2 unit. PMID:24253041 reports that the K95E mutation disassembles the RRM2 dimer and inhibits enzyme activity, while the K95E/E98K charge-swap recovers dimerization and activity.
- The cytosolic RNR(M1M2) Reactome events represent the same tetramer in thioredoxin- and glutaredoxin-dependent variants. Reactome records that the relative in vivo contributions of thioredoxin and glutaredoxin are not known, so the glutaredoxin-specific GO:0036175 row is true but less central than the thioredoxin RNR rows.

## Localization

- PMID:12615712 reported RRM2 and p53R2 movement from cytoplasm to nucleus after UV damage and RNR activity in nuclear fractions, which supports the older nucleus annotations as observed but condition-dependent.
- PMID:18997010 re-examined RRM1, RRM2 and RRM2B with three approaches: cytosol/nucleus fractionation, immunofluorescence and fluorescent tags. It found RNR in the cytosol in all cases and argued that dNTPs diffuse to the nucleus or are imported into mitochondria. The core function therefore uses cytosol, not nucleus or nucleoplasm.

## DNA damage and cell-cycle regulation

- RRM2 supplies dNDPs that are consumed during repair DNA synthesis. PMID:12615712 proposes RRM2/RRM1 complex formation after UV, and PMID:22632967 shows that cyclin F down-regulation after DNA damage allows RRM2 accumulation for efficient repair. These support DNA-repair rows as real but contextual consequences of dNTP supply.
- CCNF binds phosphorylated RRM2 in G2/early M and targets it through SCF(cyclin F) to keep dNTP pools balanced. This is regulation of RRM2 abundance, so CCNF/FZR1 interaction rows should not be retained as a generic RRM2 `protein binding` molecular function.

## PAINT and family context

- Human RRM2 sits in PANTHER:PTHR23409:SF20, the vertebrate S-phase RRM2 subfamily. RRM2B/p53R2 is the sister vertebrate small-subunit subfamily, PTHR23409:SF19.
- The current PTHR23409 PAINT snapshot contains PTN001158161 rows for cytosol and deoxyribonucleotide biosynthetic process. The current family paint.tsv does not contain an RNR molecular-function IBD, although the human RRM2 GOA file still has a historical 2020 `GO:0004748` IBA at PTN001158161. The historical row is still biologically correct for RRM2 because direct human reconstitution supports RNR activity.
