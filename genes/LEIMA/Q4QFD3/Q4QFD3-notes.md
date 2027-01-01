# LmjF15.0520 / ISP3 (Q4QFD3) - Leishmania major - curation notes

**Manual literature review:** `just deep-research LEIMA Q4QFD3 --provider
perplexity` failed in this workspace because the installed deep-research client
only exposed the `claude_code` provider. I reviewed the seeded UniProt/GOA files,
the cached full text for PMID:19016791, the current Q4QFD4 and ISP1 sibling
reviews, and the PTHR35890 cached PAINT files manually.

## Identity

- UniProt Q4QFD3, ECOT3_LEIMA, 381 aa, ORFNames `LmjF15.0520` and
  `LmjF_15_0520`.
- The Leishmania ecotin literature calls this locus **ISP3**.
- Domain and family calls agree on an N-terminal ecotin/I11 fold:
  MEROPS I11.004, Pfam PF03974, InterPro `IPR005658` and PANTHER
  `PTHR35890:SF3`.
- Eschenlauer et al. identified ISP3 as the third L. major ecotin-like gene and
  noted that, unlike ISP1 and ISP2, it has a parasite-specific C-terminal
  extension:
  [source: PMID:19016791 "ISP3 is predicted to encode a 41.8 kDa protein, with an ecotin-like domain at the N-terminal end of the protein. The C-terminal domain of the protein does not have sequence identity with known proteins or motifs."].

## Molecular function and expression

- The only existing molecular-function row is the InterPro2GO
  `GO:0004867 serine-type endopeptidase inhibitor activity` assertion from
  `IPR005658`.
- The ecotin-domain inference is reasonable, especially because the neighboring
  ISP2 paralog has been assayed as a serine peptidase inhibitor, but full-length
  ISP3 has not been directly assayed. Eschenlauer et al. expressed and purified
  an N-terminal truncated ISP3, and the same study reported kinetic constants for
  ISP2:
  [source: PMID:19016791 "Recombinant ISP1, ISP2 and truncated ISP3 (rISP1, rISP2, rISP3), each with an N-terminal histidine tag, were expressed and purified from E. coli."]
  [source: PMID:19016791 "rISP2 was found to inhibit the human SPs, NE, trypsin and chymotrypsin, with Kis of 7.7 (±1.4) nM, 83 (±2.3) nM and 19 (±4.2) nM respectively."].
- ISP3 lacks the canonical ecotin P1 reactive methionine, but the 2009 sequence
  alignment still found conservation in ecotin secondary binding-site loops:
  [source: PMID:19016791 "The P1 reactive site methionine of ecotin occurs in L. major ISP2, but not ISP1 or ISP3 (Fig. 1B)."]
- ISP3 protein was undetectable in the 2009 western blot survey, while the same
  antibody detected episomally overexpressed ISP3
  [source: PMID:19016791 "ISP3 was not detected in any of the life cycle stages of the parasite. The antipeptide antibody, however, was able to detect ISP3 when it was overexpressed in procyclic promastigotes using an extra-chromosomal construct (Fig. 2)."].

## Biological process

- The `GO:0042784 symbiont-mediated suppression of host complement activation`
  IMP row is unsupported for ISP3. The cited paper made an `isp2/isp3` double
  mutant and assayed macrophage uptake, delayed early intracellular growth, CR3
  blocking, footpad burdens, and lymph-node burdens. It did not assay complement
  activation.
- The phenotype is not ISP3-specific. The 2009 work did not detect endogenous
  ISP3 and rescued the double mutant by reintroducing both loci. Later ISP2 work
  and the current Q4QFD4 review assign the early macrophage effect much more
  strongly to ISP2.

## PANTHER and PAINT

- PTHR35890:SF3 is the all-ecotin subfamily: it contains L. major ISP1, ISP2,
  and ISP3 along with E. coli ecotin `P23827`. PTHR35890's PAINT table places
  both current IBD rows, `GO:0004867` and `GO:0030288`, at `PTN002185576`, a
  Gammaproteobacteria node seeded by `P23827`, so the missing GO:0004867 IBA on
  Q4QFD3 is a PAINT scoping gap rather than a Leishmania-specific IRD/IKR loss.
- `just paint-losses LEIMA Q4QFD3` reported no IRD or IKR loss on the Q4QFD3
  lineage.
- A candidate PAINT request should ask whether a kinetoplastid, Leishmania, or
  pan-ecotin PTN node can carry GO:0004867 while keeping ISP3 flagged as inferred
  until it is assayed.

## Annotation decisions

- `GO:0004867`, InterPro IEA: **ACCEPT**. The ecotin-family signature supports a
  broad serine-type endopeptidase inhibitor inference, but no substrate-specific
  molecular function or host-process term is warranted.
- `GO:0042784`, GeneDB IMP to PMID:19016791: **REMOVE**. The row overstates a
  double-mutant macrophage-uptake study as complement suppression by ISP3.
