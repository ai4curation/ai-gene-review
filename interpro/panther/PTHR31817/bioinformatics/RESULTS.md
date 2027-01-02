# MATCAP catalytic sites, splice forms and annotation sources

Run these commands at the repository root using the project environment and the PANTHER 19.0 SQLite release.

```sh
d=interpro/panther/PTHR31817/bioinformatics
python "$d/alignment.py" > "$d/alignment.tsv"
python "$d/isoforms.py" > "$d/isoforms.tsv"
python "$d/source_records.py" > "$d/source_records.tsv"
```

The alignment maps the metal ligands H280, H285 and E316 and the catalytic E281 of human Q68EN5 onto animal and Paramecium sequences. Forty-eight of the fifty sampled sequences resolve to H/E/H/E. The final position cannot be assigned in the two SF7 ape entries. Both species also have SF1 and SF3 sequences with all four positions resolved. The analysis uses one pinned sequence per leaf. Splice-specific activity requires separate evidence. [PANTHER 19.0](https://data.pantherdb.org/ftp/sequence_classifications/current_release/)

The isoform table joins the reviewed UniProt cross-references to human RefSeq records and checks for the insert from UniProt feature VSP_043323. The active NCBI forms 3 and 5 map to Q8NCT3-6 and Q8NCT3-5. NCBI forms 1 and 2 lack the insert and map to Q8NCT3-1 and Q8NCT3-3, respectively. [Human MATCAP2 record](https://www.uniprot.org/uniprotkb/Q8NCT3/entry) · [Splice-form assays](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499314/)

The source table preserves the EC and UniProt subcellular-location mapping lines, mouse Matcap1 identifiers, and three human MATCAP1–ZBTB8B two-hybrid observations matched by both protein accessions and publication. [GO mapping files](https://current.geneontology.org/ontology/external2go/) · [Human binary interactome](https://pubmed.ncbi.nlm.nih.gov/32296183/)
