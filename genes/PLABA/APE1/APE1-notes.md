# PLABA APE1 notes

## Summary

APE1 / `PBANKA_0404100` encodes reviewed *P. berghei* `A0A509ADV9` /
`APEX_PLABA`, the AP/ExoA-family DNA repair enzyme orthologous to
*P. falciparum* PfApe1. UniProt curates it as an AP/ExoA family enzyme by
similarity and transfers mitochondrial localization and EC 3.1.11.2 from
`UniProtKB:O97240` [source: file:PLABA/APE1/APE1-uniprot.txt "Belongs to the DNA repair enzymes AP/ExoA family."] [source: file:PLABA/APE1/APE1-uniprot.txt "Mitochondrion {ECO:0000250|UniProtKB:O97240}."]. The P. berghei cache for Verma et al. is
abstract-only, so this review quotes only the abstract from `PMID:33743509`.

The abstract reports that PfApe1 is mitochondrial and has AP-site cleavage,
3'-5' exonuclease, 3'-phosphatase, nucleotide-incision repair and RNA-cleavage
activities [source: PMID:33743509 "PfApe1 localized in the mitochondrion and exhibited AP-site cleavage, 3'-5' exonuclease, 3'-phosphatase, nucleotide incision repair (NIR) and RNA cleavage activities indicating a wider functional role than PfApn1."]. It also says PfApe1's AP-site cleavage and nucleotide-incision repair
activities can work under similar biochemical conditions, consistent with a
role in mitochondrial BER and NIR [source: PMID:33743509 "Unlike APE1, where AP-site cleavage and NIR activities could be mutually exclusive based on pH and Mg2+ ion concentration, PfApe1 was optimally active under similar conditions suggesting that it can function both as an AP-endonuclease in BER and directly cleave damaged bases in NIR under similar physiological conditions."].

In *P. berghei*, Verma et al. deleted `ape1`. The knockout retained gross blood
and mosquito development but was inefficient at initiating blood-stage infection
after sporozoite infection [source: PMID:33743509 "Ape1 knockout (KO) P. berghei parasites showed normal development of blood and mosquito stages. However, inoculation of mice with Ape1 KO salivary gland sporozoites revealed a reduced capacity to initiate blood stage infection. Ape1 KO parasites underwent normal liver stage development until merozoites egressed from hepatocytes."]. The
abstract attributes the delayed pre-patent period to impaired infection of
erythrocytes by ape1 knockout merosomes [source: PMID:33743509 "Our results indicated that the delay in pre-patent period was due to the inability of Ape1 KO merosomes to infect erythrocytes efficiently."].

## Curation decisions

- Accept `GO:0003906`, `GO:0008311`, `GO:0006284` and `GO:0005739` by
  orthology from PfApe1 and from the Swiss-Prot transfer from `O97240`.
- Treat the broad catalytic row as correct but too general once the
  AP-endonuclease and exonuclease rows are retained. Modify the `IPR004808`
  nuclease and PANTHER phosphoric-diester hydrolase rows to specific
  AP-endonuclease and 3'-5' exonuclease activities.
- Modify generic `GO:0006281` DNA repair to `GO:0006284` base-excision repair;
  the AP endonuclease family signature and the PfApe1 abstract point to BER
  rather than only to an undifferentiated DNA repair process.
- Keep the mitochondrial localization at the root organelle term. A matrix
  location is plausible for soluble mitochondrial DNA repair, but the transit
  peptide is transferred from the same PfApe1 record as the root mitochondrial
  localization, so the review does not add a separate matrix IC row from two
  non-independent lines.
- Do not add NEW 3'-phosphatase, RNase H-like or nucleotide-incision-repair
  rows from the abstract-only PfApe1 paper. UniProt transfers the
  3'-phosphatase and RNase-H-like activities by similarity, and the abstract
  also reports NIR on PfApe1, but those activities are absent from PbAPE1 GOA
  and should be revisited when full text is available.
- Mark the TreeGrafter `GO:0005634` nucleus row as over-annotated. The
  Plasmodium-specific evidence available here localizes PfApe1 to the
  mitochondrion and UniProt transfers that mitochondrial localization to PbAPE1;
  no P. berghei or P. falciparum nuclear APE1 pool is documented in the cached
  evidence.

## PANTHER and PAINT

PbAPE1 carries `PTHR22748` / `PTHR22748:SF6` in UniProtKB. QuickGO has
TreeGrafter rows from `PANTHER:PTN001100823` for AP-endonuclease activity,
base-excision repair, broad phosphoric-diester hydrolase activity and nucleus,
but no terminal IBA rows are exported for *P. berghei*. The candidate PAINT
follow-up is to put Plasmodium APE1 under AP-endonuclease and BER annotations
while checking whether the nucleus annotation should be pruned away from the
apicomplexan mitochondrial Ape1 leaf.
