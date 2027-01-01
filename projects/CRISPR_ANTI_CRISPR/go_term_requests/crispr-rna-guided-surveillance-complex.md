---
title: "GO term request: CRISPR RNA-guided surveillance complex"
autolink_gene_symbols: false
---

# GO new term request (draft): CRISPR RNA-guided surveillance complex

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from
nine identical drafts in the class 1 subunit reviews (see *Drafted in*).

- **Label:** CRISPR RNA-guided surveillance complex
- **Aspect:** cellular_component
- **Definition:** A ribonucleoprotein complex composed of CRISPR-associated (Cas) proteins assembled
  around a single mature CRISPR RNA (crRNA), which uses the crRNA as a guide to locate nucleic acid
  complementary to its spacer sequence and thereby licenses destruction of that target.
- **Definition references:** PMID:25103409, PMID:23079036, PMID:32170016, PMID:21536913
- **Parent(s) (is_a):** GO:1990904 ribonucleoprotein complex
- **Synonyms:** Cascade complex (NARROW); Csy complex (NARROW); crRNA-guided surveillance complex (EXACT)
- **Cross-references:** ComplexPortal:CPX-1005 (Cascade complex, *Escherichia coli* K12; participants
  P76632, Q46897, Q46899, Q46901, Q46898 plus CHEBI:134528 CRISPR RNA — checked 2026-12-22 against the
  Complex Portal web service); CHEBI:134528 (CRISPR RNA)
- **Example gene products:** type I-E Cascade, *Escherichia coli* K-12 — UniProtKB:Q46901 (CasA/Cse1),
  UniProtKB:P76632 (CasB/Cse2), UniProtKB:Q46899 (CasC/Cas7), UniProtKB:Q46898 (CasD/Cas5),
  UniProtKB:Q46897 (CasE/Cas6e); type I-F Csy, *Pseudomonas aeruginosa* UCBPP-PA14 —
  UniProtKB:Q02ML9 (Csy1/Cas8f), UniProtKB:Q02MM0 (Csy2/Cas5f), UniProtKB:Q02MM1 (Csy3/Cas7f),
  UniProtKB:Q02MM2 (Cas6f)

## Why the term is needed

GO's entire CRISPR vocabulary is biological process: `GO:0099048` CRISPR-cas system, `GO:0043571`
maintenance of CRISPR repeat elements, `GO:0098672` symbiont-mediated suppression of host CRISPR-cas
system, plus the obsoleted `GO:0110132` and `GO:0110133`. There is no cellular-component term, so every
curated Cascade, Csy, Csm and Cmr subunit lands on `GO:0032991` protein-containing complex or on its
generic descendant `GO:1990904` ribonucleoprotein complex, which does not distinguish these assemblies
from the ribosome or a spliceosome.

The surveillance complex is the unit that performs recognition in class 1 systems, so the absence of a
term means the central actor of class 1 interference cannot be named as a component, and subunit
annotations cannot be grouped by the complex they belong to. It is also the surface that a whole family
of phage anti-CRISPR proteins attacks (AcrF1 on the Cas7f backbone, AcrF8 on the crRNA, AcrIE3 on
Cas8e), so the counter-defence curation has nothing to point at either.

## Definition comment (not the definition)

### Why the definition stops at recognition

An earlier draft of this page carried a second definition sentence — the complex "additionally recognises a
protospacer-adjacent motif, forms an R-loop at the target, and recruits a trans-acting nuclease for target
destruction". That is true of type I, and only of type I, so it cannot sit in the definition of a term that
this page asks to group Cascade, Csy, Csm and Cmr. Type III effectors engage a nascent transcript rather
than a PAM-flanked duplex, and two of the three clauses fail outright:

- **They do not read a PAM.** Self/non-self discrimination is made on the crRNA 5'-handle against the
  sequence flanking the target RNA, and it is *inhibitory* rather than permissive — base-pairing there shuts
  the nuclease off (PMID:27105119).
