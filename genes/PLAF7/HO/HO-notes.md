# HO (Q8IJS6) review notes

## Intake

- `just fetch-gene PLAF7 HO` seeded `HO-ai-review.yaml`, `HO-goa.tsv`,
  `HO-uniprot.txt`, and new local publication caches for PMID:11738814 and
  PMID:22992734.
- Missing UniProt-cited records were fetched with
  `uv run ai-gene-review fetch-pmid 19073183 20491653 39660822 --output-dir publications`;
  no existing `publications/PMID_*.md` files were re-fetched.
- `just deep-research-falcon PLAF7 HO --fallback perplexity-lite` could not
  create provider research because both the Falcon and fallback Perplexity
  providers were unavailable.
- `just mod-description-deep-research PLAF7 HO` skipped PLAF7; no MOD
  description provider is configured for this organism.
- `just paint-losses PLAF7 HO` reported no PANTHER family in the UniProt record,
  so there is no PAINT node to audit for PfHO.

## Functional decision

The GeneDB `GO:0004392 heme oxygenase (decyclizing) activity` row cites
PMID:22992734, which actually overturns the catalytic claim. The earlier
abstract-only papers by Okada 2009 and Sartorello et al. 2010 reported
recombinant PfHO heme-to-bilirubin or heme-to-biliverdin conversion, but Sigala
et al. directly assayed infected erythrocytes, live parasites, bacterial IFP
complementation and purified PfHO reactions and found no PfHO-catalyzed heme
degradation. I removed the GO:0004392 row and recorded a GeneDB `WRONG_TERM`
defect.

The 2024 eLife paper redefines PfHO as an apicoplast protein required for
plastid genome expression. It localizes full-length PfHO-GFP to the apicoplast,
shows that the endogenous mature protein is imported and cleaved near Gly-33,
finds that only the full-length protein with its cognate leader rescues
conditional knockdown, and links knockdown to a selective decrease in
apicoplast-encoded RNA rather than DNA. I therefore kept both older apicoplast
rows and added a conservative `GO:0140899 plastid gene expression` NEW row.

I did not add a molecular-function row. PfHO binds heme and protoporphyrin IX
modestly in vitro, but the catalytic activity is false, protoporphyrin IX bound
more tightly than heme in the 2012 assays, and the 2024 heme-sensing model is
still a hypothesis. I treated the direct DNA/protein interaction needed for
apicoplast RNA maintenance and the physiologic relevance of tetrapyrrole
binding as separate unresolved molecular-function gaps.

## PANTHER candidate

UniProt Q8IJS6 has no PANTHER family. Blackwell et al. place PfHO orthologs in
hematozoan parasites, including Plasmodium, Babesia and Theileria, and report
that those orthologs also lack the conserved active-site histidine and other
features required for heme-oxygenase catalysis. A useful PAINT request would
classify that pseudo-HO clade and seed apicoplast localization plus plastid gene
expression from PfHO without propagating heme oxygenase activity.
