# RNU4-2 (U4 small nuclear RNA 2) review notes

RNU4-2 is a non-coding gene. Its product is U4 snRNA (145 nt), RNAcentral
URS0000149178_9606. There is no UniProt record, so the gene was fetched with
`ai-gene-review fetch-ncrna human RNU4-2`, which writes `RNU4-2-rnacentral.json`
and seeds the review from the five RNAcentral GO annotations (all IEA from the
Rfam family RF00015, GO_REF:0000115).

## Deep research

No provider report exists. `just deep-research-claude-code human RNU4-2` failed
on 2026-12-02 because the gene research template requires UniProt variables
(`uniprot_accession`, `protein_description`, `protein_family`, `protein_domains`,
`gene_info`, `organism_full`) that a non-coding gene does not have. No API keys
for the other providers were available in this session. The research below was
done by hand from PubMed and the cached publications.

## What U4 snRNA does

- U4 is a component of the U4/U6.U5 tri-snRNP of the major spliceosome
  [source: PMID:38991538 "RNU4-2 encodes the U4 small nuclear RNA (snRNA), which is a critical component of the U4/U6.U5 tri-snRNP complex"].
  The tri-snRNP is the largest preassembled spliceosome subunit
  [source: PMID:26912367 "The U4/U6.U5 triple small nuclear ribonucleoprotein (tri-snRNP) is a major spliceosome building block."].
- U4 base-pairs extensively with U6 (stems I and II) and keeps U6 from pairing
  with U2 until the spliceosome is activated
  [source: PMID:12374753 "During activation of the spliceosome, the U4/U6 snRNA duplex is dissociated, releasing U6 for subsequent base pairing with U2 snRNA."].
  The duplex is 24 bp in yeast
  [source: PMID:9452384 "The most conspicuous rearrangement involves disruption of 24 base pairs between U4 and U6 small nuclear RNAs (snRNAs)."],
  and U4 and U6 are reannealed after each round of splicing (yeast Prp24, same paper).
- U4 is the platform on which the U4/U6-specific proteins assemble. The 15.5K
  protein (SNU13) binds the k-turn in the U4 5' stem-loop
  [source: PMID:11163207 "We have determined the crystal structure of a spliceosomal RNP complex comprising the 15.5kD protein of the human U4/U6.U5 tri-snRNP and the 5' stem-loop of U4 snRNA."]
  and nucleates binding of 61K (PRPF31) and the 20/60/90K complex (PPIH/PRPF4/PRPF3)
  [source: PMID:12374753 "We demonstrate that protein 15.5K is a nucleation factor for U4/U6 snRNP assembly, mediating the interaction of 61K and 20/60/90K with U4/U6 snRNA."]
  [source: PMID:17412961 "hPrp31 interacts with complexes containing the 15.5K protein and U4 or U4atac small nuclear RNA (snRNA)"].
- In the tri-snRNP the U4/U6 duplex is kept away from the BRR2 helicase
  [source: PMID:26912367 "Our model reveals how the spatial organization of Brr2 RNA helicase prevents premature U4/U6 RNA unwinding in isolated human tri-snRNPs"].
  In the human pre-catalytic B complex BRR2 is repositioned onto the duplex
  [source: PMID:28781166 "rearrangement of Brr2 such that it contacts its U4/U6 substrate and is poised for the subsequent spliceosome activation step"].
  U4 leaves the spliceosome at activation and is not part of the catalytic core.
- The T-loop and stem III of U4 position the U6 ACAGAGA box for the 5' splice site
  [source: PMID:38991538 "Both regions are thought to stabilize U4/U6 pairing and accurately position the U6 ACAGAGA sequence to receive the 5′ splice site during initial spliceosome assembly, whereas U4 nucleotides in stem III are part of the loading site for BRR2."].

## Genes and paralogs

- Human cells have several U4 species. Two transcribed U4 genes were cloned together
  [source: PMID:3582982 "A clone was isolated from a human DNA library which contained two transcriptionally active genes for U4 RNA."]
  and are RNA polymerase II products (same paper). The abstract does not use the
  current symbols; mapping the two genes to RNU4-1 and RNU4-2 was not checked.
