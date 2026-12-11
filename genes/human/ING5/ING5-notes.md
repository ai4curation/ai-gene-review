# ING5 review notes

Reviewed ING5 as the PTHR10333 member shared by HBO1/KAT7 and MOZ/MORF
acetyltransferase assemblies. The core review keeps both the generic HBO1/MYST
histone acetyltransferase complex role and the more specific MOZ/MORF complex
role, because ING5 is the human paralog that retains both experimentally
supported assemblies.

Falcon/perplexity deep research was unavailable in this checkout because only
the claude_code provider was installed, so this review was built manually from
the cached UniProt, GOA, PMID, Reactome and PAINT records plus the generated
PTHR10333 phylogenetic slices.

Key curation decisions:

- Bare `GO:0005515` protein binding was removed per the repository protein
  binding policy.
- Chromatin binding, chromosome localization, H3K4me3 reader activity, the
  histone acetyltransferase complex rows and the MOZ/MORF rows were accepted
  from ING5 ChIP/biochemical evidence plus the PTHR10333 PAINT nodes.
- Generic DNA-templated transcription rows were kept as non-core because the
  chromatin acetyltransferase complexes can act at promoters but the broad
  process term is peripheral to the core histone-acetyltransferase-complex role.
- Growth and apoptosis rows with direct ING5 evidence were kept as non-core.
- Developmental and hemopoiesis rows were left undecided because they are
  downstream contexts of MOZ/MORF biology and the cached ING5 evidence does not
  establish direct ING5 participation in those processes.
