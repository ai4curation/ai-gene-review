# P34836 curation notes

- VectorBase/ANOGA review for the eukaryotic-pathogen vector lane. P34836 is a
  mosquito mitochondrial ATP synthase subunit, not a pathogen-clade gene.
- `just fetch-gene ANOGA P34836` created four electronic GOA rows backed by the
  ATP8 InterPro family, UniProtKB-SubCell, and GO logical inference.
- `just fetch-pmid 9087549` cached the Beard, Hamm and Collins mitochondrial
  genome paper cited in the UniProt sequence record. The cache is abstract-only;
  its abstract supports complete A. gambiae mitochondrial-genome sequencing, but
  not ATP8-specific mitochondrial membrane localization or ATP synthase function.
- Deep research was attempted with `just deep-research-falcon ANOGA P34836
  --fallback perplexity-lite`, but the configured `deep-research-client`
  reported that neither `falcon` nor `perplexity` was available in this runtime.
  The only advertised provider was `claude_code`, which was not used because
  this VectorBase lane is running with no sub-workers.
- UniProt P34836 has InterPro `IPR001421` and Pfam `PF00895` ATP8
  cross-references but no PANTHER family cross-reference. There are no IBA rows
  to diagnose and no candidate PAINT propagation request for this gene.
- Ortholog literature is enough to separate the ATP8/A6L contribution from the
  direct proton pathway. UniProt places ANOGA ATP8 as a "Minor subunit located
  with subunit a in the membrane" within the F0 domain
  [file:genes/ANOGA/P34836/P34836-uniprot.txt]. In human mitochondria, ATP6 and
  ATP8 are inserted together after the F1-c8/peripheral-stalk intermediate has
  formed; He et al. report "This intermediate provides the template for
  insertion of ATP6 and ATP8, which are synthesized on mitochondrial ribosomes.
  Their association with the complex is stabilized by addition of the 6.8
  proteolipid, and the complex is coupled to ATP synthesis at this point"
  [PMID:29440398]. Those data support treating ATP8 as a minor F0-domain subunit
  at the ATP6/peripheral interface that contributes to Complex V proton-coupled
  ATP synthase activity, not as an ATP6-like or c-ring-like pore-forming
  transporter on its own.
- Curation outcome: modify the ATP8-family proton-transporter row to
  `contributes_to`, accept the ATP-synthesis row as a complex-context process
  annotation for a minor F0 ATP synthase subunit, add inferred F0-domain complex
  membership and mitochondrial-inner-membrane rows, and keep the GO logical
  inference to proton transmembrane transport because proton movement is the
  F0-sector process that drives F1 rotary catalysis.
