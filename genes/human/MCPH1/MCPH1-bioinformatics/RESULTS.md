# MCPH1 residues in PTHR14625

From the repository root, run `uv run python genes/human/MCPH1/MCPH1-bioinformatics/family.py` to regenerate `family.tsv`. The script uses the repository's PANTHER 19.0 release reader and retrieves current UniProtKB accessions and PANTHER cross-references from the public JSON endpoint. The table retains both sources.

The script maps the human precursor positions to the family profile by embedding the PANTHER profile row in the full release sequence. Human T27 and W75 map to one-based alignment columns 103 and 151. Counts include gaps. Bilateria has 29 sequences and the two human residues occur in 20 and 27 of them, respectively. The other 11 Unikont sequences have two threonines and no tryptophans at the corresponding positions. Of the three sequences on the other root branch, one retains tryptophan and none retains threonine. These observations compare profile columns. Only the human mutant assay measures how substitutions at those positions affect inhibition of condensin II loading. [Primary assay](https://pubmed.ncbi.nlm.nih.gov/21911480/)

The release places Q4Q8S5 on the three-member root branch, with leucine and glutamate in those columns. UniProtKB identifies its locus as LMJF_26_2660. The chromosome segregation study identifies the product of LmjF26.2660 as LmMlp2 and reports partial restoration of diploidy by that product. This identifies which experimental result bears on the other root branch. [Primary study](https://pubmed.ncbi.nlm.nih.gov/25690889/)

## Human annotation sources and comparators

Run `uv run python genes/human/MCPH1/MCPH1-bioinformatics/records.py` from the repository root to regenerate `records.tsv`. It retrieves external2go mappings, the Reactome reaction input, ARBA conditions and descendant-inclusive QuickGO annotation counts. The queries and URLs are recorded alongside their results. Annotation counts can change between releases.

The Crb2 record (P87074) demonstrates use of the histone reader term. SMARCA5 (O60264) and BAZ1B (Q9UIG0) illustrate use of the negative-regulation term. The MCPH1 proposals use experiments on MCPH1 itself.
