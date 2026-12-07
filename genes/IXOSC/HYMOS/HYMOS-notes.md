# HYMOS notes

- B7PCV3 is the reviewed I. scapularis Ixochymostatin entry; the UniProt entry
  records the VectorBase ORF `IscW_ISCW002768`, a predicted 1-20 signal peptide
  and a 21-91 mature chain [file:genes/IXOSC/HYMOS/HYMOS-uniprot.txt,
  "FT   SIGNAL          1..20"; "FT   CHAIN           21..91"].
- The sole GOA row is `GO:0005576` from the UniProtKB-SubCell `Secreted`
  mapping. There are no MF or BP rows and no IBA rows in the fetched 2026-07-27
  QuickGO snapshot [file:genes/IXOSC/HYMOS/HYMOS-goa.tsv,
  "UniProtKB	B7PCV3	IscW_ISCW002768	located_in	GO:0005576"].
- The entry is in PANTHER family PTHR23259, subfamily PTHR23259:SF69, and also
  carries CDD, InterPro and Pfam TIL-domain signatures
  [file:genes/IXOSC/HYMOS/HYMOS-uniprot.txt,
  "DR   PANTHER; PTHR23259:SF69; GEO11767P1-RELATED; 1."].
- `just phylo IXOSC HYMOS` could not be run because the local
  `.cache/panther_release/PANTHER19.0.sqlite` tree database is absent. The
  gene has no existing IBA rows to review; `just paint-losses IXOSC HYMOS`
  reported no IRD or IKR losses on the B7PCV3 lineage.
- The deep-research Falcon provider and Perplexity fallback were unavailable
  in this environment, so this review used a manual literature summary rather
  than a generated provider report.
- Martins et al. reported that Ixochymostatin is expressed in I. scapularis
  salivary glands and multiple developmental stages and is a slow,
  tight-binding inhibitor of chymase, cathepsin G and chymotrypsin
  [PMID:39579814, "Here, we characterize ixochymostatin, an Ixodes scapularis
  protein belonging to the trypsin inhibitor-like (TIL) family. It is expressed
  in multiple developmental stages and in tick salivary glands and acts as a
  slow and tight-binding inhibitor of chymase, cathepsin G, and chymotrypsin."].
- The same paper's abstract connects chymase inhibition to endothelial barrier
  protection, reduced mouse vascular permeability and reduced
  chymase-dependent generation of vasoconstrictor peptides
  [PMID:39579814, "In vitro, ixochymostatin protects the endothelial cell
  barrier against chymase degrading action, decreasing cell permeability. In
  vivo, it reduces vascular permeability induced by chymase and compound 48/80,
  a mast cell degranulator agonist, in a mouse model. Additionally,
  ixochymostatin inhibits the chymase-dependent generation of vasoconstrictor
  peptides."].
- I added `GO:0035821` modulation of process of another organism to make the
  interspecies scope of the `GO:0043116` vascular-permeability row explicit:
  the salivary tick protein inhibits mammalian host chymase and cathepsin G and
  reduces mouse vascular permeability, not a vascular process endogenous to the
  tick.
