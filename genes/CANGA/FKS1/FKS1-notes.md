# CANGA FKS1 notes

`FKS1` is UniProt `Q6FTN8` / `CAGL0G01034g`, one of three *N. glabratus*
GT48/FKS paralogs and one of the two major functionally redundant glucan-synthase
catalytic subunits. `just fetch-gene CANGA FKS1` seeded 14 rows: automated FKS
family calls, one direct plasma-membrane row from the 2026 native membrane study,
an ND molecular-function root, and five CGD `GO:0071466` rows from clinical
echinocandin-resistance studies.

Like the rest of `CANGA`, there is no PAINT IBA in the fetched GOA. The
`PANTHER:PTN000787445` TreeGrafter rows were therefore checked against the
PTHR12741 PAINT IBD rows and the *C. glabrata* primary papers rather than
treated as reviewed IBA transfer.

## Evidence notes

- Garcia-Effron et al. studied 13 *C. glabrata* strains with `FKS1` and `FKS2`
  hotspot mutations and found reduced drug sensitivity of the mutant
  beta-1,3-glucan synthases [source: PMID:19546367 "amino acid substitutions in Fks1p and Fks2p reduced drug sensitivity in mutant 1,3-beta-D-glucan synthase"]. The cache is abstract-only, but the abstract directly names both
  Fks proteins and the measured enzyme.
- A 2026 cryo-ET/proteomics study extracted crude membranes from CBS 138 and
  found Fks1 and Fks2 among the most abundant large integral plasma-membrane
  candidates [source: PMID:41087328 "top six candidates are Fks1, Fks2, Aqy1, Pma1, Inp53, and Osh2"]. This is the direct evidence behind the CGD
  plasma-membrane row.
- The S. cerevisiae structural papers provide conserved support that fungal FKS
  proteins are the membrane catalytic subunits of the Rho1-regulated
  beta-1,3-glucan synthase holoenzyme [source: PMID:36949198 "active site of the enzyme at the membrane-cytoplasm interface"] [source: PMID:40021629 "GS holoenzyme comprises the glycosyltransferase FKS1 and its regulatory factor Rho1"].
- A 2026 C. glabrata FKS1/FKS2 expression study frames FKS1 and FKS2 as the
  two functionally redundant glucan-synthase paralogs and FKS3 as a third,
  minimally expressed paralog [source: PMID:40525410 "The third GS subunit paralog, FKS3, has not been implicated in resistance"]. It also reports that the
  Garcia-Effron et al. qRT-PCR primers assigned to FKS1 and FKS2 had been
  swapped, so this review uses Garcia-Effron only for the mutant
  glucan-synthase kinetics quoted in the abstract.
- The xenobiotic-response rows all come from resistant clinical isolate or
  mutant glucan-synthase work [PMID:19546367, PMID:20145084, PMID:20368396,
  PMID:20421445, PMID:20534798]. These papers support FKS as the echinocandin
  target, but hotspot alleles and elevated MICs are not a native wild-type
  cellular response to xenobiotic stimulus.

## Curation decisions

- Keep the exact `GO:0003843` beta-1,3-glucan synthase activity,
  `GO:0000148` complex, and `GO:0005886` plasma-membrane rows.
- Remove the MF ND row as stale because the FKS1 molecular function is known.
- Modify generic `GO:0006075`, `GO:0046527`, and `GO:0051278` rows to the
  specific reaction or fungal cell-wall beta-1,3-glucan process.
- Mark all `GO:0071466` rows as over-annotated. They should be evidence for the
  drug-target nature of mutant FKS alleles, not process annotations on the
  wild-type gene.
