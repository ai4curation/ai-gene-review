# P43151 manual deep research

Automated Falcon/Perplexity deep research was unavailable in this checkout, so this file records the manual literature search used for the P43151 review.

## Search summary

- Queried the current accession and mapped locus: `P43151`, `GPA_LEIDO`, `LdBPK_150270.1`, `LdLysRS-1`, and combinations with `Leishmania donovani`.
- The decisive primary paper is PMID:28875178, which identifies `LdBPK_150270.1` as chromosome 15 `LdLysRS-1`, clones the full open reading frame from L. donovani genomic DNA, assays recombinant LdLysRS-1 aminoacylation of tRNA(Lys), localizes the protein to the cytosol by anti-LdLysRS-1 immunofluorescence, and tests LdLysRS-1 gene replacement/add-back lines.
- No publication was found for the 1994 direct-submission sequence that produced UniProtKB:P43151. UniProt already flags this sequence as a likely hybrid of G-alpha and LysRS sequence, so the G-alpha InterPro2GO rows seeded from `IPR001019` and `IPR011025` were treated as legacy sequence-artifact annotations.

## Key evidence

- PMID:28875178 maps the current target explicitly: "In Leishmania donovani, LysRS-encoding genes are present on chromosomes 15 (LysRS-1) (TriTrypDB ID LdBPK_150270.1) and 30 (LysRS-2) (TriTrypDB ID LdBPK_300130.1)."
- The same paper verifies LdBPK_150270.1 enzymology: "Figure 3F shows that rLdLysRS-1 acylated tRNALys in a time-dependent manner, demonstrating that the L. donovani LysRS gene encodes a functional enzyme."
- The localization experiment supports the TreeGrafter cytosol row: "Analysis by confocal microscopy revealed that LdLysRS is localized in the cytosol of the parasites (Fig. 4C)."
- The local PTHR42918 family review places SF9 in scope for the canonical LysRS molecular functions and excludes only the EpmA/PoxA SF6 branch from tRNA-binding and lysine-tRNA ligase propagation.

## Curation interpretation

The P43151 entry should be read through its current VEuPathDB mapping to the real LdBPK_150270.1 LysRS-1 locus, not through the stale 464-aa hybrid amino-acid sequence. TreeGrafter's `PTHR42918:SF9` assignment and the direct L. donovani LysRS-1 biochemistry agree on lysine-tRNA ligase activity, tRNA(Lys) binding, cytosol, and translational tRNA aminoacylation. The four G-alpha rows should be removed because their only support is the G-alpha portion of the old hybrid sequence.
