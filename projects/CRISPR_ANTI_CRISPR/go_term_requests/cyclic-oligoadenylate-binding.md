---
title: "GO term request: cyclic oligoadenylate binding"
autolink_gene_symbols: false
---

# GO new term request (draft): cyclic oligoadenylate binding

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Consolidated from two
identical drafts (`genes/MYCTU/csm6`, `genes/THET8/csm6`). Companion to
[cyclic oligoadenylate synthase activity](cyclic-oligoadenylate-synthase.md) (which makes the ligand) and
[cyclic oligoadenylate ring nuclease activity](cyclic-oligoadenylate-ring-nuclease.md) (which destroys it).

- **Label:** cyclic oligoadenylate binding
- **Aspect:** molecular_function
- **Definition:** Binding to a cyclic oligoadenylate, a closed ring of three to six adenosine
  5'-monophosphate units joined by 3'-5' phosphodiester bonds, such as cyclic tetraadenylate or cyclic
  hexaadenylate. Cyclic oligoadenylates are second messengers synthesised from ATP by the Cas10 subunit of
  type III CRISPR-Cas effector complexes, and are bound by the CRISPR-associated Rossmann fold (CARF)
  domains of accessory effectors and of the ring nucleases that degrade them.
- **Definition references:** PMID:28722012, PMID:28663439, PMID:26763118
- **Parent(s) (is_a):** GO:0030551 cyclic nucleotide binding
- **Synonyms:** cOA binding (EXACT); cyclic tetraadenylate binding (NARROW); cyclic hexaadenylate binding (NARROW)
- **Cross-references:** CHEBI:142457 (cyclic tetraadenylate(4-)), CHEBI:142456 (cyclic hexaadenylate(6-)).
  **No ChEBI grouping class for cyclic oligoadenylate was found** (searched 2026-12-22), so a clean single
  `has_primary_input` xref of the kind `GO:0035438` carries (CHEBI:58805 c-di-GMP(2-)) is not available; see
  *ChEBI-side gap* below.
- **Example gene products:** UniProtKB:P71635 (Csm6, *Mycobacterium tuberculosis* H37Rv);
  UniProtKB:Q53W17 (Csm6, *Thermus thermophilus* HB8); the CARF domains of the ring nucleases
  UniProtKB:Q97YD2 and UniProtKB:Q7LYJ6

## Why the term is needed

GO discriminates cyclic-nucleotide ligands at exactly this granularity and already has the two bacterial
cyclic-dinucleotide cases, both under `GO:0030551` cyclic nucleotide binding: `GO:0035438` cyclic-di-GMP
binding and `GO:0180001` cyclic-di-AMP binding. There is no term for cyclic oligoadenylate, the ligand of
every CARF-domain effector in type III CRISPR systems, so the series is simply missing its third member.

For Csm6 the function is the defining property of the gene product: the CARF domain performs no catalysis
and exists solely to recognise this ligand and transmit the signal to the HEPN active site.

## Why the parent cannot stand in, and a note on its definition

The drafts argue that `GO:0030551` cannot be used in place of a specific term, because it is defined as
"Binding to a cyclic nucleotide, a nucleotide in which the phosphate group is in diester linkage to two
positions on the sugar residue" — an intramolecular ring on a single ribose, as in cAMP and cGMP. In a
cyclic oligoadenylate each phosphate bridges two *different* riboses.

Checked against QuickGO on 2026-12-22, that argument holds for the annotation but the parentage is already
settled by precedent: `GO:0035438` cyclic-di-GMP binding is itself a descendant of `GO:0030551` despite
having exactly the same mismatch with its definition text. So `GO:0030551` is the right parent, and the
definition text of `GO:0030551` is the thing that is wrong — it should be widened to cover
intermolecular cyclic (oligo)nucleotides, or the mismatch noted, since three of its children are now of
that kind. **That definition fix is worth raising with the term request** rather than separately.

## ChEBI-side gap

ChEBI has the two individual species (CHEBI:142457 cyclic tetraadenylate(4-), CHEBI:142456 cyclic
hexaadenylate(6-)) but no grouping class covering cA3–cA6. A ChEBI request for "cyclic oligoadenylate"
as a parent of those two (and of cA3/cA5 when they are added) would let this GO term carry a single
`has_primary_input` xref instead of enumerating species, and would equally serve the synthase and ring
nuclease terms.

## References

- PMID:28722012 — [source: PMID:28722012 "Upon target RNA binding by the interference complex, its Cas10 subunit converts ATP into a cyclic oligoadenylate product, which allosterically activates Csm6 by binding to its CRISPR-associated Rossmann fold (CARF) domain."]
- PMID:28663439 — [source: PMID:28663439 "Acting as signaling molecules, cyclic oligoadenylates bind Csm6 to activate its nonspecific RNA degradation."]
- PMID:26763118 — [source: PMID:26763118 "The dimer interface of the CARF domains features a conserved electropositive pocket that may function as a ligand-binding site for allosteric control of ribonuclease activity."]

## Drafted in

`genes/MYCTU/csm6`, `genes/THET8/csm6`. Recorded with the synthase gap as an `ONTOLOGY` knowledge gap in
`modules/crispr_cas_adaptive_immunity.yaml`.
