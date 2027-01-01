# NME4 notes

## Deep research

The local deep-research backend failed for NME3 before writing any provider file, so I did not re-run the same failing path for NME4. This review is based on the cached NME4 primary papers, UniProt flatfile and the PANTHER:PTHR11349 family review.

## Curation notes

- NME4/NM23-H4/NDPK-D is the mitochondrial group I NDP kinase. Its N-terminal extension is a targeting sequence, and the imported/truncated mature protein is an active hexameric NDP kinase [source: PMID:10799505 "The truncated form possesses NDP kinase activity"] [source: PMID:10799505 "Like other eukaryotic NDP kinases, it is a hexamer"].
- The defining kinase pool is a peripheral membrane enzyme in the intermembrane space, with strong inner-membrane association [source: PMID:18635542 "NDPK-D is essentially bound to the inner membrane"] [source: PMID:18635542 "local ADP regeneration in the mitochondrial intermembrane space"].
- NME4 binds OPA1 and likely supplies local GTP for mitochondrial dynamin-family remodeling, but GTPase binding is a partner context rather than a separate defining molecular activity [source: PMID:23150663 "We demonstrate the complex formation between Nm23-H4 and mitochondrial GTPase OPA1 in rat liver"].
- Cardiolipin binding is the key membrane-binding activity. NDPK-D binds anionic phospholipids with highest affinity for cardiolipin, and Arg90 is necessary for this membrane interaction [source: PMID:18635542 "NDPK-D interacts electrostatically with anionic phospholipids, with highest affinity observed for cardiolipin"].
- The lipid-transfer activity is cardiolipin-dependent intermembrane phospholipid transfer. UniProt records a cardiolipin(in)=cardiolipin(out) Rhea reaction from PMID:23150663, and the NME4/NDPK-D papers support intermembrane cardiolipin transfer, so the GO:0140339 phosphatidylglycerol transfer activity rows need repointing to a new cardiolipin transfer activity term under GO:0120014 phospholipid transfer activity [source: file:human/NME4/NME4-uniprot.txt "Reaction=a cardiolipin(in) = a cardiolipin(out); Xref=Rhea:RHEA:38695"].
- The GO:0160204 NME3 tethering term does not fit NME4. The NME4 papers describe bridging the mitochondrial inner and outer membranes at contact sites to move cardiolipin, not tethering two mitochondrial outer membranes; OAK placed GO:0160204 under GO:0140177 membrane-membrane adaptor activity and found no live IM-OM sibling, so the NME4 tether rows need a new sibling term [source: PMID:23150663 "Nm23-H4 acts as a lipid-dependent mitochondrial switch with dual function in phosphotransfer serving local GTP supply and cardiolipin transfer"].
