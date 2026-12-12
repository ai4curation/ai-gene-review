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
- Curation outcome: accept the ATP8-family proton-transporter and ATP-synthesis
  rows as complex-context annotations for a minor F0 ATP synthase subunit,
  accept the UniProtKB-SubCell mitochondrial membrane row, and keep the GO
  logical inference to proton transmembrane transport because proton movement is
  the F0-sector process that drives F1 rotary catalysis.
