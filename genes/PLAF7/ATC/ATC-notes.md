# Aspartate carbamoyltransferase in Plasmodium falciparum 3D7

PF3D7_1344800 encodes the aspartate carbamoyltransferase in the second step of de novo pyrimidine biosynthesis. Carbamoyl phosphate donates the carbamoyl group to L-aspartate. The resulting N-carbamoyl-L-aspartate supplies dihydroorotase. This is the same reaction represented by the aspartate carbamoyltransferase element of the pyrimidine module. [3D7 protein record](https://www.uniprot.org/uniprotkb/A0A5K1K910/entry) · [Pyrimidine module](../../../modules/de_novo_pyrimidine_synthesis.yaml)

In 2016, Lunev et al. modeled the truncated PfATC as a homotrimer. They measured reduced catalytic activity after changing active-site residues. Native electrophoresis and light scattering also supported oligomerization of the recombinant construct in solution. The authors had no evidence at that time for a separate regulatory domain. The oligomeric state of endogenous full-length PfATC remains unresolved. [Lunev et al., PMID:27380369](https://pmc.ncbi.nlm.nih.gov/articles/PMC4933002/) · [PDB 5ILQ](https://www.rcsb.org/structure/5ILQ)

In 2022, Wang et al. measured carbamoyl-aspartate production by PfATC. Enzyme inhibition and ligand-bound structures identified an allosteric pocket on PfATC itself. This is evidence for allosteric inhibition of the enzyme in vitro. The experiments do not identify a physiological ligand or an accessory regulatory subunit. [Wang et al., PMID:36195578](https://pmc.ncbi.nlm.nih.gov/articles/PMC9585585/)

## What the six electronic rows support

QuickGO returned six IEA rows on 20 December 2026. IPR002082, EC 2.1.3.2 and RHEA:20013 identify the aspartate-specific reaction. The other InterPro entries cover carbamoyltransferases that use different amino acids. Binding aspartate is part of catalysis. Supplying a precursor for pyrimidine biosynthesis is the demonstrated process. [GOA snapshot](ATC-goa.tsv) · [InterPro2GO mappings](../../../rules/arba/_interpro2go.txt)

The 3D7 protein record assigns PF3D7_1344800 to UniPathway UPA00070 at reaction UER00116. The GOA UniPathway map names the pathway endpoint explicitly. Its entry on 20 December 2026 reads

> UniPathway:UPA00070 UMP biosynthesis via de novo pathway > GO:'de novo' UMP biosynthetic process ; GO:0044205

[Verbatim source row used for the annotation](ATC-unipathway2go.txt) · [GOA UniPathway mapping](https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/unipathway2go) · [3D7 protein record](ATC-uniprot.txt)

The bacterial PyrB review also retains the ring-synthesis and UMP pathways and questions a separate amino-acid-binding or amino acid metabolism role. It marks GO:0016743 TOO_GENERAL. Here I retain the chemical class because the shared-domain mapping identifies the type of group transferred, while the acceptor-specific evidence is on a different row. [Pseudomonas PyrB](../../PSEPK/pyrB/pyrB-ai-review.yaml)

## PAINT coverage

PANTHER 19.0 locates both the accession and the 3D7 locus at leaf PTN000892074 in PTHR45753:SF6. The 41 leaves below PTN008697432 all belong to SF6. The path from that node passes through PTN008697433, PTN008697434 and PTN009184943 to the target. None of the eight IBD rows in the family snapshot lies on that path or its family root. None assigns GO:0004070. The family review scopes the aspartate activity to SF6. A candidate PAINT request is to evaluate an IBD for GO:0004070 at PTN008697432 using characterized aspartate enzymes, including PfATC, and to assess the UMP process independently. [PAINT snapshot](../../../interpro/panther/PTHR45753/PTHR45753-paint.tsv) · [Family review](../../../interpro/panther/PTHR45753/PTHR45753-review.yaml)

### PANTHER 19.0 lineage extract

Nodes run from the family root to the 3D7 target. The last column counts PAINT IBD records at each node.

| Node | Leaves below | SF6 leaves | IBD rows |
| --- | ---: | ---: | ---: |
| PTN008697431 | 198 | 41 | 0 |
| PTN008697432 | 41 | 41 | 0 |
| PTN008697433 | 13 | 13 | 0 |
| PTN008697434 | 12 | 12 | 0 |
| PTN009184943 | 10 | 10 | 0 |
| PTN000892074 | 1 | 1 | 0 |

To reproduce with the repository’s PANTHER 19.0 release reader, load PTHR45753 with `PantherRelease.tree`, select `find_leaf('Gene_ORFName:PF3D7_1344800')`, and iterate over `lineage(leaf)`. Count `leaves_below(ancestor)` and the SF6 entries in `subfamily_of`. Join the ID in `ptn_of` to the PAINT table’s `node` column, restricted to IBD.
