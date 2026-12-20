# ING4 review notes

Reviewed ING4 as the HBO1/KAT7-side H3K4me3-reader paralog of PTHR10333.
The core call is nuclear H3K4me3 reader activity in HBO1/Jade and HBO1/BRPF
histone acetyltransferase complexes, with downstream DNA-replication-linked
chromatin control.

Falcon/perplexity deep research was unavailable in this checkout because only
the claude_code provider was installed, so this review was built manually from
the cached UniProt, GOA, PMID, Reactome and PAINT records plus the generated
PTHR10333 phylogenetic slices.

Key curation decisions:

- Bare `GO:0005515` protein binding was removed per the repository protein
  binding policy.
- Generic histone acetyltransferase complex and DNA replication-dependent
  chromatin disassembly rows were accepted from the direct HBO1/ING evidence.
- NF-kappaB, p53, growth, apoptosis and cell-cycle rows were kept as non-core
  where the cached papers supported ING4-dependent cellular effects.
- H3K14 acetyltransferase contribution was accepted and H4K5/H4K8/H4K12 rows
  were kept as non-core from UniProt's BRPF-versus-JADE HBO1/KAT7 split; the
  negated H4K16 row stays undecided until the full Doyon 2006 text can verify
  the lysine-specific boundary.
