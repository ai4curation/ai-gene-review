# CFB (human, UniProt P00751) — review notes

Reviewed 2026-12-22. Status DRAFT. All 55 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Complement factor B, the secreted zymogen carrying the catalytic subunit of the alternative-pathway
C3 and C5 convertases: three sushi modules, a Mg2+-binding VWA domain and a chymotrypsin-like
protease domain with the His526-Asp576-Ser699 triad (UniProt FT ACT_SITE).
[source: PMID:3638964 "The association of Factor B with C3b (the major fragment of complement component C3) in the presence of Mg2+ results in the formation of a bimolecular zymogen, C3b,B, which is activated by the serine proteinase Factor D, generating the C3 convertase, C3b,Bb (EC 3.4.21.47)."]
[source: PMID:9748277 "Factor B and C2 are serine proteases that carry the catalytic sites of the complement C3 and C5 convertases."]
Surface-bound convertases are what makes the membrane attack complex bactericidal
[source: PMID:30643019 "In order to permeabilize both the bacterial outer and inner membrane and thus kill a bacterium, MACs need to be assembled locally by the C5 convertase enzymes."].

## Sources and limits

- `CFB-uniprot.txt` and cached publications for 15 of the 16 GOA PMIDs. Full text is cached for
  PMID:30643019 and PMID:23533145 (read); the rest are abstract-only or, for PMID:6769474 and
  PMID:6919543, title-only, which each `reference_review` states.
- `publications/PMID_8225386.md` does not exist in the repository (checked with
  `git cat-file -e HEAD:publications/PMID_8225386.md`, which also fails). Its title and abstract were
  read from PubMed (recombinant human factor B reconstituting factor B-depleted serum); the review's
  reference title comes from that PubMed record, and nothing is quoted from the paper. The fetch
  should cache it.
- The cached abstract of PMID:624565 has characters lost in the cached text (several "[unk]" marks),
  so quotes from it are kept to short fragments that survive intact.
- Reactome: 16 of the 17 cited entries exist at HEAD and were read with `git show`, but `reactome/`
  is outside this sparse checkout, so they are not quoted and their titles were filled from the
  cached display names. R-HSA-173736 (the alternative-pathway row) is not in the cached set at all;
  its title is still the stub's placeholder and its `reference_review` says so.
- QuickGO: term lookups and ancestor/descendant checks for GO:0001848/0001851, GO:0004252,
  GO:0006508, GO:0006956/0006957, GO:0005886, GO:0009986, GO:0106139, GO:0070062, GO:0072562; the
  P00751 annotation set (55 rows) to read `assigned_by` and WITH/FROM for every row. UniProt REST
  for the WITH/FROM accessions (C3 P01024, CFHR4 Q92496 isoforms 1 and 3).
- No PANTHER/phylo extract (PANTHER data unreachable), so neither IBA row was overruled.
- No provider deep research.

## Decisions

- Core: serine-type endopeptidase activity and complement component C3b binding, in alternative
  pathway complement activation, located in the extracellular region, at the cell surface and on
  the symbiont (bacterial) cell surface.
- `GO:0001848` complement binding MODIFY to `GO:0001851` complement component C3b binding (the
  partner is C3b; Mg2+-dependent, and the affinity difference of the fB 32Q variant is what makes
  it protective in AMD).
- All 12 Reactome `GO:0005886` plasma membrane rows MODIFY to `GO:0009986` cell surface: factor B
  is secreted and has no membrane anchor, and reaches a surface only through covalently deposited
  C3b. Reactome's own R-HSA-173754 wording ("bound to cell surfaces") supports the refinement. This
  is a lateral correction; `GO:0009986` is not a descendant of `GO:0005886`.
- The four bare `GO:0005515` rows REMOVE under the protein-binding policy (partners C3 and two
  CFHR4 isoforms).
- `GO:0006956` complement activation TOO_GENERAL against the accepted alternative-pathway child.
  `GO:0006508` proteolysis is kept (ACCEPT): it is what the Bb protease does and no descendant of
  proteolysis is asserted here, since the complement-activation terms sit under immune system
  process, not under proteolysis.
- The two vesicle-proteome rows (`GO:0070062` extracellular exosome, `GO:0072562` blood
  microparticle) MARK_AS_OVER_ANNOTATED: an abundant secreted plasma protein in a vesicle
  preparation, with no vesicle-specific assay.
- `GO:0009617` response to bacterium (IBA) KEEP_AS_NON_CORE; not overruled.
- No source defects were recorded. The PMID:28533443 row (factor B-CFHR4 isoform 3) is not
  described in that paper's cached abstract, but the full text was not read and UniProt records the
  interaction independently, so no wrong-reference claim is made.

## Ontology gap (not a knowledge gap)

GO has `GO:0005601` classical-complement-pathway C3/C5 convertase complex but no equivalent term for
the alternative-pathway C3bBb / C3bBbC3b convertase, so `core_functions.in_complex` was left unset
rather than filled with the classical-pathway term. Worth a GO term request.
