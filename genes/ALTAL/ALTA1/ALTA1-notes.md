# ALTA1 (Alt a 1, *Alternaria alternata*, P79085) — curation notes

Reviewed for the [ALLERGENS](../../../projects/ALLERGENS.md) cohort (issue 4033:
"continue the backlog by priority across other pollens, foods, molds and insects").
Alt a 1 is the first **mold** allergen taken from the UniProt KW-0020 worklist
(`projects/ALLERGENS/allergen_worklist.tsv`), and it is the textbook case the
project exists to document: the dominant allergen of the most clinically important
outdoor mold, intensively used in component-resolved diagnosis and recombinant
immunotherapy, whose **native function in the fungus is unknown**.

`just deep-research ALTAL ALTA1 --provider perplexity` was attempted and failed in
this environment (`Provider 'perplexity' not available. Available: claude_code`),
so there is no `-deep-research-*.md` file; this hand-written notes file carries the
literature synthesis instead, as CLAUDE.md directs.

## What the protein is

- 157 aa precursor with an 18-residue signal peptide; mature chain 19–157
  [source: file:ALTAL/ALTA1/ALTA1-uniprot.txt "SIGNAL 1..18"].
- Disulfide-linked homodimer. The 1.9 Å crystal structure (PDB 3V0R) shows an
  **eleven-stranded β-barrel** forming a "butterfly-like" dimer across a single
  interchain disulfide (Cys30–Cys30'), with a 1345 Å² interface
  [source: PMID:22664167 "Alt a 1 is a unique β-barrel comprising 11 β-strands and forms a ... butterfly-like ... dimer linked by a single disulfide bond with a large (1345 Å(2)) dimer interface."].
- The fold has **no equivalent in the PDB** and the sequence family is restricted to
  Dothideomycetes and Sordariomycetes (Pezizomycotina)
  [source: PMID:22664167 "Bioinformatics analyses suggest that the structure is found exclusively in fungi."] [source: PMID:22664167 "Results obtained from the exhaustive sequence database searches contained only 123 fungal proteins from the Dothideomycetes (where Alternaria alternata belongs) and from the Sordariomycetes classes"].
  Consistent with that, UniProt assigns no PANTHER family and `just fetch-gene`
  found none, so there is no `-phylo.yaml` for this gene and no IBA rows to read.
- InterPro IPR032382 / Pfam PF16541 (AltA1) / PROSITE PS51895 (AA1) are the only
  family signatures, and they are the family **itself**, not a transferable
  functional assignment.

## Why the function is a genuine gap, not an uncurated one

Two independent structural groups state the gap explicitly, which is the kind of
evidence `projects/FUNCTION_KNOWLEDGE_GAPS.md` asks for:

- [source: PMID:22664167 "Alt a 1 has a unique, dimeric β-barrel structure that appears to define a new protein family with unknown function found exclusively in fungi."]
- [source: PMID:23715812 "Despite the elucidation of its structure, its biological function remains unknown."]

Importantly, the structure paper ran the obvious computational function searches and
they came back empty, which rules out the cheap explanations:

- [source: PMID:22664167 "A search for three-dimensional functional fragments with PROFUNC 56 did not show any functional relatedness to enzyme active sites, ligand-binding sites, or DNA-binding templates."]
- The barrel is **not** a lipocalin-style carrier: [source: PMID:22664167 "The center of the barrel was filled by side chains of hydrophobic residues and there was no inner cavity."] and [source: PMID:22664167 "the Alt a 1 crystal structure does not have a binding cavity characteristic of lipocalins, streptavidin and other proteins with a β-barrel fold."]. The small molecules seen in the crystal came from the
  crystallisation cocktail: [source: PMID:22664167 "small molecular compounds, which were present in the crystal structure of Alt a 1, originated from the crystallization solution and it is unlikely that their binding is physiological"].

So "transporter of small ligands" is an explicitly flagged *speculation*
[source: PMID:23715812 "Although its biological function is still unknown, it has been hypothesized to be a transporter of small molecules due to its structure and/or to be important for spore germination."], and should not be annotated. No GO molecular
function or biological process row exists for this protein, and that absence is
correct rather than a curation backlog.

## The one functional claim in the literature: inhibition of plant PR-5

Gómez-Casado et al. 2014 inoculated *Alternaria* spores onto kiwifruit, found
`ALTA1` upregulated and the protein in the pulp co-localising with kiwi PR-5
(thaumatin-like protein, UniProtKB:P81370), and showed interaction plus enzyme
inhibition:

- [source: PMID:24642375 "Pull-down assays demonstrated experimentally that the two proteins interact in such a way that Alt a 1 inhibits the enzymatic activity of PR5."]
- UniProt records this as the entry's only FUNCTION line, and hedges it:
  [source: file:ALTAL/ALTA1/ALTA1-uniprot.txt "May bind and inhibit the beta-glucanase activity of host plant thaumatin-like proteins."]

This is the evidence behind the GOA `GO:0005515` IPI row (IntAct, with
UniProtKB:P81370). Bare protein binding carries no functional information, and the
repo policy for such a row is MODIFY when the cited paper supports a more
informative MF. It does: the same paper reports inhibition of the partner's
catalytic activity, so the row is modified to **GO:0004857 enzyme inhibitor
activity**.

GO has no term for inhibition of a β-1,3-glucanase (the only glucanase-inhibitor
term is `GO:0140594` xyloglucan-specific endo-β-1,4-glucanase inhibitor activity,
a different enzyme), so `GO:0004857` is as deep as the ontology allows. The missing
child is recorded in `proposed_new_terms`.

What is *not* proposed, deliberately: `GO:0140590` effector-mediated suppression of
host defense response. The comparator check is positive — fungal secreted effectors
that neutralise host defence components do carry these terms (ECP6 on `GO:0140423`,
Mg3LysM on `GO:0052034`, PINE1 and NECHADRAFT_40822 on `GO:0140590` itself, checked
via the QuickGO annotation API with `goUsage=descendants`) — so the convention
exists and would admit Alt a 1. The reason to hold back is evidentiary, not
conventional: the paper demonstrates binding and in-vitro inhibition of the host
enzyme, not that the host defence response is suppressed, and reports no virulence
or infection assay for *ALTA1* itself. UniProt's own curator hedged with "May".
One abstract-only cross-kingdom study is not enough to assert the process; it is
recorded as a knowledge gap with the experiment that would settle it.

## The annotation defect: these are conidia, not ascospores

GOA carries two IDA rows for **`GO:0005619` ascospore wall**, from PMID:22078468 and
PMID:24642375. That term is defined as the wall of a *meiotic* spore —
"The specialized cell wall of the ascospore (spore), which is the product of meiotic
division" — and it carries the exact synonym *fungal-type spore wall*, which is very
likely how it was picked.

*Alternaria alternata* has no observed teleomorph; it is known in nature only in its
asexual state, and its airborne spores are **conidia** (mitospores). The two papers
behind these rows examined exactly those spores:

- "Predominant localization of the major Alternaria allergen Alt a 1 in the cell wall of airborne spores." (PMID:22078468) (the paper's title, which is the only
  cached text — it is a one-page Letter and no full text is available)
- [source: PMID:24642375 "We found that spores of Alternaria inoculated on the outer surface of kiwifruits did not develop hyphae."] — inoculum conidia.

GO has the right sibling term: **`GO:0097515` asexual spore wall** ("A specialized
envelope lying outside the cell membrane of a spore derived from an asexual
process"), a child of `GO:0031160` spore wall alongside `GO:0097514` sexual spore
wall. The two `GO:0005619` rows are therefore MODIFY → `GO:0097515` and carry a
`WRONG_TERM` source defect against UniProt. Confidence is PROBABLE rather than
CONFIRMED: the argument rests on the term definition plus the mycology of the
species, and the Twaroch Letter's full text was not read — but no plausible content
of that one-page Letter would make these ascospores.

The same reading refines the two EXP `GO:0031160` spore wall rows, whose own
evidence is these conidial preparations, to `GO:0097515`. The IEA `GO:0031160` row
is derived from the UniProt subcellular-location keyword SL-0254 "Spore wall", which
cannot resolve sexual from asexual by construction, so it stays as it is.

## Allergen context (triage layer only — never a GO annotation)

- IgE to Alt a 1 in the large majority of *Alternaria*-sensitised patients:
  [source: PMID:8957113 "IgE antibodies to this protein are present in the sera of >90% of A. alternata-sensitive individuals."]; [source: PMID:22664167 "The major allergen produced by Alternaria alternata, Alt a 1, elicits IgE antibody responses in ~80% of Alternaria-allergic patients."]
- It is the material basis of recombinant diagnostics and immunotherapy
  [source: PMID:22640235 "Our results show that Y. lipolytica is able to produce a recombinant Alt a 1 which is immunochemically equivalent to the natural counterpart and could be used for immunotherapy and diagnostics."] — this is the
  "intervention pressure" axis, and it is high while function uncertainty is maximal,
  which is exactly the project's highest-priority quadrant.
- Four linear IgE epitopes map to the barrel surface
  [source: PMID:22664167 "Two of these epitopes, which showed consistent reactivity with sera of Alternaria-allergic individuals, were associated with the K41-P50 and Y54-K63 peptides."]. None of this is GO-annotatable; it is recorded here as triage
  context.

## Follow-ups owned by other PRs

- `projects/ALLERGENS.md` counts, `projects/ALLERGENS/allergen_index.tsv` and
  `iedb_epitopes.tsv` are shared project files; per CLAUDE.md ("Parallel PRs: avoid
  shared files") they are updated in a separate status PR after this review merges,
  not here.
- The `GO:0005619` → `GO:0097515` correction is exported for UniProt by
  `just export-source-defects`; worth checking whether other Dothideomycete /
  Sordariomycete conidial-wall proteins carry the same mis-selection, since the
  "fungal-type spore wall" synonym makes it a systematic trap rather than a one-off.
