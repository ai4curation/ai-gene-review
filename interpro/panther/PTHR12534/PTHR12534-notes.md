# PTHR12534: small-subunit protein uS2

## Identifying the ribosome

PANTHER 19.0 has 171 uS2 leaves from 119 species. The two subfamilies have the same release label. SF0 includes *E. coli* rpsB in 4V4Q, yeast mitochondrial MRP4 in 5MRC, human mitochondrial MRPS2 in 3J9M and spinach chloroplast rps2 in 5X8P. The deposited protein names and UniProt chain mappings are in `chains.tsv`. [source: PMID:16272117 "We describe two structures of the intact bacterial ribosome from Escherichia coli determined to a resolution of 3.5 angstroms by x-ray crystallography."] [source: PMID:1531984 "Further characterization of the MRP4 protein revealed that it is a component of the 37 S subunit of mitochondrial ribosomes."] [source: PMID:28582576 "Here we present a cryo-EM structure of the 70S chloroplast ribosome from spinach resolved to 3.4 Å and focus our discussion mainly on the architecture of the 30S small subunit (SSU) which is resolved to 3.7 Å."]

SF1 forms a separate 13-leaf land-plant branch. Chain Ba of the cauliflower mitochondrial structure maps to Arabidopsis Q9GCB9. The Arabidopsis mitochondrial copy is nuclear encoded. The two maize mitochondrial genes are transcribed, and antibodies to one maize protein identify its processed product in the ribosome. The experiment does not separately identify both mature proteins. [source: PMID:32251374 "Here, we present a cryo-electron microscopy study of the plant 78S mitoribosome from cauliflower at near-atomic resolution."] [source: PMID:12369627 "Confirming that in dicot plants the corresponding gene has been transferred to the nucleus, a corresponding Arabidopsis thaliana nuclear gene was identified that codes for mitochondrial RPS2."] [source: PMID:12369627 "In the maize mt genome, two rps2 genes were identified and both are transcribed, although at different levels."] [source: PMID:12369627 "Using specific antibodies against one of the maize proteins we found that a large protein precursor is indeed synthesized, but it is apparently processed to give the mature RPS2 protein which is associated with the mitochondrial ribosome."]

## Scope of the mitochondrial PAINT gain

At PTN000283442 all three IBD seeds lie on the opisthokont side of a 136-leaf eukaryotic clade. The 62-leaf flowering-plant SF0 branch includes spinach chloroplast uS2, 16 chloroplast-encoded entries and two further plastid-encoded entries. Its 65-leaf parent also contains the mitochondrially encoded *Selaginella* sequence D8TE70. The flowering-plant branch is the proposed loss node. The other five loss targets are individually identified plastid leaves in `family.tsv`. Encoding genome supplies positive evidence about these records. A missing genome field leaves the location open.

Two of those leaves are legacy *Chlamydomonas* entries O47027 and Q8HUH1. The reassembled plastome and peptides identify one expressed S2 spanning the earlier rps2-1 and rps2-2 models. They count as two records in the pinned tree and one biological gene product. [source: PMID:29172250 "In CPv4, a single ORF spans rps2-1, rps2-2, and the intervening sequence."] [source: PMID:29172250 "Further, peptides were identified by mass spectrometry for most of the rps2 protein as annotated in CPv4 (Data S4 and Figure 6B)."]

## Human evidence and alignment

Patient fibroblasts establish a requirement for MRPS2 in mitochondrial small-subunit assembly. The rescue separately tests translation and OXPHOS assembly. [source: PMID:29576219 "Characterization of subjects' fibroblasts revealed a decrease in the steady-state amounts of mutant MRPS2, and this decrease was shown by complexome profiling to prevent the assembly of the small mitoribosomal subunit."] [source: PMID:29576219 "Reintroduction of wild-type MRPS2 restored mitochondrial translation and OXPHOS assembly."]

The coordinates in `genes/human/MRPS2/MRPS2-bioinformatics/contacts.tsv` show the human 12S rRNA interface in three deposited structures. Asn201 contacts the A1294 phosphate through its side chain in 3J9M and 7QI4. In the trimmed PANTHER alignment the consecutive human Asn200 and Asn201 correspond to one ambiguous column between uniquely mapped flanks. A cross-family conservation count for Asn201 would require a resolved alignment at that site. [source: PMID:38769321 "We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal."]

## Reproduction

Run from the repository root with the project runtime and PANTHER release 19.0 installed. These commands write independent copies of the three tables. Compare them with the committed TSVs. UniProt and PDBe lookups reflect the date of retrieval, 2026-12-28.

```bash
family=interpro/panther/PTHR12534
python "$family/family.py" > /tmp/PTHR12534-family.tsv
python "$family/classification.py" > /tmp/PTHR12534-classification.tsv
python "$family/chains.py" > /tmp/PTHR12534-chains.tsv
```

`family.tsv` reports one row per leaf, followed by the assessed clades and human alignment anchors. The alignment coverage denominator is the number of PANTHER columns occupied by the *E. coli* reference. In the genome column, `unmapped` means the accession query returned no primary record. `unspecified` means the returned record had no encoding-genome value. The six representatives in `classification.tsv` were read from the PANTHER 19.0 species classification files.
