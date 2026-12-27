# HutW graft relative to the PTHR47737 experimental seeds

The PP_3559 TreeGrafter rows identify PTN002524332. In PANTHER 19.0 this graft node lies inside the clade spanned by E. coli ProW and P. aeruginosa CbcW. The CbcW seed is an immediate child of the graft node. Q88H06 is the query sequence placed at this node. The two reference leaves below the node are the P. aeruginosa proteins Q9HTI7 (CbcW, PA5377) and Q9HU88 (PA5095).

The amine and glycine betaine assertions use both ProW and CbcW as seeds. The choline and two carnitine assertions use only the CbcW leaf. The graft is close to that single seed but sits above the leaf itself. The ability of the PAO1 Cbc system to use several solutes depends on its partner binding proteins. This tree gives positive evidence for related permease machinery while leaving the ligand specificity of the KT2440 pair unresolved. [PTHR47737 seed assertions](../../../../interpro/panther/PTHR47737/PTHR47737-paint.tsv) · [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/19919675/)

From the repository root run `uv run python genes/PSEPK/PP_3559/PP_3559-bioinformatics/graft.py`. The optional positional argument selects a local PANTHER release database. The tree and node map come from release 19.0, archive last modified 25 March 2026. [Release archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

```text
Graft lineage: PTN000766131 > PTN001249459 > PTN005355378 > PTN002524332
ProW and CbcW common ancestor: PTN001249459
Graft inside their clade: True
CbcW path from graft: PTN002524332 > PTN002410106
Leaves below graft: Q9HTI7, Q9HU88
Q88H06 present as a reference leaf: False
```
