# MAIP1 and Mba1 family comparisons

Run `python interpro/panther/PTHR13333/family.py` from the repository root with the PANTHER 19.0 release database available under `.cache/panther_release/`. The output in `family.tsv` identifies leaves by accession and subfamily. Percent identity uses columns with an amino acid in both aligned sequences. The alignments exclude unpaired residues from both numerator and denominator.

The release has 42 leaves in 34 species. The two SF6 teleosts share 146 of 219 paired residues, and the SF7 pair shares 102 of 240. Budding-yeast Mba1 and human MAIP1 share 22 of 227 paired residues. These comparisons establish sequence relationships. Substrate recognition and insertion direction require experimental evidence.

Run `members.py` to regenerate the UniProt identifiers and PomBase cross-reference. Run `localization.py` with requests and xlrd to extract the SPAC13G7.11 row of the published supplementary workbook for PMID:16823372. The TSV records the earlier programmatic extraction from the publisher's workbook. Its download returned HTTP 503 during the final audit, so the row was checked against the retained output of that extraction.
