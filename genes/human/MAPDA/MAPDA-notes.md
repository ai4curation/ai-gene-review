# MAPDA notes

## 2026-12-01

MAPDA/ADAL is the cytosolic N6-methyl-AMP deaminase branch of the PTHR11409
adenosine/AMP deaminase fold. Its GOA file still contains three root
PTHR11409 IBA rows for adenosine deaminase activity, adenosine catabolism and
inosine biosynthesis, but those assertions describe ADA and ADA2 chemistry
rather than MAPDA chemistry.

PMID:21755941 characterized human ADAL1 substrate specificity from the abstract:
"ADAL1 specifically acts at the 6-position of purine and 2-aminopurine
nucleoside monophosphates" and contains a catalytic zinc ion. That supports the
generic deaminase fold but not direct deamination of unsubstituted adenosine.

PMID:29884623 established the in-vivo m6A-turnover role in plant and mammalian
cells: human and Arabidopsis cells "require an N6-mAMP deaminase (ADAL, renamed
MAPDA) to catabolize N6-mAMP to inosine monophosphate". PMID:40840445 extended
that pathway to m6A, m6,6A and i6A-derived adenosines that are phosphorylated
by ADK and deaminated by ADAL/MAPDA to IMP to mitigate their cytotoxicity.

Reactome:R-HSA-2161187, Reactome:R-HSA-2161195 and
Reactome:R-HSA-9731661 each place MAPDA in the cytosol and curate N6-methyl-AMP,
abacavir-monophosphate and N6-methyl-dAMP hydrolysis reactions, respectively.
The abacavir event is pharmacological context, but it independently agrees with
cytosolic soluble MAPDA.

The PANTHER lineage places human MAPDA at PTN002478722 in PTHR11409:SF42, under
PTN000150820. The PTHR11409 root IBDs for GO:0004000, GO:0006154 and
GO:0046103 should therefore gain a loss on PTN000150820 to block propagation
into the human MAPDA/ADAL branch.
