# T. cruzi eL28 (O00822)

## Sequence and structural assignment

O00822 is a 146-residue reviewed protein. UniProt traces the mRNA sequence (AB003067) to strain Y and gives no gene symbol. The QuickGO rows use species taxon 5693. These data do not establish which individual Dm28c locus contributed a chain to a structure. [UniProt O00822](https://www.uniprot.org/uniprotkb/O00822/entry)

Liu et al. reconstructed the large subunit of the T. cruzi 80S ribosome. Their deposited structure 5T5H identifies polymer entity 26 as 60S ribosomal protein L28, assigns label chain Z (author chain c), and maps the chain to O00822 via SIFTS. The deposited chain is 125 residues long. UniProt maps it to residues 4–128. The chain assignment supplies the protein identity that the article abstract omits. The structure establishes membership in the mature particle. It does not by itself demonstrate a role for eL28 in assembling that particle. [Primary paper, PMID:27791004](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087005/) · [Deposited polymer entity](https://data.rcsb.org/rest/v1/core/polymer_entity/5T5H/26)

## InterPro mapping

All three source annotations derive from IPR002672, the specific eL28 family. The broader eL28/Mak16 superfamily (IPR029004) is also detected but did not generate these rows. The InterPro entry identifies this family as a component of the eukaryotic 60S subunit.

The deposited 60S structure independently supports that assignment in this species. The biological process is inferred from eL28 membership in the cytosolic translation machinery. [InterPro IPR002672](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR002672/)

## Candidate PAINT request

PTHR10544 carries a root assertion for GO:0022625 at PTN000057380 in the PANTHER 19.0 PAINT snapshot of 2026-08-28. The T. brucei (Q385E9) and L. major (Q4QGW7) eL28 leaves both descend from this node via PTN000830407. QuickGO exports GO:0022625 with IBA from PTN000057380 for both reference proteins. O00822 has the PTHR10544 classification but no leaf in the release 19 tree. The project's zero-IBA diagnosis also finds no T. cruzi reference proteome in this release and no species-or-descendant IBA export.

Request that PAINT consider T. cruzi terminal coverage for this existing ancestral large-subunit annotation. Curators can check the prospective leaf against the deposited chain. The current O00822 snapshot has three InterPro annotations. An IBA row would require an eligible T. cruzi leaf. [PANTHER PAINT release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [QuickGO for the two relatives](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ385E9%2CUniProtKB%3AQ4QGW7&goId=GO%3A0022625) · [Project diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

## PAINT evidence retained from the source check

Selected fields from the dated IBD.gaf and the two QuickGO reference rows linked above. The numbering in the gene notes refers to PANTHER release 19.0.

| Ancestral node | Term | Evidence | Donors |
| --- | --- | --- | --- |
| PTN000057380 | GO:0022625 | IBD | UniProtKB:Q8IHU0, UniProtKB:P46779, RGD:621193, RGD:15014090, PomBase:SPAC1687.06c, MGI:MGI:101839 |

UniProtKB:Q385E9 carries part_of GO:0022625 (IBA). Its WITH/FROM includes PTN000057380.

UniProtKB:Q4QGW7 carries part_of GO:0022625 (IBA). Its WITH/FROM includes PTN000057380.
