# Ir76b review notes

## 2026-12-05 VectorBase review

- Reviewed `Ir76b` as a mosquito vector gene in the VectorBase slice of
  EUKARYOTIC_PATHOGENS.
- `just fetch-gene AEDAE Ir76b` created the UniProt/GOA/review files and used
  the PMID:36261039 cache that was already created while fetching Ir8a on this
  branch.
- Fetching Ir76b also retrieved PTHR42643 InterPro/PANTHER family metadata for
  local context. That cache is shared generated context, so the content PR should
  not stage it.
- Falcon/Perplexity deep research was unavailable in this runtime when tested on
  Ir8a, and this Ir76b review used manual review of the cached 2022 Cell full
  text plus the UniProt record.
- `just phylo AEDAE Ir8a` showed that the PANTHER release sqlite cache is absent.
  I did not fetch that large shared release just for the no-IBA Aedes IR genes;
  Ir76b has no IBA row in GOA, so the review records a PAINT question for
  PTHR42643 instead.

## Direct Aedes evidence

- PMID:36261039 generated two Ir76b deletion alleles and tested heteroallelic
  `Ir76b32/61` null mutants in single-stimulus and two-choice human-odor
  olfactometers.
- In the single-stimulus assay Ir76b mutants showed lower activation to a blank
  nylon and a nylon worn by subject 33, but wild-type-like attraction to the worn
  nylon or forearm of subject 33. In the larger two-choice assay with subject 25
  nylons in both stimulus boxes, the mutants had lower activation and attraction
  than wild type. Surviving high-activation trials still distinguished highly from
  weakly attractive human subjects.
- This evidence supports a direct but redundant role for Ir76b in Aedes human-odor
  detection. It is weaker than the Ir8a electrophysiology because the precise
  Ir76b-dependent odor classes in Aedes are not yet identified.
- The Aedes evidence is only the olfactory human-odor arm. Benton et al. 2009
  showed that Drosophila `Ir76b` is expressed in one neuron in all four antennal
  IR clusters and is also expressed in the proboscis, so the orthologous biology
  is broader and the Aedes gustatory/amine/salt arm needs direct testing before
  curation [source: PMID:19135896 "Transcripts of these genes were not detected elsewhere in the adult head, body or appendages, except for IR25a and IR76b, which are also expressed in the proboscis"].

## Annotation decisions

- Accepted the `coreceptor activity`, `ligand-gated monoatomic ion channel
  activity`, `monoatomic ion transmembrane transport`, olfactory detection and
  smell rows, and kept the signal-transduction row as non-core because more
  specific olfactory-detection rows cover the core process.
- Marked the generic `membrane` row TOO_GENERAL because the UniProt reviewed
  entry already supports plasma membrane.
- The channel activity belongs to a heteromeric IR complex with ligand-selective
  subunits. A `contributes_to` qualifier would be cleaner for an Ir76b channel
  row, but this review leaves the original qualifier intact and records that
  scope in the reason and core function.
- The A0A1S4FD88 entry is `PE 3: Inferred from homology` and flags
  `Sequence=EAT42092.1` as an erroneous gene-model prediction. I treated the
  current displayed UniProt/RefSeq/VectorBase AAEL006360 sequence as the curated
  model and did not record a source defect or gene-model issue for the retired
  EAT42092.1 sequence.
