# CET notes

## 2026-12-12

Seeded `TOXGM/CET` from UniProt accession S8F0G9 with the folder/prefix `CET`,
matching the `CET_TOXGM` mnemonic and the TgCet name used for TGME49_224650 in
the primary paper. Falcon deep research was unavailable in this environment and
the configured `perplexity-lite` fallback was also unavailable, so this review
uses the cached primary full text manually instead of a generated provider
summary.

The only GOA rows were four IEA rows: the EC-derived specific activity
`GO:0140818`, an InterPro-derived parent term `GO:0004651`, an ARBA-derived
generic hydrolase term, and UniProt-SubCell nucleus. UniProt has no PANTHER
family for this entry.

Aswale, Kashyap and Deshmukh characterized the Toxoplasma capping apparatus and
identified the three separate enzymes as TgCet, TgCeg and TgCmt [source: PMID:40595475 "The identified candidate Toxoplasma RNA triphosphatase, guanylyltransferase, and guanine-N7 methyltransferase were named TgCet"] (RNA triphosphatase-mediated mRNA capping is essential for maintaining transcript homeostasis and the survival of Toxoplasma gondii). The recombinant TgCet assays support the
EC-derived `mRNA 5'-triphosphate monophosphatase activity`: full-length TgCet
released phosphate from NTPs in a manganese-dependent assay that was ineffective
at 5 mM magnesium, lost most ATPase activity after E366A/E726A mutation of
conserved tunnel residues, and acted on an RNA substrate to confirm that "TgCet
indeed has RNA triphosphatase activity" [PMID:40595475].

The UniProt nucleus row is backed by direct localization. Anti-TgCet antibodies
showed that the protein was expressed in tachyzoites and bradyzoites and
"localized in the nucleus of the tachyzoite and bradyzoite stages" in both
asexual stages [PMID:40595475]. The same nuclear residence fits the
co-transcriptional first step of capping.

The process term missing from GOA is `GO:0006370`
`7-methylguanosine mRNA capping`. The biochemical work places TgCet as the first
enzyme in the TgCet/TgCeg/TgCmt capping system, and auxin-induced depletion of
the endogenous protein reduced the capped RNA pool: "rapid depletion of TgCet
leads to downregulation of global m7G-capped transcripts of essential genes"
[PMID:40595475]. A plasmid carrying TgCet also complemented yeast cells lacking
endogenous Cet1: "We found that 2μ TgCet, TgCeg, and TgCmt supported the growth
of Δcet1, Δceg1, and Δabd1 cells, respectively" [PMID:40595475]. Because TgCet
is the enzyme that removes the terminal phosphate during mRNA cap synthesis,
this is direct participation in mRNA capping, not just a growth or survival
phenotype.
