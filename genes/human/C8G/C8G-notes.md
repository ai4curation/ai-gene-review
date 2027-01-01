# C8G notes

C8 gamma is the one subunit of the six whose contribution is not required. Reconstitution
against Gram-negative bacteria shows it enhances killing without being needed for it
[source: PMID:12413696 "(4) C8 gamma enhances, but is not required for C8 bactericidal activity."],
and the same was already known for haemolysis
[source: PMID:12413696 "These studies also determined that C8 gamma is not required for expression of MAC hemolytic activity."].
Structurally it is real and well placed: one copy sits on the interior of the rim
[source: PMID:26841837 "The globular density for C8γ on the interior of the rim demonstrates that one C8 heterotrimer is present and confirms the orientation of the disulfide-linked C8α CDC/MACPF."],
wedged between C5b8 and the C9 ring, where it braces the barrel
[source: PMID:30552328 "Together with C8γ, wedged between C5b8 and C9, this scaffold provides a structural support that maintains the curvature of an otherwise unsupported tall and flexible giant β-barrel pore."].

This review therefore accepts complex membership and complement activation as core for
C8G, but keeps its pore-channel contribution and its role in killing as non-core, and
proposes no defense response to bacterium row for it. Why the gene is conserved is
recorded as a knowledge gap: C8 gamma is a lipocalin with an intact ligand-binding
calyx and no known physiological ligand.

## Sources used

- UniProt flat file and the human GOA rows seeded by `just fetch-gene` (December 2026).
- Cached publications fetched with `just fetch-gene-pmids`; the structural and
  reconstitution papers (PMID:22832194, PMID:26841837, PMID:26841934, PMID:27052168,
  PMID:30111885, PMID:30552328, PMID:30643019, PMID:31061395, PMID:32569291,
  PMID:34752492, PMID:36797260, PMID:39914456) are cached with full text; the older
  cDNA and purification papers are abstract-only.
- No provider deep research was run: no provider key is configured in this environment,
  so `just deep-research-*` could not be used. The literature below was read directly
  from the cached publications instead. This is a deliberate gap in the usual workflow,
  not a claim that provider research would add nothing.

## Shared decisions across the six terminal components

This review was done as one batch for C6, C7, C8A, C8B, C8G and C9, because the six
proteins share almost all of their annotation rows and most of their evidence.

- **Membrane attack complex membership, complement activation, the GZMK pathway, killing
  of cells of another organism and the target-cell membrane are accepted** on all six.
  They rest on cryo-EM and cryo-ET structures of the pore and on reconstitution of
  bacterial killing from purified components.
- **`GO:0022829` wide pore channel activity (contributes_to)** is accepted as the core
  molecular function. It is the term GO uses for this protein class, and the
  contributes_to qualifier is right because conductance belongs to the assembled
  hetero-oligomer. The term's definition names propanediol diffusion and gap junctions,
  which fits a giant beta-barrel lytic pore poorly; `genes/human/PRF1/PRF1-notes.md`
  records the same observation for perforin. No ontology change is requested here, to
  avoid duplicating that discussion.
- **Parent terms are marked `TOO_GENERAL`**: membrane (plasma membrane and other
  organism cell membrane are accepted), immune response and positive regulation of
  immune response (complement activation is a descendant of both), and cell killing on
  C9 (killing of cells of another organism is accepted).
- **`GO:0055085` transmembrane transport is marked over-annotated.** It is produced by
  the logical mapping from the channel-activity term, not by any transport study. Ions
  and water do cross the breached membrane, but the biological event is lysis.
- **Bare `GO:0005515` protein binding rows are removed** under the repository policy.
  All of them come from systematic interactome screens, and none of the cited work
  turns an interaction into an informative molecular function for these proteins.
- **Vesicle proteomics rows** (extracellular exosome, blood microparticle, extracellular
  vesicle) are kept as non-core: expected for abundant secreted plasma proteins.
- **No `NEW` row is proposed, and `GO:0042742` defense response to bacterium is recorded
  as a question instead.** The case for asserting it was good: these proteins do part of
  the work of the response, by assembling the pore that permeabilises both bacterial
  membranes, and the comparator query was first run against MBL2, which carries the term,
  to confirm it could return a positive before any absence was trusted (properdin, CFP,
  carries it too). It is not asserted because seven production GO-CAMs model this complex
  with `GO:0031640` killing of cells of another organism, which these reviews accept, so
  the absence reads as a curator convention for effector complexes rather than a gap.
  The question is recorded in `suggested_questions` on C6, C7, C8A, C8B and C9; C8G has
  no such entry, because its contribution to killing is kept as non-core.
- **IBA rows were not overruled**, so no `GENE-phylo.yaml` extract is cited.
  `just paint-losses human <GENE>` reports no IRD or IKR on any of these lineages.
  `just fetch-panther-release` was not completed in this environment (the 1.3 GB bundle
  exceeded the available time), so `just phylo` was not run; this is only a limitation
  for a future review that wants to dispute a node placement.