- **Their nuclease is an integral subunit, not a recruited one.** The ssDNase activity is carried by the HD
  domain of the complex's own Cas10 subunit; what gets recruited is the whole complex to the transcribed
  DNA, not a nuclease to the complex (PMID:27105119).

Left in the definition, the sentence would have scoped the new class to type I and the Csm/Cmr subunits
would still have had nowhere to go, which is the thing filing one grouping term instead of nine was meant to
avoid. The subtype mechanics belong here, in the definition comment, where a curator reads them as
elaboration rather than as differentia.

| System | Target engaged | Discrimination | Nuclease |
|---|---|---|---|
| type I (Cascade, Csy) | dsDNA protospacer | PAM, permissive | Cas3, recruited in *trans* |
| type III (Csm, Cmr) | nascent target RNA | crRNA 5'-handle, inhibitory | Cas10 HD, integral subunit |

### Composition

| System | Complex | Stoichiometry | crRNA |
|---|---|---|---|
| type I-E (*E. coli*) | Cascade | Cas8e(1)/Cse2(2)/Cas7(6)/Cas5(1)/Cas6e(1) | one 61-nt crRNA |
| type I-F (*P. aeruginosa*) | Csy | Cas8f(1)/Cas5f(1)/Cas7f(6)/Cas6f(1) | one 60-nt crRNA |

No type III stoichiometry is given because no Csm or Cmr subunit is reviewed in this repository; the two
reviewed type III genes are both the Cas10 catalytic subunit (`genes/STRTR/cas10`, `genes/THET8/cas10`).
Whoever files the request should add a Csm/Cmr row from the structural literature.

## Children, if wanted

Subtype children (Cascade, Csy, Csm, Cmr) would follow naturally, but the drafts deliberately ask for
the grouping term first: it is the one that lets the anti-CRISPR and structural curation be written at
all, and the subtype distinctions are already carried by the subunit names.

## References

- PMID:25103409 — [source: PMID:25103409 "both assemblies consist of 11 protein subunits and a single 61-nt crRNA that traverses the length of the complex"]
- PMID:23079036 — [source: PMID:23079036 "The E. coli Cascade complex is a 405 KDa ribonucleoprotein complex assembled from crRNA and five functionally essential Cse proteins"]
- PMID:32170016 — [source: PMID:32170016 "The Csy complex is comprised of four types of Cas proteins (Cas5f-8f) and a single 60-nt crRNA"]
- PMID:21536913 — [source: PMID:21536913 "the Csy proteins (Csy1-4) assemble into a 350 kDa ribonucleoprotein complex that facilitates target recognition by enhancing sequence-specific hybridization between the CRISPR RNA and complementary target sequences"]
- PMID:27105119 — cited for the definition comment, not the definition: [source: PMID:27105119 "ssDNase activity is confined to the HD-domain of Cas10"]; [source: PMID:27105119 "base-pairing between crRNA 5'-handle and target RNA 3'-flanking sequence inhibits Cas10 ssDNase to prevent self-targeting"]; [source: PMID:27105119 "crRNA-guided StCsm binding to the emerging transcript recruits Cas10 DNase to the actively transcribed phage DNA"]

## Drafted in

`genes/ECOLI/casA`, `genes/ECOLI/casB`, `genes/ECOLI/casC`, `genes/ECOLI/casD`, `genes/ECOLI/casE`,
`genes/PSEAB/cas6f`, `genes/PSEAB/csy1`, `genes/PSEAB/csy2`, `genes/PSEAB/csy3` — nine
`proposed_new_terms` entries with the same label, parent and definition. The five *E. coli* drafts and
the four *P. aeruginosa* drafts differ only in a trailing sentence naming their own system's
stoichiometry; that sentence is moved to the table above so the request is one term, which is what the
Csy drafts already say they intend.

## Notes

GO ids and obsoletion status checked against QuickGO on 2026-12-22; `GO:0110132` and `GO:0110133`
confirmed obsolete. The Complex Portal entry was fetched directly rather than searched, and its five
UniProt participants are exactly the five *E. coli* entries reviewed here.