- RNU4-1 differs from RNU4-2 at 4 of 145 nt [source: PMID:41951737 "mismatches at only 4 of the 145 nt"].
- RNU4-2 is the U4 gene expressed in developing brain
  [source: PMID:38991538 "We demonstrate that RNU4-2 is highly expressed in the developing human brain, in contrast to RNU4-1 and other U4 homologues."].

## Disease

- Dominant ReNU syndrome: de novo heterozygous variants in an 18-nt region (T-loop,
  stem III); 5' splice-site use is altered in patient blood
  [source: PMID:38991538 "Using RNA sequencing, we show how 5' splice-site use is systematically disrupted in individuals with RNU4-2 variants"]
  [source: PMID:38821540 "RNU4-2, which encodes U4 small nuclear RNA, a critical component of the spliceosome, was the most strongly associated gene."].
- Recessive neurodevelopmental disorder: biallelic variants in stem II, the k-turn
  and the Sm site, with reduced RNU4-2 RNA and raised RNU4-1
  [source: PMID:41951959 "Using RNA-seq data, we show that individuals with biallelic variants in RNU4-2 have dramatically reduced levels of RNU4-2 RNA, which is consistent with a loss-of-function mechanism."].
  No splicing defect was detected in blood. dismech entry:
  `RNU4-2-Related_Autosomal_Recessive_Neurodevelopmental_Disorder`.
- Dominant retinitis pigmentosa from variants in a third region
  [source: PMID:41951737 "RNU4-2 is a striking example of genetic pleiotropy, with variants in different regions of the RNA, which is only 145 nt in length, causing both two distinct NDDs and retinitis pigmentosa."].

## Annotation notes

- All five existing rows come from one Rfam-to-GO mapping (RF00015). Four are right
  for U4. `GO:0000353 formation of quadruple SL/U4/U5/U6 snRNP` is spliced-leader
  trans-splicing, which occurs in
  [source: PMID:20142326 "a set of distantly related animal groups including urochordates, nematodes, flatworms, and hydra, as well as in Euglenozoa and dinoflagellates"]
  and not in vertebrates. QuickGO (2026-12-02, `goId=GO:0000353&taxonId=9606&geneProductType=RNA&goUsage=exact`)
  returns 848 human RNA gene products with this term, all IEA GO_REF:0000115, so
  the fault is in the Rfam mapping for the U4 and U6 families, which has no taxon
  restriction. This is a mapping-level problem and a candidate for a mapping review.
- Not proposed: `GO:0000398 mRNA splicing, via spliceosome`. It was drafted as a
  NEW row and withdrawn on 2026-12-07: `GO:0000244` spliceosomal tri-snRNP complex
  assembly, which the gene already carries, is_a `GO:0000387` spliceosomal snRNP
  assembly, which is part_of `GO:0000398` (QuickGO ancestors, is_a and part_of).
  The row would have repeated an accepted annotation at a more general level.
  For the record, SGD annotates the yeast spliceosomal snRNAs to GO:0000398,
  including U4 (RNAcentral URS00001143F5_559292, TAS, PMID:7862121), and no human
  RNA gene product carries the term (QuickGO, 0 hits; the same query shape for
  GO:0017070 returns 77).
- Not proposed: `GO:0071001 U4/U6 snRNP`. U4 is certainly in the di-snRNP, but the
  rows already kept (U4 snRNP, tri-snRNP) and the new B-complex row cover the
  complexes without adding a fourth.
- Comparator check for the proposed `GO:0071005 U2-type precatalytic spliceosome`
  (QuickGO, 2026-12-07, queried by term id): no RNA gene product in any species
  carries it or `GO:0071011`. The same call for human proteins returns 61 rows on
  GO:0071005, 57 of them IDA, so the query can return positives. Yeast snRNAs have
  two IDA rows under `GO:0005681` spliceosomal complex (SGD); human RNA products
  have no experimental row under it. The absence on human snRNAs is missing
  curation, not a convention against RNA members of the complex.
