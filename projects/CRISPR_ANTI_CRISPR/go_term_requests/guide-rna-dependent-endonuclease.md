---
title: "GO term request: guide RNA-dependent nucleic acid endonuclease activity"
autolink_gene_symbols: false
---

# GO new term request (draft): guide RNA-dependent nucleic acid endonuclease activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from four
identical drafts (`genes/ACISB/cas12a`, `genes/FRATN/cas12a`, `genes/LEPBD/cas13a`, `genes/LEPSD/cas13a`).
**File together with** [guide RNA-directed nucleic acid target recognition activity](guide-rna-directed-target-recognition.md),
whose *Nomenclature* section records the modifier that needs harmonising across the pair.

- **Label:** guide RNA-dependent nucleic acid endonuclease activity
- **Aspect:** molecular_function
- **Definition:** Catalysis of the cleavage of ester linkages within a nucleic acid molecule by creating
  internal breaks, where the position of cleavage is determined by base pairing between the substrate and
  a separate guide RNA bound non-covalently by the enzyme. The guide RNA is neither substrate nor product;
  it programs the sequence specificity of an enzyme whose active site is otherwise sequence-non-specific,
  so that the specificity of the catalysis is a property of the bound guide rather than of the protein.
- **Definition references:** PMID:26422227, PMID:27114038, PMID:28757251, PMID:27669025
- **Parent(s) (is_a):** GO:0004519 endonuclease activity
- **Synonyms:** RNA-guided endonuclease activity (EXACT)
- **Children requested alongside:** guide RNA-dependent DNA endonuclease activity (Cas9 and Cas12
  families; also `is_a` GO:0004520 DNA endonuclease activity) and guide RNA-dependent RNA endonuclease
  activity (Cas13 and type III effectors; also `is_a` GO:0004521 RNA endonuclease activity)
- **Cross-references:** none (UniProt gives Cas12a and Cas13a only partial EC numbers; no Rhea reaction)
- **Example gene products:** UniProtKB:U2UMQ6 (Cas12a, *Acidaminococcus* sp. BV3L6); UniProtKB:A0Q7Q2
  (Cas12a, *Francisella tularensis* subsp. *novicida* U112); UniProtKB:C7NBY4 (Cas13a, *Leptotrichia
  buccalis*); UniProtKB:P0DOC6 (Cas13a, *Leptotrichia shahii*); UniProtKB:Q99ZW2 and UniProtKB:C9X1G5 (Cas9)

## Why the term is needed

Every CRISPR effector — and every other guide-dependent nuclease — can currently only be annotated with a
term that describes its chemistry (`GO:0004520`, `GO:0004521`, `GO:0004530`, `GO:1990238`) and is therefore
indistinguishable in GO from an unguided nuclease of the same chemistry. For Cas12a that is the single most
important thing about the protein: the sequence it cuts is set by the spacer content of the CRISPR array, is
heritable, and changes without any change to the protein.

LbuCas13a makes the cost unusually visible. Its two reactions — crRNA maturation and target-activated
trans-cleavage of single-stranded RNA — are separable in both directions by mutation, differ in metal
requirement and in product chemistry, and sit in different domains, yet both have to be annotated with the
same single term `GO:0004521`. The property that distinguishes them is precisely guide dependence.

## Scope decisions carried from the drafts

- **Scoped to the nuclease function, not to recognition in general**, so that catalytically dead
  guide-loaded effectors (dCas9, Cas13a HEPN mutants) are handled by the companion binding term instead.
- **The parent accommodates class 1 multi-subunit effectors** through `contributes_to`, so Cascade/Csy and
  Csm/Cmr subunits do not need their own branch.

## References

- PMID:26422227 — [source: PMID:26422227 "Cpf1 is a single RNA-guided endonuclease lacking tracrRNA, and it utilizes a T-rich protospacer-adjacent motif. Moreover, Cpf1 cleaves DNA via a staggered DNA double-stranded break."]
- PMID:27114038 — [source: PMID:27114038 "AsCpf1 recognizes the crRNA scaffold and the 5′-TTTN-3′ PAM in structure- and sequence-dependent manners."]
- PMID:28757251 — [source: PMID:28757251 "Cas13a, a type VI-A CRISPR-Cas RNA-guided RNA ribonuclease, degrades invasive RNAs targeted by CRISPR RNA (crRNA)"]
- PMID:27669025 — [source: PMID:27669025 "bacterial C2c2 possesses a unique RNase activity responsible for CRISPR RNA maturation that is distinct from its RNA-activated single-stranded RNA degradation activity"]

## Drafted in

`genes/ACISB/cas12a`, `genes/FRATN/cas12a`, `genes/LEPBD/cas13a`, `genes/LEPSD/cas13a`. Recorded as an
`ONTOLOGY` knowledge gap with status `NARROWING` in `modules/crispr_cas_adaptive_immunity.yaml`.
