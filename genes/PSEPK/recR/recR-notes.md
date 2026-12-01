# recR curation notes

## 2026-08-08 pathway pass

The Q88F32 HAMAP record assigns RecR to RecBC-independent recombinational repair
and states that it may act with RecF and RecO [file:PSEPK/recR/recR-uniprot.txt,
"It may act with RecF and RecO."]. P. aeruginosa structural work directly
describes RecR complexes with RecF and RecO that facilitate RecA loading
[PMID:29633970, "It forms complexes with RecF and RecO that can facilitate the
loading of RecA onto ssDNA in the RecFOR pathway."].

GO:0000730 is proposed by ISS from reviewed E. coli RecR UniProtKB:P0A7H6, with
the genus-level paper supplying independent mechanistic support.

## 2026-12-01 refine the metal-binding term

`GO:0046872` metal ion binding is now `MODIFY` to `GO:0008270` zinc ion binding
rather than kept as a non-core generic parent. The row's own evidence identifies
the metal, so the general term is less specific than what supports it:

- `GO_REF:0000002` is InterPro2GO, and the matching signature is IPR015967
  Rcmb_RecR_Znf [file:PSEPK/recR/recR-uniprot.txt, "DR   InterPro; IPR015967;
  Rcmb_RecR_Znf."], with the Pfam domain `PF02132` RecR_ZnF
  [file:PSEPK/recR/recR-uniprot.txt, "DR   Pfam; PF02132; RecR_ZnF; 1."].
- The record carries a C4-type zinc finger feature over residues 57..72,
  annotated from HAMAP-Rule MF_00017.

The previous `supported_by` quoted only the record's own `DR GO; GO:0008270`
cross-reference line, which restates an annotation rather than supporting it and
is a validation error in this repo; it has been replaced with the signature
lines above.

**UniProt is the sole source for the zinc claim.** The cached PMID:29633970 text
contains no zinc mention, so the genus-level structure paper does not corroborate
it. Worth confirming against the full text of that structure paper, which would
be the natural place for the metal site to be described.
