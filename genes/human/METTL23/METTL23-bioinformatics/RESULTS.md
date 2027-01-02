# Human METTL23 annotation sources

## Affinity-purification partners

Cloutier and colleagues purified tandem-affinity-tagged proteins from human EcR-293 cells. The primary supplementary workbook lists each bait, prey and mass-spectrometry result. Four entries for the METTL23 bait correspond to imported GO interaction annotations. HSP90B1 and HSPA5 have 17 and 56 unique peptide matches, respectively. UGGT1 and UGGT2 have 26 and 9. These measurements establish recovery with the bait. Substrate methylation and direct binary affinity require separate evidence. [Primary study (PMID:23349634)](https://doi.org/10.1371/journal.pgen.1003210) · [Extracted worksheet rows and original file digest](partners.tsv)

To reproduce the table, run the following commands in this directory with Python and xlrd available.

```bash
curl --fail --location 'https://pmc-oa-opendata.s3.amazonaws.com/PMC3547847.1/pgen.1003210.s008.xls' --output /tmp/METTL23-Cloutier-S1.xls
python partners.py /tmp/METTL23-Cloutier-S1.xls > partners.tsv
```

## Reaction, ortholog and localization records

The reviewed mouse UniProt accession links the Ensembl protein to Mettl23 and distinguishes presence in both pronuclei from the paternal reprogramming phenotype. The GO external mappings for EC 2.1.1.319 and RHEA:48096 agree on asymmetric protein-arginine methylation. SL-0191 and SL-0086 map to nucleus and cytoplasm. The four ARBA entries identify the input conditions matched by the human protein. HPA022889 shows vesicles in three cell lines, with one antibody and gene-level Approved reliability. [Source lines](sources.tsv)

Run `python sources.py > sources.tsv` here with Python and requests available. The script queries the UniProt REST records and ARBA conditions, current GO external mappings and the Human Protein Atlas XML entry for ENSG00000181038. These versioned resources may change after the retrieval date of 2026-12-28.
