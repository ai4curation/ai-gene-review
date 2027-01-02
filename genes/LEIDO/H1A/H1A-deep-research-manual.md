# H1A manual deep research

## Summary

`LEIDO/H1A` encodes UniProtKB:P11718, a 974 aa probable P3A-type plasma
membrane proton ATPase in *Leishmania donovani*. Meade et al. 1987 cloned the
first tandem cation-transporting ATPase gene from *L. donovani* and reported
that the predicted protein has the domains expected of an aspartyl-phosphate
P-type cation ATPase [source: PMID:2828921 "all the structural and functional domains expected to be present"]. Meade et al. 1989 sequenced the second tandem gene,
ATPase 1b/H1B, and showed that the H1A and H1B coding sequences are extremely
similar but have distinct transcripts [source: PMID:2469011 "The sequence of this gene was very similar to its upstream neighbor (ATPase 1a)."].

The strongest direct activity paper is Grigore and Meade 2006, which expressed
LDH1A and LDH1B in a *Saccharomyces cerevisiae* strain deficient in endogenous
H+-ATPase activity. Their abstract reports the isoform difference for both
traits, demonstrating that LDH1A encodes a functional proton pump
[source: PMID:16442543 "LDH1A, but not LDH1B, supports yeast growth at pH 3 and LDH1A shows a greater ability to acidify media."].
Swiss-Prot curates P11718 with EC 7.1.2.1/Rhea:20852, cell-membrane location,
and Type IIIA P-type cation-transport ATPase family membership.

## 2026-12-08 curation notes

- `just fetch-gene LEIDO H1A` seeded seven electronic GOA rows for P11718:
  nucleotide binding, ATP binding, plasma membrane, P-type proton-exporting
  transporter activity, membrane, ATP hydrolysis activity, and proton export
  across plasma membrane.
- `just fetch-gene-pmids LEIDO H1A` found no PMIDs in the seeded GOA rows,
  which cite only GO_REF electronic mappings. I fetched the three H1A/H1B
  primary papers named in Swiss-Prot or in the direct LDH1A/LDH1B functional
  literature: PMID:2828921, PMID:2469011, and PMID:16442543. All three are
  abstract-only in the local cache.
- `just deep-research-falcon LEIDO H1A --fallback perplexity-lite` failed
  because only `claude_code` is registered as an automated deep-research
  provider in this runtime. I wrote these notes from the cached primary-paper
  abstracts, the Swiss-Prot record, and local PTHR42861 metadata instead.
- The MF and process rows are sound for a P3A proton pump: the sequence has the
  P-type ATPase domains, Grigore and Meade demonstrated LDH1A proton-pump
  activity by yeast complementation and medium acidification, and UniProt
  curates a P-type H+-export reaction.
- The `GO:0000166` nucleotide-binding and `GO:0016020` membrane rows are true
  but less informative than ATP binding and plasma membrane, respectively.
- The generic ATP binding and ATP hydrolysis activities are true mechanistic
  features of the P-type proton ATPase but are not the specific core molecular
  function.
- Candidate IBA scope query, not an asserted PAINT defect: local
  `just fetch-panther-paint PTHR42861` resolved a GO-Central IBD for P-type
  proton-exporting transporter activity on PTN000644064, a eukaryotic
  plasma-membrane H+-ATPase node. P11718 is a PTHR42861 Type IIIA H+-ATPase,
  but LEIDO has no GO-Central IBA rows in the seeded GOA snapshot.
