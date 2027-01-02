# RID2 (Q9LVD0) — curation notes

## What the protein is

The single Arabidopsis member of the BUD23/WBSCR22 family of SAM-dependent
methyltransferases, which methylate N7 of a conserved 18S rRNA guanine. The gene was
cloned from a temperature-sensitive root-initiation mutant and encodes a nucleolar
protein
[source: PMID:21401745 "which was found to localize in the nucleus, with accumulation being most evident in the nucleolus"],
whose mutation causes nucleolar vacuolation and pre-rRNA accumulation
[source: PMID:21401745 "The rid2-1 mutation was shown to cause nucleolar vacuolation and excessive accumulation of various intermediates of pre-rRNA processing."].
The cloning paper was careful about the catalytic claim
[source: PMID:21401745 "It can be inferred from these findings that RID2 contributes to the nucleolar activity for pre-rRNA processing, probably through some methylation reaction."].

## The two pieces of evidence that decide the review

1. **The modification exists in Arabidopsis.** m7G-MaP-seq mapping shows the plant
   18S rRNA carries m7G at the position homologous to the yeast and human BUD23 sites
   [source: PMID:31504776 "here we show that the arabidopsis SSU rRNA is also modified at the homologous position G1581"],
   and the authors draw the conclusion for this gene
   [source: PMID:31504776 "suggesting that SSU m7G methylation is conserved between several eukaryotes and that arabidopsis Bud23 homolog RID2 is a functional m7G methyltransferase"].
   This is what licenses refining `GO:0016435` to `GO:0070043` for a plant protein
   whose IBA seeds all sit in the opisthokont branch below the PAINT node, with RID2
   outside that clade (read off `RID2-phylo.yaml`). Without the plant-specific
   modification data the refinement would rest on homology alone.

2. **The developmental phenotypes are indirect.** A suppressor screen found that a
   missense mutation in the NAC transcription factor ANAC082 rescues rid2 development
   while leaving the molecular defect in place
   [source: PMID:28899981 "However, the impaired pre-rRNA processing in rid2 and rid3 was not relieved by sriw1"],
   across several ribosome-related mutants
   [source: PMID:28899981 "The sriw1 mutation greatly alleviated the developmental abnormalities of rid2 and four other tested ribosome-related mutants, including rid3"].
   So `GO:0010078`, `GO:0048364`, `GO:0048527` and `GO:1990110` are all marked as
   over-annotations: losing a general ribosome-biogenesis factor shows that root
   development and callus formation need it, not that the protein takes part in them.
   The cloning paper already said as much
   [source: PMID:21401745 "This suggests that the RID2 function is not directly involved in every cycle of cell division, but is related to 'vitality', supporting cell proliferation."].

## Other decisions

- Nucleolus rows (IBA, IDA, IEA) are ACCEPTed; RID2 is itself a seed of the nucleolus
  and rRNA-processing nodes, which marks experimental grounding on the target rather
  than circularity.
- Nucleus rows are KEEP_AS_NON_CORE, because the same study resolves the location to
  the nucleolus; nucleoplasm and the perinuclear region are kept as non-core
  similarity transfers from human WBSCR22.
- The two cytoplasm rows are KEEP_AS_NON_CORE per the cytoplasm policy. They are
  propagated (IEA from the SubCell line, ISS from yeast BUD23), so they cannot be
  refined, and no compartment under cytoplasm is asserted anywhere in this review, so
  they are not redundant either.
- `GO:0000056` 40S export is KEEP_AS_NON_CORE. The single yeast seed is a one-to-one
  ortholog and a short seed list is not weak support, but no plant experiment has
  measured export, and UniProt marks the role as inferred by similarity.
- `GO:0008757` is ACCEPTed: it names the cofactor dependence, which the signature
  really does establish, and is not redundant with the substrate-specific terms.

## Gaps and process notes

- Two knowledge gaps are recorded: whether the processing role needs catalysis (in
  yeast and human the two are separable), and which adapter partners RID2, since the
  TRM112 requirement in UniProt is by similarity only.
- `just deep-research ARATH RID2 --provider falcon` failed with a 403 from the
  Edison/FutureHouse endpoint; no report file was written, so there is no provider
  deep-research file for this gene.
- PMID:31504776 is cached with full text; its stored title is "Detection of internal
  N7-methylguanosine (m7G) RNA modifications by mutational profiling sequencing."
  PMID:21401745, PMID:14522871, PMID:27334696 and PMID:28899981 are abstract-only,
  which is sufficient for the claims quoted here.
