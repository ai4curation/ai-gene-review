# RhopH2 notes

## Deep research

`just deep-research-falcon PLAF7 RhopH2 --fallback perplexity-lite` was
attempted on 2026-11-28 after `just fetch-gene`, but this environment only had
the `claude_code` provider available while Falcon and Perplexity were not
configured. No provider-authored deep-research file was created.

## Literature

- **Rhoptry storage and targeting.** Holder et al. isolated the original 140 kDa
  *P. falciparum* rhoptry protein and localized it to merozoite rhoptries rather
  than the merozoite surface [PMID:3887156]. Ghoneim et al. later showed that
  the RhopH2 promoter plus the first 24 amino acids were sufficient to target GFP
  to rhoptries [PMID:17175193].
- **RhopH2 route after invasion.** Counihan et al. used endogenously tagged
  RhopH2 to follow the protein from the parasitophorous vacuole to puncta in the
  host erythrocyte cytoplasm and then to the infected erythrocyte membrane
  [PMID:28252383]. Pasternak et al. refined the trafficking model by showing that
  Clag3 is delivered directly to the host cytoplasm during invasion, whereas
  RhopH2 and RhopH3 are first deposited into the nascent parasitophorous vacuole
  and exported later to assemble with Clag3 at the host cell membrane
  [PMID:35393572].
- **Nutrient uptake.** RhopH2 knockdown reduced sorbitol- and alanine-mediated
  lysis of infected erythrocytes, which is a readout for uptake through the
  parasite-induced new permeability pathways, and depleted essential
  vitamins/cofactors and pyrimidine-biosynthesis intermediates [PMID:28252383].
  RhopH2 is therefore needed for the host-membrane nutrient pathway, but the
  pore-forming subunit and RhopH2-specific molecular activity remain unresolved;
  no channel activity should be asserted directly on RhopH2.

## Orthologs and PANTHER/PAINT

`C0H571` (`PF3D7_0929400`) has no Pfam, InterPro, or PANTHER cross-reference in
UniProtKB, so the PAINT request is classification first: add a Plasmodium RhopH2
family, containing at least the *P. falciparum* `C0H571` and *P. berghei*
`A0A509AKZ5` proteins, then curate rhoptry, symbiont-containing vacuole membrane,
host cell cytoplasm, host cell plasma membrane, and acquisition of nutrients from
host on the supported Plasmodium RhopH2 ancestor. The direct *P. falciparum*
localization and uptake assays provide the load-bearing experimental evidence
[PMID:28252383, PMID:35393572].

The same Counihan et al. study also built a *P. berghei* `PBANKA_0830200`
inducible knockdown and showed ATc-sensitive blood-stage growth and schizont
defects in mice and ex vivo [PMID:28252383]. No *P. vivax* RhopH2 experiment was
found among the cached RhopH2 papers.

*P. falciparum* 3D7 is the only Plasmodium taxon in the current PAINT reference
set. New PAINT assertions to a RhopH2 family would therefore be eligible for
PLAF7 IBA export after classification, but the *P. berghei* ortholog would still
not receive exported terminal IBA rows unless GO/PANTHER expands the PAINT
reference set beyond PLAF7.
