# RIOK3 — curation notes

Reviewed with RIOK1, RIOK2, SBDS and EIF6 as a cytoplasmic subunit maturation batch.
RIOK3 is the family member that has diverged furthest, and the only one with a
demonstrated kinase substrate in trans.

## The current core is the 2025 quality-control work

Three 2025 papers, already curated into UniProt, reframed what this gene is for. When
initiation complexes fail to become elongation-competent 80S ribosomes
[source: PMID:40022732 "The initiation-specific ribosome-associated quality control pathway (iRQC) is activated when translation initiation complexes fail to transition to elongation-competent 80S ribosomes."],
RNF10 monoubiquitinates RPS2 and RPS3 and RIOK3 reads that mark
[source: file:human/RIOK3/RIOK3-uniprot.txt "Acts downstream of RNF10: specifically recognizes and binds RPS2/us5 and RPS3/us3 monoubiquitinated by RNF10, promoting degradation of the 40S ribosomal subunit in a kinase-dependent manner"],
leading to subunit degradation and 18S decay
[source: file:human/RIOK3/RIOK3-uniprot.txt "Serine/threonine-protein kinase involved in a ribosome quality control that takes place when ribosomes have stalled, leading to 18S non-functional rRNA decay and degradation of the 40S ribosomal subunit"].
The triggers are subunit imbalance and the GCN2 stress response
[source: file:human/RIOK3/RIOK3-uniprot.txt "The RNF10-RIOK3 ribosome quality control takes place in response to ribosome subunit imbalance or downstream the EIF2AK4/GCN2-mediated integrated stress response (ISR)"],
"The integrated stress response regulates 18S nonfunctional rRNA decay in mammals." (PMID:39947182),
"RNF10 and RIOK3 facilitate 40S ribosomal subunit degradation upon 60S biogenesis disruption or amino acid starvation." (PMID:40022732).

`GO:0140036` ubiquitin-modified protein reader activity is the core MF — it names what
RIOK3 actually recognises, which a kinase or binding term would not.

Both relationships to 18S rRNA are kept, with opposite signs: `GO:0030490` maturation
of SSU-rRNA (RIOK3 sits on cytoplasmic pre-40S particles
"Human RioK3 is a novel component of cytoplasmic pre-40S pre-ribosomal particles." (PMID:22418843))
and `GO:0070651` nonfunctional rRNA decay. A factor on cytoplasmic 40S particles can
plausibly help finish good ones and destroy bad ones, and the rows rest on separate
evidence. How it tells them apart is recorded as part of the knowledge gap.

## The kinase rows are stronger here than in the paralogues

RIOK1 and RIOK2 have only autophosphorylation. RIOK3 has a named substrate and a named
residue [source: PMID:25865883 "we identified RIO kinase 3 (RIOK3) as a protein kinase that phosphorylates the MDA5 C-terminal region"],
[source: file:human/RIOK3/RIOK3-uniprot.txt "Phosphorylates IFIH1 on 'Ser-828' interfering with IFIH1 filament assembly on long dsRNA and resulting in attenuated IFIH1-signaling"],
and the quality-control step is kinase-dependent. `GO:0003824` catalytic activity is
still `TOO_GENERAL`, on the same reasoning as in the other two reviews.

## The immune cluster points both ways, and that is not an error

Worth stating plainly rather than glossing:

- **Positive**: "RIOK3 is an adaptor protein required for IRF3-mediated antiviral type I interferon production." (PMID:24807708),
  with [source: PMID:24807708 "RIOK3 knockdown blocks both cytosolic double-stranded B-form DNA and double-stranded RNA-induced IRF3 activation and IFN-β production."]
  and [source: PMID:24807708 "knockdown of RIOK3 inhibits cellular antiviral responses against both DNA and RNA viruses (herpesvirus and influenza A virus)"].
- **Negative**: "RIOK3-mediated phosphorylation of MDA5 interferes with its assembly and attenuates the innate immune response." (PMID:25865883),
  with [source: PMID:25865883 "RIOK3 knockout strongly enhanced type I IFN and IFN-inducible gene expression following measles virus infection"].

Both are in UniProt and both can hold, because they are different jobs: a structural
adaptor recruiting TBK1 to IRF3
[source: file:human/RIOK3/RIOK3-uniprot.txt "possibly by acting as an adapter protein essential for the recruitment of TBK1 to IRF3"],
and a kinase damping one upstream sensor. All of these rows are `KEEP_AS_NON_CORE`.

I checked the `GO:1990786` cellular response to dsDNA row specifically, since a dsRNA
paper supporting a dsDNA term looks like the shape of an over-propagation. It is not:
the full text tests B-form DNA explicitly, as the quote above shows.

## The chromosome segregation row

`GO:0007059` is a TAS citing a 1998 paper
"Isolation of the Aspergillus nidulans sudD gene and its human homologue." (PMID:9602165).
The study was of the *Aspergillus* bimD6 mutant
[source: PMID:9602165 "At a restrictive temperature, the chromosomes of bimD6 mutant strains fail to attach properly to the spindle microtubules, and the mutant also displays a high rate of chromosome loss."],
and sudD — whose human homologue is this gene — is an extragenic **suppressor** of it.

Suppressing a segregation mutant is a genetic relationship, not participation in
segregation, and the phenotype quoted belongs to bimD6. Nothing in the subsequent human
literature returns to it, and UniProt's FUNCTION text says nothing about chromosomes.

`MARK_AS_OVER_ANNOTATED`, with the defect recorded at `SUSPECTED` / `CHECK` rather than
as an assertion. Under the project's rule on claiming a wrong reference, this is a case
where the unread part of the paper *could* overturn the claim: a TAS needs only an
author statement, the full text is not cached, and the paper does discuss the human
homologue, so the authors may have said something about it that supports the row.
