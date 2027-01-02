# MAF1a1 (Toxoplasma gondii ME49, TGME49_279100, S8GJB7) - curation notes

**Note on provenance of these notes:** no provider deep-research file was present for
this review. The review below is a manual reading of the UniProt record, the GOA seed,
PMID:26920761 fetched by `just fetch-gene TOXGM MAF1a1`, and a manual follow-up pass
over the Pernas/Blank/Kelly MAF1 primary literature.

## Seeded annotations

- The GOA file has only two cellular-component rows, both to `GO:0020005`
  symbiont-containing vacuole membrane:
  an EXP row from PMID:26920761 and an IEA row from `GO_REF:0000044` via
  `UniProtKB-SubCell:SL-0193`.
- UniProt S8GJB7 is the reviewed ME49 entry for MAF1a1. It describes the protein
  as a 435-aa precursor with a predicted signal peptide, a single N-terminal
  transmembrane segment, a vacuolar N-terminal domain, and a cytoplasmic
  C-terminal domain. Its curated subcellular location is
  parasitophorous vacuole membrane
  [source: file:TOXGM/MAF1a1/MAF1a1-uniprot.txt "Parasitophorous vacuole membrane"].

## What PMID:26920761 shows

- Adomako-Ankomah et al. examined the expanded MAF1 locus across T. gondii,
  Hammondia hammondi, and Neospora caninum, and introduced the a/b paralog
  nomenclature. MAF1a paralogs are closest to the ME49 TGME49_279100 gene now
  reviewed as MAF1a1 [source: PMID:26920761 "Paralogs belonging to the ... a ... subfamily are most closely related to TGME49_279100"].
- MAF1a is transcribed and translated in the main T. gondii clonal lineages,
  including ME49: antibodies against TgMAF1RHa1 detected protein in all three
  tested strain types, while the MAF1b antibody failed to detect MAF1b in ME49
  [source: PMID:26920761 "antibodies against TgMAF1RHa1 detected protein in all three strains, while antibodies against TgMAF1RHb1 detected protein only in RH and CTG (and not ME49)"].
- To test host mitochondrial association, the authors transiently expressed
  HA-tagged TgMAF1RHa1 and TgMAF1RHb1 in HFF-infecting ME49 parasites and
  Neospora caninum. The TgMAF1RHa1 construct was a chimera with the MAF1RHb1
  promoter, start codon, signal peptide and HA tag fused to the remainder of the
  MAF1RHa1 C terminus [source: PMID:26920761 "For pMAF1RHa, the coding sequence for MAF1RHa was amplified from RH cDNA, cloned, and then used in a splicing by overlap extension (SOE) PCR reaction to fuse the N-terminal portion of MAF1RHb1 gene and the C-terminal portion of the MAF1RHa1 gene"]. TgMAF1RHa1 localized like TgMAF1RHb1 but did not recruit host
  mitochondria [source: PMID:26920761 "TgMAF1RHa1 was unable to mediate HMA in either TgME49 or N. caninum although its protein localization profile was similar to that of MAF1RHb1"].
- The in vivo competition experiment separated TgMAF1RHa1 from the
  HMA-competent TgMAF1RHb1 paralog: TgMAF1RHb1-expressing ME49 parasites gained
  a competitive advantage in mice, but the TgMAF1RHa1-expressing parasites did
  not [source: PMID:26920761 "This competitive advantage was not observed when mice were infected with a mixed population of TgME49 and TgME49:TgMAF1RHa1 parasites"].
- Pernas et al. first identified the MAF1 locus as required for HMA
  [source: PMID:24781109 "experimentally identify the polymorphic parasite protein involved, mitochondrial association factor 1 (MAF1)"], and later studies mapped HMA to the neofunctionalized
  MAF1b paralogs.
- Kelly et al. showed that HMA-competent MAF1b associates with host MIB-complex
  proteins, including SAM50, during host mitochondrial recruitment
  [source: PMID:28567444 "The results show that a host cell mitochondrial complex, the mitochondrial intermembrane space bridging (MIB) complex, specifically interacts with MAF1b"].
- Blank et al. showed why the UniProt SAMM50-by-similarity statement does not
  make MAF1a1 an HMA effector: MAF1a and MAF1b share a weak
  ADP-ribose-binding macro-domain and both HMA-competent and HMA-incompetent
  paralogs can interact with MICOS/MIB components [source: PMID:29505111 "Structural analysis of HMA-competent and incompetent MAF1 paralogs (MAF1b and MAF1a, respectively) revealed that both paralogs harbor an ADP ribose binding macro-domain, with comparatively low (micromolar) affinity for ADP ribose"], but the host
  TOM70-dependent import-machinery interaction is specific to MAF1b-mediated HMA
  [source: PMID:33723040 "outer mitochondrial membrane receptor (translocase of the outer mitochondrial membrane receptor 70; TOM70) and its chaperone (heat shock protein family A member 9; HSPA9) as being critical for T. gondii MAF1b-mediated HMA"].

## Curation decisions

- Accept the EXP row to `GO:0020005` with an explicit transitive argument:
  TgMAF1RHa1 localized like the positive TgMAF1RHb1 control, PMID:26920761's
  Introduction describes MAF1 proteins as dense granule proteins at the PVM, the
  chimeric construct keeps the MAF1a1 C-terminal transmembrane segment, and
  Swiss-Prot curated the PVM location for S8GJB7 from that same paper. The
  Figure 5A-B panels are still worth checking directly because the cached
  caption names the HA-MAF1RHa1/HA-MAF1RHb1 transfections but does not spell out
  the anti-HA PVM signal.
- Accept the UniProtKB-SubCell IEA row to `GO:0020005`, which maps the reviewed
  UniProt entry's curated parasitophorous-vacuole-membrane statement.
- Do not add host-mitochondrial association or parasite growth annotations to
  MAF1a1. Those are properties of MAF1b paralogs and their TOM70/HSPA9-dependent
  host import-machinery interaction, not MAF1a1.
- Keep `core_functions` empty because the only accepted assertion is the
  UniProt-backed PVM component row; no endogenous molecular activity or process
  is yet established for ME49 MAF1a1.
- The endogenous biological role remains a real biology gap: the MAF1a family
  has a weak ADP-ribose-binding macro-domain and shared MICOS/MIB interaction,
  but its ancestral role is still unresolved.
- Suggested follow-up experiments now pair with that `WHOLLY_DARK` gap: delete
  or specifically perturb MAF1a1 in a ME49 background and identify endogenous
  MAF1a1 complexes and potential ADP-ribosylated targets.
