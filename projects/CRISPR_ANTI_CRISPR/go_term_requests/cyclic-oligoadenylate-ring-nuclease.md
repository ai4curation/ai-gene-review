---
title: "GO term request: cyclic oligoadenylate ring nuclease activity"
autolink_gene_symbols: false
---

# GO new term request (draft): cyclic oligoadenylate ring nuclease activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** From one draft
(`genes/SIRV1/orf114`), but it is not a single-gene request: the reaction is already in Rhea and curated on
two reviewed host enzymes, which would gain the term through rhea2go.

- **Label:** cyclic oligoadenylate ring nuclease activity
- **Aspect:** molecular_function
- **Definition:** Catalysis of the endonucleolytic cleavage of internal 3'-5' phosphodiester linkages within
  a cyclic oligoadenylate second messenger, opening the ring and cutting it into shorter linear
  oligoadenylate products bearing a 2',3'-cyclic phosphate. For the cyclic tetra-adenylate substrate this is
  two successive transesterifications, yielding two di-adenylates from one ring rather than a single
  ring-opened tetramer.
- **Definition references:** PMID:31942067
- **Parent(s) (is_a):** GO:0004521 RNA endonuclease activity
- **Synonyms:** cA4 ring nuclease activity (NARROW); CRISPR ring nuclease activity (EXACT)
- **Cross-references:** RHEA:58012 (cyclic tetraadenylate = 2 5'-hydroxy-diadenylate 2',3'-cyclic
  phosphate); CHEBI:142457 (cyclic tetraadenylate(4-)), CHEBI:142458 (5'-hydroxy-diadenylate with a
  cyclic 2',3' phosphate);
  EC:4.6.1.- — see *Parentage and the EC class* below
- **Example gene products:** UniProtKB:Q97YD2 (ring nuclease SSO1393 / Crn1, *Saccharolobus solfataricus*;
  carries RHEA:58012 with `ECO:0000269|PubMed:30232454`); UniProtKB:Q7LYJ6 (ring nuclease SSO2081 / Crn2,
  same organism, same reaction); UniProtKB:Q8QL27 (protein 114 / gp29, *Sulfolobus islandicus* rod-shaped
  virus 1 — the viral AcrIII-1 case, see *UniProt-side gap*)

## Why the term is needed

GO has no term for cleavage of a cyclic oligoadenylate messenger, and each available alternative is either
too general or simply wrong:

- `GO:0004521` RNA endonuclease activity — asserted on the SIRV1 entry as the nearest existing term, and
  defensible, because cyclic tetra-adenylate is a short ribonucleotide and ring opening is an internal
  phosphodiester cleavage. But it loses the substrate entirely, and the substrate is what the enzyme is for.
- `GO:0001730` 2'-5'-oligoadenylate synthetase activity — the metazoan OAS enzyme, which *synthesises* a
  different, linear 2'-5'-linked molecule. Wrong in both direction and chemistry; it must not be used for
  this family, nor for the Cas10 cyclase that makes the substrate.
- `GO:0004112` cyclic-nucleotide phosphodiesterase activity — about cAMP and cGMP and about generating a
  linear nucleoside monophosphate, which is neither the substrate nor the product here.

## Parentage and the EC class

UniProt gives these enzymes EC 4.6.1.- (phosphorus-oxygen lyases), consistent with a transesterification
that leaves a 2',3'-cyclic phosphate rather than a hydrolysis. The drafted parent `GO:0004521` sits under
hydrolase activity. GO already tolerates this for the RNase A-type chemistry, which it places under
ribonuclease terms, so `GO:0004521` is the pragmatic parent — but the EC 4.6.1.- assignment should be
flagged when the term is created, so the xref is decided deliberately rather than inherited.

**The weaker link in the parentage is the substrate, not the EC class.** `GO:0004521` is RNA endonuclease
activity, and whether a cyclic tetra-adenylate counts as "RNA" is genuinely arguable. By composition cA4 is a
ribo-oligonucleotide — four adenosine monophosphates in 3'-5' linkage — so the term is defensible, which is
the case the page above makes. Against it: cA4 is a closed ring acting as a diffusible second messenger
rather than a transcript, and the companion
[cyclic oligoadenylate binding](cyclic-oligoadenylate-binding.md) request on this same substrate asks for a
parent in the *cyclic nucleotide* branch (`GO:0030551`), where `GO:0035438` cyclic-di-GMP binding already
sits. Two requests in one set classifying the same molecule into two different branches is the kind of thing
a GO curator will notice, and the two answers lead to different parents here — `GO:0004521`, or a
cyclic-nucleotide-directed esterase term that does not yet exist. The EC-class tension above is bookkeeping
GO can settle either way; this one decides whether the term sits in the RNA branch at all. It is flagged
rather than argued, because this project has no basis for choosing between the two readings.

## Rhea and rhea2go

RHEA:58012 exists and is unmapped to GO. In this repository's Rhea completeness analysis
(`projects/RHEA/completeness/unmapped_candidates.tsv`) it is listed in the `E_noec` tier with two UniProt
entries — Q97YD2 and Q7LYJ6, confirmed by a UniProt query on 2026-12-22. Creating the term with the Rhea
xref therefore delivers it to both host ring nucleases at once.

## UniProt-side gap

UniProt still carries Q8QL27 as "Uncharacterized protein 114" with no EC number, no catalytic activity and
no Rhea reaction, although PMID:31942067 establishes the ring nuclease activity of SIRV1 gp29 directly. A
request to UniProt to name the entry and curate the reaction would let rhea2go reach the viral AcrIII-1
case as well as the host enzymes.

## References

- PMID:31942067 — [source: PMID:31942067 "Both proteins possess a potent ring nuclease activity, rapidly degrading cA4 to generate linear di-adenylate (ApA>P) with a cyclic 2’,3’ phosphate"]; [source: PMID:31942067 "Both SIRV1 gp29 and YddF enzymes show a strong preference for cA4 over cA6"]
- PMID:30232454 — named here only as the evidence attribution UniProt carries on Q97YD2 for RHEA:58012
  (`ECO:0000269|PubMed:30232454`). It is **not cached in `publications/`** and was not read for this draft;
  whoever files the request should read it, since it is the primary characterisation of the host enzyme
  offered as the term's first example.

## Drafted in

`genes/SIRV1/orf114`. The anti-CRISPR module (`modules/anti_crispr_suppression.yaml`) records the related
*biological* open question — when native gp29 expression actually provides a counter-defence benefit — which
is a knowledge gap and not an ontology gap; it is carried forward in the index page rather than here.
