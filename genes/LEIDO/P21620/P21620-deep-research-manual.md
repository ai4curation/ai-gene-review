# P21620 manual deep research

`just deep-research-openai LEIDO P21620 --fallback perplexity-lite --timeout 300`
could not write a provider report in this runtime: the deep-research client
reported that only the `claude_code` provider was available, then both the
OpenAI provider and the Perplexity-lite fallback exited unavailable. This file
records the manual literature and family synthesis used for the review instead
of inventing a provider-authored `P21620-deep-research-*.md` file.

## Primary L. donovani evidence

Wilson et al. 1991 (PMID:1671039) generated a mycophenolic-acid-resistant
L. donovani strain with 20-fold higher IMPDH activity, cloned the leishmanial
IMPDH locus by mouse-cDNA cross-hybridization, sequenced a 514-codon open
reading frame, and attributed the mutant's elevated IMPDH activity and mRNA to
10-20-fold amplification of that gene. The cache is abstract-only, so the review
uses only the cloning, resistance, and amplification statements present in the
abstract.

Dobie et al. 2007 (PMID:17173987) directly assayed recombinant LdIMPDH and
showed that it is highly specific for IMP and NAD(+) as substrates, is inhibited
by XMP, GMP and mycophenolic acid, localizes to the glycosome by confocal
immunofluorescence and subcellular fractionation, and binds the LdPEX5
glycosomal protein sorting receptor. The cache is also abstract-only, so
UniProt was used for detailed reaction and K(+) cofactor lines while the paper
was used for statements explicitly present in the abstract.

## Family and zero-IBA assessment

P21620 is a full-length 514-aa IMP dehydrogenase in PTHR11911:SF111, the
canonical IMPDH subfamily. PTHR11911 also contains the SF122 GMP reductases,
and the existing family review correctly treats SF122 as the reverse-direction
GMP-to-IMP branch outside the IMPDH term scope. That divergence is relevant for
LdGMPR but not for P21620.

The cached PTHR11911 PAINT slice asserts `GO:0003938` IMP dehydrogenase
activity and `GO:0006183` GTP biosynthetic process at node PTN000226903, with
no loss rows in the local slice. P21620 should therefore receive those two
terms if GO-Central exports IBA rows for taxon 5661; their absence from the
seeded GOA snapshot is another zero-IBA taxon/export issue rather than a
disagreement with PAINT.

## Curation conclusions

The exact IMP dehydrogenase, GMP biosynthesis, GTP biosynthesis, and glycosome
rows are kept. The broad catalytic activity, oxidoreductase activity,
nucleotide binding, and purine nucleotide biosynthesis rows are true but too
general once the exact IMPDH activity and guanine-nucleotide biosynthesis rows
are retained. The propagated cytoplasm row is likewise true only at the broad
eukaryotic level and is not informative once direct L. donovani evidence places
LdIMPDH in the glycosome. The generic metal-ion-binding row should be refined to
the K(+) cofactor supported by the HAMAP-derived UniProt record.
