# TPR (trypanothione reductase), Leishmania donovani, UniProt P39050

Automated Falcon and perplexity-lite deep research were unavailable in this
environment, so this is a manual literature review from the UniProtKB/Swiss-Prot
record, the local PTHR42737 family review, and cached primary publications.

## Identity and family

- UniProt P39050 is the reviewed 491-aa *L. donovani* trypanothione
  reductase, EC 1.8.1.12. UniProt lists `TPR`, `Trypanothione reductase`, the
  exact trypanothione/NADP(+) Rhea reaction, FAD as a by-similarity cofactor,
  homodimerization, and cytoplasmic localization.
- Taylor et al. cloned the single-copy *L. donovani* gene and found a 2.6-kb
  transcript and 52-kDa protein; the abstract reports that the sequence
  conserves the NADPH/FAD and redox-active residues and that high-copy pTEX
  expression caused a 14-fold increase in TR activity [PMID:7935607].
- InterPro `IPR001864` and NCBIfam `TIGR01423` identify the trypanothione
  reductase signature. PANTHER places P39050 in `PTHR42737:SF2` named
  `GLUTATHIONE REDUCTASE`; that is a fold-level placement shared with
  kinetoplastid TryRs and canonical GRs, not evidence that P39050 reduces GSSG.

## Substrate specificity

- Jones et al. characterized *T. brucei* TryR and compared it with *T. cruzi*
  TryR. They explicitly state that the biochemical properties are consistent
  with trypanothione reductases from other trypanosomatids, including
  *L. donovani*, and highlight the strong preference for trypanothione
  disulfide over glutathione disulfide [PMID:19747949].
- The PTHR42737 family review already records the same SF2 leakage for
  trypanosomatid TryR: the glutathione reductase node correctly applies to
  canonical GRs but should not be projected onto kinetoplastid trypanothione
  reductases. The *L. donovani* P39050 review makes the same local decision as
  the earlier *T. brucei* P39051 review: remove `GO:0004362
  glutathione-disulfide reductase (NADPH) activity` and laterally replace
  `GO:0006749 glutathione metabolic process` with `GO:0046206 trypanothione
  metabolic process`.

## Redox and oxidant-detoxification role

- The trypanothione/TryR system substitutes for the glutathione/glutathione
  reductase system in kinetoplastids and provides an intracellular reducing
  environment [PMID:10672177].
- Tetracycline-regulated *T. brucei* `TRYR` depletion made cells unable to grow
  below 10% wild-type TryR activity and hypersensitive to hydrogen peroxide
  [PMID:10672177]. That is ortholog evidence for keeping cell redox homeostasis
  and the oxidative-stress response on *L. donovani* TPR, not host infection or
  virulence process terms.
- Dumas et al. attempted to create *L. donovani* TR-null mutants by targeted
  disruption but recovered a partial trisomy for the TR locus instead; the
  resulting *L. donovani* and *L. major* partial mutants had reduced TR activity
  and poor intracellular macrophage survival when macrophages produced reactive
  oxygen intermediates [PMID:9184206].
- Tovar et al. used heterologous expression of a trans-dominant mutant
  *Trypanosoma cruzi* enzyme to deplete active L. donovani TryR. These
  recombinants regenerated dihydrotrypanothione poorly after diamide oxidation
  and had decreased survival in activated macrophages [PMID:9560272].
- A second Tovar et al. targeted-replacement paper showed that precise
  replacement of the L. donovani `tryA` locus required simultaneous episomal
  `tryA` expression, supporting an essential cellular role for TryR
  [PMID:9720880].

## Localization

- UniProt curates P39050 as cytoplasmic, and the enzyme is soluble. The
  N-terminus begins directly with the FAD-binding Rossmann region and the
  C-terminus is `LSSNL`, not a canonical PTS1.
- A specific mitochondrial pool was not found in the cached Leishmania TPR
  papers. The TreeGrafter mitochondrion row is probably inherited from
  dual-targeted GRs in PTHR42737, but a minor mitochondrial trypanothione
  reductase pool cannot be excluded for this gene from the available cache.
