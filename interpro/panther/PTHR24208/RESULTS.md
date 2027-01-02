# PTHR24208 homeobox alignment and fungal outgroup

All 19 SF88 sequences in the PANTHER 19.0 alignment retain the arginine corresponding to Arg199 in human LMX1A (Q8TE12). Across all 302 leaves, 296 have arginine, three have a substitution and three have a gap. The substitutions are serine in gorilla G3RDZ4, alanine in chicken Q90881 and glutamate in leech T1G8C6. Each of these records has a Pfam homeobox call. The substitutions alone do not establish loss of DNA binding. Human p.Arg199Gly reduced transcriptional activity in a reporter assay. The homeobox structures and mutagenesis implicate the N-terminal arm in minor-groove recognition. [Human reporter study](https://pubmed.ncbi.nlm.nih.gov/32840933/) and [structural study](https://pubmed.ncbi.nlm.nih.gov/38465368/).

Sea urchin A0A7M7P6X0 and A0A7M7PRL6 and anole A0A803SXT7 each have a Pfam LIM call and a gap at all 60 aligned human homeobox positions. The release proteins are 137, 254 and 105 residues long, respectively. These records warrant checking against transcript or gene-model evidence before inferring a loss in the species. The alignment counts include 13 release accessions that returned inactive UniProt records. All representatives named in the family review had concordant active subfamily assignments on 2026-12-30.

Of the 13 SF166 members, 12 have a Pfam LIM signature. The remaining member, Neurospora crassa NCU09556 (Q7S2A5), has the homeobox signature and retains all 60 aligned positions. CIS-BP 3.10 reports direct protein-binding microarray motif M02316_3.10 for NCU09556 (pTH8955) from Weirauch and colleagues. The array identifies DNA sequence preference. Assigning a native Pol II promoter, a direction of regulation or an intracellular location requires additional evidence. The fungal leaf branches outside the 301 animal sequences underlying the PAINT nuclear and neuronal assertions. [CIS-BP](https://cisbp.ccbr.utoronto.ca/) and [primary motif study](https://pubmed.ncbi.nlm.nih.gov/25215497/).

## Reproduction

Run these commands from the repository root with the PANTHER 19.0 release available to the project.

```sh
uv run python interpro/panther/PTHR24208/profiles.py
uv run python interpro/panther/PTHR24208/fungal_motif.py
just phylo-family PTHR24208
```

`profiles.py` aligns positions 195–254 of the release sequence of Q8TE12 with the release family MSA. It records sequence length, occupied anchor columns, the aligned Arg199 position and current UniProt Pfam and PANTHER cross-references for each release leaf in `members.tsv`. In `subfamilies.tsv`, the descendant count includes every leaf below the subfamily's common ancestor, including leaves from other subfamilies. Active UniProt records supply 286 PF00046 (homeobox) and 288 PF00412 (LIM) calls. Missing calls report only the database result.

`fungal_motif.py` reads the direct record (status D) for NCU09556 from the CIS-BP species archive and writes `fungal-motif.tsv`. The motif identifier includes the database release. The two scripts query live resources, so a future run can reveal changes in record status, classification or motif version.
