# Do the five Populus trichocarpa METK entries correspond to five genes?

Analysis: `map_metk_loci.py`, run on 2026-12-22 against the ENA copy of the
Nisqually-1 assembly (chromosomes CM009290-CM009308, version .2) and the five
full-length cDNAs that UniProt cites for these entries. Output: `results.tsv`
(every number below is read from it).

## Why

METK3 (A9PEK8, 395 aa) and METK5 (A9PHE9, 395 aa) differ at two residues:
Pro102/Val187 in METK3 against Ser102/Ile187 in METK5. Both are Swiss-Prot
entries with their own GOA rows and their own IBA propagation, and PANTHER
places both in subfamily PTHR11964:SF85. Two paralogues that differ at two of 395
positions would be an unusually recent duplication, so the alternative — one
heterozygous locus sequenced twice — was tested directly.

## What was done

- Each cDNA (EF144263, EF146533, EF146764, EF147776, EF147800) was compared with
  each chromosome by exact shared 20-mers on both strands. Matches were clustered
  with a 5 kb gap tolerance; clusters covering at least 30% of a cDNA are
  reported. This locates loci; it is not an alignment and gives no intron
  structure.
- For the METK3/METK5 pair, every position where the two cDNAs differ was then
  read off the genomic sequence of the shared locus, by asking which version's
  12-base flanks plus the variant are present in that region.

## Results

### 1. METK3 and METK5 map to one locus; the other three map to three loci

| cDNA | chromosome | strand | position | cDNA covered |
|---|---|---|---|---|
| METK1 (EF144263) | 14 | − | 7,712,228–7,714,701 | 98.9% |
| METK2 (EF146533) | 13 | − | 288,901–291,029 | 99.0% |
| METK3 (EF146764) | 8 | − | 6,208,947–6,211,078 | 97.6% |
| METK4 (EF147776) | 6 | − | 9,802,182–9,804,169 | 99.0% |
| METK5 (EF147800) | 8 | − | 6,208,959–6,211,072 | 98.9% |

The METK3 and METK5 intervals coincide to within 12 bases at each end. No second
high-coverage locus on chromosome 8 is found for either.

Weaker second clusters (53% for METK3 and METK5 on chromosome 10, 60% for METK1
on chromosome 2) are the expected cross-matches between paralogues of a family
whose members are 87–99% identical, and are an order of magnitude below the
primary hits in contiguity.

### 2. At the positions where the two cDNAs differ, the genome carries both versions

Of the eleven differences between the two cDNAs, the assembled chromosome
carries the METK5 version at eight, the METK3 version at two (including the
5′-most, a 5-base indel), and neither at one (a 10-base trailing difference in
the 3′ UTR, past the end of the mapped interval).

A single assembled haplotype of one heterozygous locus looks exactly like this:
most positions follow whichever haplotype the assembler chose, a few follow the
other. Two distinct genes would instead each match the genome fully at their own
locus.

## Conclusion

The two entries are best read as two sequenced haplotypes, or two cDNA clones, of
one gene on chromosome 8, not as two genes. This is recorded as `SUSPECTED` in
both reviews: the test is exact-match mapping against one assembly, and it does
not exclude a recent tandem duplication that this assembly has collapsed. Genomic
resequencing, or the gene models of the current Potri annotation at that locus,
would settle it. The other three entries are three separate genes.

## Limitations

- Exact 20-mer matching, not alignment: a locus whose exons have diverged more
  than that would be missed. For these cDNAs, which match their loci over 97–99%
  of their length, that is not a concern.
- Only chromosomes are searched, not unplaced scaffolds.
- The assembly is one individual's; heterozygosity is inferred from which version
  the consensus carries, not observed as two alleles.
