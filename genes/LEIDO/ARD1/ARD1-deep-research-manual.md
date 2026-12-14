# ARD1 manual deep-research fallback

`just deep-research-perplexity-lite LEIDO ARD1` could not write a provider
report because the frozen runtime exposed only the `claude_code` deep-research
provider. This file records the manual literature and family synthesis used for
the review instead of fabricating a provider-authored
`ARD1-deep-research-*.md` file.

## Seeded rows and direct literature

The seeded GOA snapshot for Q05885 contained three electronic rows: a
TreeGrafter `GO:0004596` protein-N-terminal amino-acid acetyltransferase
activity row, an InterPro2GO `GO:0016747` broad acyltransferase row from the
GNAT-domain signature IPR000182, and a TreeGrafter `GO:0031416` NatB complex
row. `just fetch-gene-pmids LEIDO ARD1` found no PMIDs in the annotation file.

UniProt cites Ryan et al. 1993 (PMID:8378337) for the L. donovani ARD1
nucleotide sequence. The cached record is abstract-only. The abstract describes
the functional complementation strategy and LPG1 as the lipophosphoglycan
biosynthesis gene recovered from the R2D2 mutant, but it does not itself
support a molecular activity or NatB-complex assignment for Q05885.

## PTHR45910 and NatB specificity

The reviewed UniProt entry assigns Q05885 to `PTHR45910:SF1`,
`N-ALPHA-ACETYLTRANSFERASE 20`, and the InterPro metadata names PTHR45910
`N-terminal NatB acetyltransferase catalytic subunit`. The reviewed-member
inventory for the same family contains human NAA20, fission-yeast naa20 and
budding-yeast NAT3 along with Q05885, separating this L. donovani chr25 protein
from the distinct LDBPK_130260 NatA/NAA10-like ARD1 locus on chromosome 13.
Q05885 also has a GNAT-domain match, a PROSITE GNAT record and a predicted
N-acetyltransferase domain spanning residues 2-161, which support an
acetyl-CoA-dependent N-terminal acetyltransferase enzyme rather than a generic
unresolved GNAT fold. Its legacy UniProt RecName and CC:SIMILARITY text still
use NatA/NAA10-style ARD1 nomenclature, but its modern PANTHER and InterPro
signatures identify it as the NAA20/NatB catalytic subunit.

The UniProt REST query `(organism_id:5661) AND (xref:panther-PTHR22767)`
returned A0A3S7X316_LEIDO, a putative L. donovani NatB non-catalytic subunit
in PTHR22767:SF3 with TriTrypDB identifiers LdBPK_300540.1, LdCL_300010500
and LDHU3_30.0720.

Q05885 is present in PTHR45910:SF1, the NAA20/NatB catalytic-subunit
subfamily.

## PANTHER and IBA gap

`just fetch-panther-paint PTHR45910` found three PTHR45910 PAINT rows at
PTN000558099:

PTHR45910 has PAINT IBD rows for GO:0031416, GO:0004596 and GO:0032956
at PTN000558099.

```tsv
PTHR45910	PTN000558099	GO:0031416	C	IBD	false	AGI_LocusCode:AT1G03150|FB:FBgn0031043|SGD:S000006335|UniProtKB:P61599	taxon:2759	20260530
PTHR45910	PTN000558099	GO:0004596	F	IBD	false	AGI_LocusCode:AT1G03150|SGD:S000006335	taxon:2759	20260530
PTHR45910	PTN000558099	GO:0032956	P	IBD	false	SGD:S000006335	taxon:2759	20240418
```

Q05885 is present in PTHR45910:SF1, but `just paint-losses LEIDO ARD1`
reported that Q05885 is not a leaf of the local PANTHER 19 tree and therefore
could not check losses along a current leaf path. Treat the missing
GO-Central IBA rows for the NatB-complex and N-terminal acetyltransferase
terms as candidate taxon/accession-scope leads for L. donovani rather than as
confirmed PAINT node-placement defects. The actin-cytoskeleton IBD is seeded
only from yeast NAT3 in the fetched PAINT slice; this review leaves that BP as
a PAINT scoping question rather than adding a new L. donovani ARD1 process row.
