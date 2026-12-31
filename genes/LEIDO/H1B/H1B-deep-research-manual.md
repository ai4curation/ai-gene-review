# H1B manual deep research

## Summary

`LEIDO/H1B` encodes UniProtKB:P12522, a 974 aa probable P3A-type plasma
membrane proton ATPase in *Leishmania donovani*. Meade et al. 1989 cloned and
sequenced ATPase 1b/H1B, the second gene in a tandem pair of H1 cation ATPases,
and reported that H1A and H1B are extremely similar 974 aa proteins encoded by
distinct, developmentally regulated transcripts
[source: PMID:2469011 "The second gene (ATPase 1b)"]. The H1B transcript is enriched
in amastigotes, in contrast to the smaller H1A transcript that is present in
both developmental forms.

The strongest direct activity paper is Grigore and Meade 2006, which expressed
LDH1A and LDH1B in a *Saccharomyces cerevisiae* strain deficient in endogenous
H+-ATPase activity. Its abstract reports that functional complementation, yeast
growth at low pH, and medium acidification showed that both L. donovani
isoforms encode proton pumps [source: PMID:16442543 "LDH1A and LDH1B encode proton pumps"]. The same abstract reports that the divergent COOH termini tune the two
isoforms: LDH1B has weaker activity in the yeast system than LDH1A, and
replacing or truncating the LDH1B tail increased low-pH growth and medium
acidification.

Swiss-Prot curates P12522 with EC 7.1.2.1/Rhea:20852, cell-membrane location,
a ten-pass topology prediction, amastigote-enriched developmental expression,
and Type IIIA P-type cation-transport ATPase family membership.

## 2026-12-08 curation notes

- `just fetch-gene LEIDO H1B` seeded seven electronic GOA rows for P12522:
  nucleotide binding, ATP binding, plasma membrane, P-type proton-exporting
  transporter activity, membrane, ATP hydrolysis activity, and proton export
  across plasma membrane.
- `just fetch-gene-pmids LEIDO H1B` found no PMIDs in the seeded GOA rows,
  which cite only GO_REF electronic mappings. I fetched the two H1B primary
  papers named in Swiss-Prot and the direct LDH1A/LDH1B functional literature:
  PMID:2469011 and PMID:16442543. Both are abstract-only in the local cache.
- `just deep-research-falcon LEIDO H1B --fallback perplexity-lite` could not
  produce an automated research report in this runtime: Falcon failed and the
  fallback Perplexity provider was not registered. I wrote this manual fallback
  from the cached primary-paper abstracts, the Swiss-Prot record, and local
  PTHR42861 metadata instead.
- The MF and process rows are sound for a P3A proton pump: the sequence is in
  the Type IIIA P-type ATPase family, Grigore and Meade demonstrated LDH1B
  proton-pump activity by yeast complementation and medium acidification, and
  UniProt curates a P-type H+-export reaction.
- The `GO:0000166` nucleotide-binding and `GO:0016020` membrane rows are true
  but less informative than ATP binding and plasma membrane, respectively.
- The generic ATP binding and ATP hydrolysis activities are true mechanistic
  features of the P-type proton ATPase but are not the specific core molecular
  function.
- Candidate IBA scope query, not an asserted PAINT defect: local
  `just fetch-panther-paint PTHR42861` resolved a GO-Central IBD for P-type
  proton-exporting transporter activity on PTN000644064, a eukaryotic
  plasma-membrane H+-ATPase node. P12522 is a PTHR42861 Type IIIA H+-ATPase,
  but LEIDO has no GO-Central IBA rows in the seeded GOA snapshot.
