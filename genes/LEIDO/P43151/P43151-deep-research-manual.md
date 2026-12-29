# P43151 manual deep research

Automated Falcon/Perplexity deep research was unavailable in this checkout, so this file records the manual literature search used for the P43151 review.

## Search summary

- Queried the current accession and mapped locus: `P43151`, `GPA_LEIDO`, `LdBPK_150270.1`, `LdLysRS-1`, and combinations with `Leishmania donovani`.
- The decisive primary paper is PMID:28875178, which identifies `LdBPK_150270.1` as chromosome 15 `LdLysRS-1`, clones the full open reading frame from L. donovani genomic DNA, assays recombinant LdLysRS-1 aminoacylation of tRNA(Lys), localizes the protein to the cytosol by anti-LdLysRS-1 immunofluorescence, and tests LdLysRS-1 gene replacement/add-back lines.
- No publication was found for the 1994 direct-submission sequence that produced UniProtKB:P43151. UniProt already flags this sequence as a likely hybrid of G-alpha and LysRS sequence, so the G-alpha InterPro2GO rows seeded from `IPR001019` and `IPR011025` were treated as legacy sequence-artifact annotations.
- The P43151 flatfile provides the G-alpha feature range, and I used the InterPro REST endpoint for UniProtKB:P43151 to resolve the aaRS-side domain evidence instead of estimating it from prose. A 2026-12-09 InterPro REST query for UniProtKB:P43151 placed the class-II aaRS/BPL/LPL homologous-superfamily match (IPR045864) at residues 224-338, with the smaller aaRS-class-II match (IPR006195) at residues 293-326. The broad aaRS/BPL/LPL call overlaps the PROSITE-supported G-alpha call and several GTP-related feature rows on residues 224-292, so only the narrower 293-326 aaRS-class-II interval was treated as unambiguous aaRS-side evidence.

## Key evidence

- PMID:28875178 maps the current target explicitly: "In Leishmania donovani, LysRS-encoding genes are present on chromosomes 15 (LysRS-1) (TriTrypDB ID LdBPK_150270.1) and 30 (LysRS-2) (TriTrypDB ID LdBPK_300130.1)."
- The same paper verifies LdBPK_150270.1 enzymology: "Figure 3F shows that rLdLysRS-1 acylated tRNALys in a time-dependent manner, demonstrating that the L. donovani LysRS gene encodes a functional enzyme."
- The localization experiment supports the TreeGrafter cytosol row: "Analysis by confocal microscopy revealed that LdLysRS is localized in the cytosol of the parasites (Fig. 4C)."
- A trypanosomatid genome-wide signaling analysis found that trypanosomatids lack the heterotrimeric G-protein genes found in Entamoeba histolytica: "As E. histolytica also possesses genes encoding putative 7 transmembrane receptors and heterotrimeric G proteins, which the trypanosomatids lack [5], the mechanisms regulating cell signaling appear to be very different among the parasitic protozoa."
- The local PTHR42918 family review places eukaryotic cytoplasmic LysRS subfamily SF9 in scope for the canonical LysRS molecular functions and excludes only the EpmA/PoxA SF6 branch from tRNA-binding and lysine-tRNA ligase propagation; this is background for the PAINT/GO-Central follow-up once UniProt resolves the P43151 chimera, not direct evidence for trusting the current P43151 TreeGrafter node.

## Curation interpretation

The P43151 entry should be read through its current VEuPathDB mapping to the real LdBPK_150270.1 LysRS-1 locus, not through the stale 464-aa hybrid amino-acid sequence. Direct L. donovani LysRS-1 biochemistry, localization, and gene replacement experiments support lysine-tRNA ligase activity, tRNA(Lys) binding, cytosol, and translational tRNA aminoacylation for the LdBPK_150270.1 locus. The four G-alpha rows should be removed because their only support is the G-alpha portion of the old hybrid sequence.
