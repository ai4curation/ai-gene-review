---
title: "GO term request: guide RNA-directed nucleic acid target recognition activity"
autolink_gene_symbols: false
---

# GO new term request (draft): guide RNA-directed nucleic acid target recognition activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from two
identical drafts (`genes/STRP1/cas9`, `genes/NEIM8/cas9`). **File together with**
[guide RNA-dependent nucleic acid endonuclease activity](guide-rna-dependent-endonuclease.md) — the two
are deliberately a pair, and their labels need harmonising before filing (see *Nomenclature*).

- **Label:** guide RNA-directed nucleic acid target recognition activity
- **Aspect:** molecular_function
- **Definition:** Binding to a nucleic acid target at a site whose sequence is specified by base-pairing
  with a separate, non-covalently bound guide RNA, such that altering the guide RNA sequence alters the
  target site that is recognised without any change to the polypeptide. The gene product supplies the
  guide-binding site and the machinery for unwinding the target and forming a guide:target heteroduplex;
  it does not itself encode the target sequence specificity.
- **Definition references:** PMID:22745249, PMID:24476820, PMID:31668930
- **Parent(s) (is_a):** GO:0003676 nucleic acid binding
- **Synonyms:** RNA-guided target recognition activity (EXACT); crRNA-directed target recognition activity (NARROW)
- **Cross-references:** none (no Rhea or EC; this is a binding term)
- **Example gene products:** UniProtKB:Q99ZW2 (Cas9, *Streptococcus pyogenes* M1 GAS);
  UniProtKB:C9X1G5 (Cas9, *Neisseria meningitidis* 8013); UniProtKB:U2UMQ6 and UniProtKB:A0Q7Q2 (Cas12a);
  UniProtKB:C7NBY4 and UniProtKB:P0DOC6 (Cas13a); class 1 surveillance subunits via `contributes_to`
  (UniProtKB:Q46901, UniProtKB:Q02ML9 and the other Cascade/Csy subunits)

## Why the term is needed

Programmable, guide-dependent target recognition is the defining property of every CRISPR-Cas effector,
and GO cannot express it. No molecular-function label contains "guide RNA", "RNA-guided" or "CRISPR"
(QuickGO ontology search, re-checked 2026-12-22: the only CRISPR terms are `GO:0099048`, `GO:0043571`,
`GO:0098672` and the obsoleted `GO:0110132`/`GO:0110133`, all biological process).

The nuclease chemistry, by contrast, is well covered (`GO:0004520` DNA endonuclease activity,
`GO:0004521` RNA endonuclease activity, `GO:1990238` double-stranded DNA endonuclease activity), which is
exactly why the gap matters: with only those terms, Cas9 is annotated indistinguishably from an unguided
restriction endonuclease, and a Cascade or Csy complex from a generic double-stranded DNA binding protein.

## Scope decisions carried from the drafts

- **Pitched above any one system**, so that it serves Cas9, Cas12a, Cas13a, Cascade/Csy subunits and
  Csm/Cmr complexes alike. Class 1 multi-subunit effectors carry it with `contributes_to`.
- **PAM (or PFS) dependence is deliberately excluded from the definition**, because it is protein-encoded
  and orthologue-specific: SpCas9 reads NGG, NmeCas9 an N4GAYW-class motif, Cas13a uses a protospacer
  flanking site. It belongs on child terms or individual annotations, not on the general concept.
- **Recognition is kept separate from cleavage** because the two dissociate in both directions: dCas9 and
  a Cas13a HEPN mutant retain recognition and lose cleavage, and AcrIIC1 produces the same separation
  pharmacologically ([source: PMID:28844692 "blocks DNA cleavage by multiple Cas9 orthologs without impacting DNA binding"],
  PMID:28844692). Merging them would make a catalytically dead but guide-loaded effector unannotatable.

## Nomenclature

The two drafts in this pair use different modifiers — "guide RNA-**directed**" for recognition and
"guide RNA-**dependent**" for the endonuclease — and the drafts' own proposed children disagree with each
other in the same way (`genes/STRP1/cas9` writes "guide RNA-directed DNA endonuclease activity",
`genes/ACISB/cas12a` writes "guide RNA-dependent DNA endonuclease activity"). They should be filed with
one modifier. This project has no basis for choosing between them; GO's nomenclature preference should
settle it, with the rejected form kept as an exact synonym.

## References

- PMID:22745249 — [source: PMID:22745249 "the mature crRNA that is base-paired to trans-activating crRNA (tracrRNA) forms a two-RNA structure that directs the CRISPR-associated protein Cas9 to introduce double-stranded (ds) breaks in target DNA"]; [source: PMID:22745249 "Addition of tracrRNA substantially enhanced target DNA binding by Cas9, whereas little specific DNA binding was observed with Cas9 alone or Cas9-crRNA"]
- PMID:24476820 — [source: PMID:24476820 "sequences fully complementary to the guide RNA but lacking a nearby PAM are ignored by Cas9-RNA"]
- PMID:31668930 — [source: PMID:31668930 "The 8 nts of the TS base pair with seed nts 17-24 of the sgRNA guide region to form an RNA-DNA heteroduplex"]
- PMID:28844692 — [source: PMID:28844692 "AcrIIC1 blocks DNA cleavage by multiple Cas9 orthologs without impacting DNA binding, effectively transforming catalytically active Cas9 into catalytically inactive dCas9"]

## Drafted in

`genes/STRP1/cas9`, `genes/NEIM8/cas9`. Recorded as an `ONTOLOGY` knowledge gap with status `NARROWING`
in `modules/crispr_cas_adaptive_immunity.yaml`.
