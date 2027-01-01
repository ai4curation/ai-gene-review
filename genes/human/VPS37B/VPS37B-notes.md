# VPS37B review notes

## Scope

VPS37B is reviewed in the PN ESCRT-I branch. PN entries without PMIDs were used as context only. The direct phagophore-closure evidence in this ESCRT-I neighborhood is VPS37A-specific; for VPS37B the supported core is ESCRT-I membership, endosomal MVB cargo sorting, and ESCRT-I membrane-remodeling context.

## Evidence synthesis

VPS37B is a VPS37-family ESCRT-I subunit. UniProt describes it as a "Component of the ESCRT-I complex" and says it is "Required for the sorting of endocytic ubiquitinated cargos into multivesicular bodies" [source: file:human/VPS37B/VPS37B-uniprot.txt "Component of the ESCRT-I complex"] [source: file:human/VPS37B/VPS37B-uniprot.txt "Required for the sorting of endocytic"]. UniProt also states that the ESCRT-I complex "consists of TSG101, VPS28, a VPS37 protein" and that VPS37B interacts with TSG101, VPS28, MVB12A, and MVB12B [source: file:human/VPS37B/VPS37B-uniprot.txt "which consists of TSG101, VPS28, a VPS37"] [source: file:human/VPS37B/VPS37B-uniprot.txt "Interacts with TSG101, VPS28, MVB12A and MVB12B"]. This supports accepting ESCRT-I complex and MVB sorting rows.

The core VPS37B experimental paper defines it as a human Vps37 ortholog in ESCRT-I. The abstract reports that "VPS37A and VPS37B bind TSG101", that "TSG101 and VPS28 co-immunoprecipitated with VPS37B-FLAG", that the proteins "comigrated together in soluble complexes of the correct size for human ESCRT-I", and that VPS37B becomes trapped on aberrant endosomal compartments in the presence of ATPase-defective VPS4A [source: PMID:15218037 "VPS37A and VPS37B bind TSG101"] [source: PMID:15218037 "TSG101 and VPS28 co-immunoprecipitated with VPS37B-FLAG"] [source: PMID:15218037 "complexes of the correct size for human ESCRT-I"] [source: PMID:15218037 "VPS37B became trapped on aberrant endosomal compartments"]. This supports endosome/endosome membrane localization and ESCRT-I complex membership. The same paper also supports viral budding, but that is a non-core host-pathogen context for this proteostasis review.

Structural ESCRT-I evidence supports VPS37B as part of the ESCRT-I headpiece. The human ESCRT-I structural paper describes the headpiece as "comprising TSG101-VPS28-VPS37B-MVB12A" and says ESCRT-I is "not merely a bridging adaptor" but forms assemblies that template membrane remodeling [source: PMID:32424346 "comprising TSG101-VPS28-VPS37B-MVB12A"] [source: PMID:32424346 "ESCRT-I is not merely a bridging adaptor"]. This supports accepting membrane fission as a complex-level ESCRT-I remodeling annotation, but it does not make VPS37B itself a directly tested autophagosome-closure factor.

The `macroautophagy` rows should be treated cautiously. PMID:20588296 says ESCRT-III-mediated neck cleavage is important for MVBs, viral budding, cytokinesis, and "probably, autophagy" [source: PMID:20588296 "viral budding, cytokinesis and, probably, autophagy"]. The direct mammalian phagophore-closure study identifies VPS37A as the VPS37 subunit required for phagophore closure and says VPS37A is "required for autophagosome completion but dispensable for ESCRT-I complex formation" [source: PMID:31519728 "the ESCRT-I subunit VPS37A as a critical component for phagophore closure"] [source: PMID:31519728 "required for autophagosome completion but dispensable for ESCRT-I complex formation"]. This argues against transferring the autophagosome assembly conclusion to VPS37B without additional evidence.

VPS37B and VPS37C have a secondary calcium-dependent ALIX/ALG-2 interaction context. PMID:23924735 reports that VPS37B and VPS37C interact with ALG-2 more strongly than TSG101 and that ALG-2 acts as a Ca2+-dependent adaptor bridging ALIX and ESCRT-I [source: PMID:23924735 "VPS37B and VPS37C appeared to interact with ALG-2"] [source: PMID:23924735 "Ca²⁺-dependent adaptor protein that bridges ALIX and ESCRT-I"]. This supports keeping calcium-dependent protein binding as non-core rather than making it the main molecular function.

Generic `protein binding` rows are over-annotated. The meaningful curation targets are ESCRT-I complex membership, MVB/endosomal sorting, and ESCRT-I membrane remodeling. Viral budding, viral release, positive regulation of viral budding, exosome, plasma membrane, cytoplasm, and midbody rows are supported contexts but should remain non-core for the proteostasis review.

## Falcon

Falcon deep research was started for VPS37B on 2026-06-02 but timed out after 600 seconds and did not produce a usable `VPS37B-deep-research-falcon.md` report. The review therefore relies on the local UniProt, GOA, cached-publication, and PN-context evidence summarized above.

## Re-review 2026-12-25 (PTHR13678 batch)

Re-reviewed every `existing_annotations` row against its own evidence, with the PANTHER
tree read from `VPS37B-phylo.yaml` (`just phylo human VPS37B`, PANTHER 19.0). VPS37B sits in
`PTHR13678:SF9`. Changes shared with the other three paralogs:

- **`GO:0006612` protein targeting to membrane (IBA) MODIFY -> REMOVE.** The previous
  replacements (`GO:0043162`, `GO:0036258`) are not descendants of `GO:0006612`, and
  neither follows from this row's own evidence. The IBD sits at the PTHR13678 root
  `PTN000342502` with a single seed, yeast VPS37/SRN2, whose own annotation is IMP from the
  ESCRT-I discovery paper [source: PMID:11511343 "that recognizes ubiquitinated MVB cargo and whose function is required"] -- an MVB cargo-sorting experiment, not delivery of a protein
  to a membrane. PAINT asserts `GO:0043162` at the same node from the same seed in the 2025
  snapshot. Recorded upstream as `TERM_SUPERSEDED` with a `REMOVE_IBD` request in
  `interpro/panther/PTHR13678/PTHR13678-review.yaml`.
- **`GO:0006623` protein targeting to vacuole (IBA) MODIFY -> ACCEPT.** Same problem with
  the replacements. The human-appropriate descendant would be `GO:0006622` protein
  targeting to lysosome, but a eukaryote-wide node stops at "vacuole" by construction, so
  the row's own evidence does not reach it. The term names a compartment, so it is not
  `TOO_GENERAL` either.
- **`GO:0036258` multivesicular body assembly ACCEPT -> MODIFY -> `GO:0032509`.** GO
  obsoleted `GO:0036258` on 2026-10-20 ("the term is not clearly defined and usage has been
  inconsistent") with `consider GO:0032509`. The GOA file still carries the live label, so
  neither offline obsolete-term signal fires; confirmed against QuickGO. Also removed from
  `core_functions.directly_involved_in`, where it was an author-supplied obsolete id, and
  from the `proposed_replacement_terms` lists that previously pointed at it.
- **`GO:0005515` protein binding MARK_AS_OVER_ANNOTATED -> REMOVE**, per the
  protein-binding policy (`protein_binding_policy.py`), which excludes
  MARK_AS_OVER_ANNOTATED for this term by name. The one row kept as `MODIFY` is the
  ALG-2 interaction, which has an informative replacement in `GO:0048306`.
- **`GO:0016236` macroautophagy stays MARK_AS_OVER_ANNOTATED**, now with the reasoning
  stated: the TAS rests on a 2010 review that names no VPS37 paralog and hedges
  ("probably, autophagy"), and the paralog that was shown to do the work is VPS37A, through
  a region dispensable for ESCRT-I assembly.

- **`GO:0005737` cytoplasm (IDA) KEEP_AS_NON_CORE -> TOO_GENERAL.** Per
  `projects/CYTOPLASM.md`, a eukaryotic cytoplasm row is `TOO_GENERAL` when the review
  asserts a location GO places under cytoplasm with a qualifier that entails the row's.
  PMID:15218037, the source of this row, also gives `located_in GO:0010008` endosome
  membrane by IDA, and endosome membrane is under cytoplasm, so the entailment holds. It is
  not `MODIFY`: nothing in the row's own evidence resolves the location to cytosol.
- **`GO:0090148` membrane fission stays ACCEPT.** VPS37B is the VPS37 paralog in the solved
  human ESCRT-I headpiece [source: PMID:32424346 "comprising TSG101-VPS28-VPS37B-MVB12A"], so this
  is paralog-specific structural evidence rather than the complex-level transfer it is for
  VPS37C and VPS37D, whose reviews mark it over-annotated. That paralog difference is real
  and is recorded in the family review's `term_assessments` as `UNRESOLVED`.

### Project framing (moved out of the YAML `description`)

VPS37B is reviewed in the PN ESCRT-I branch. The sentence saying that current evidence does
not support transferring the VPS37A phagophore-closure role to VPS37B was curation commentary
and has been removed from `description`, which now carries only project-independent
biology; the judgement itself lives in the `GO:0016236` row's `reason` and in the family
review. Viral budding, exosome and midbody rows remain supported but non-core.

### Sourcing the GO:0036258 obsoletion and its destination

Worth recording because three live services disagree. The obsoletion and the `consider`
target come from the QuickGO **`/complete`** endpoint
(`.../ontology/go/terms/GO:0036258/complete`), which returns `isObsolete: true`, the name
"obsolete multivesicular body assembly", `replacements: [{id: GO:0032509, type: consider}]`
and a history entry `2026-10-20 Added OBSOLETION "consider GO:0032509 (endosome transport
via multivesicular body sorting pathway)"`. QuickGO's **default** term endpoint omits both
`replacements` and `history`, so querying it returns no advice and looks like the advice
does not exist. OLS4 and `current.geneontology.org/ontology/go-basic.obo` still report the
term as live with no marker, because both serve `releases/2026-07-26`, which predates the
obsoletion. A reviewer checking OLS will therefore get the opposite answer; cite QuickGO
`/complete`.

Destination: `GO:0032509`, not its descendant `GO:0043328`. `GO:0036258` claimed that the
ESCRT machinery forms the multivesicular body — a statement about the compartment — not
that a ubiquitinated protein cargo is routed for catabolism. Repointing to `GO:0043328`
would add a claim the row never made and would duplicate the ComplexPortal row the gene
already carries from the same reference. That `GO:0032509` is an ancestor of that existing
`GO:0043328` row is not an objection: the ancestor-or-descendant rejection in CLAUDE.md
governs proposing a `NEW` term, whereas a `MODIFY` says where an existing row belongs, and
this corpus already repoints obsolete rows onto terms the gene accepts on its own row
(ATG9 to `GO:0061908` and LPXC1 to `GO:0009245` are worked examples). Whether `GO:0043328`
is preferable anyway is left as a `suggested_questions` entry.

#### Citable record: the QuickGO `/complete` response

Pasted verbatim so the claim is checkable without network access, since every offline signal
in this checkout (`cache/go/terms.csv`, `cache/ontologies/go.tsv`, and the gene's own
`-goa.tsv`) still reports the term as live. Retrieved
`GET https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0036258/complete`
at **2026-12-26T01:43:03Z**; fields other than those below omitted:

```json
{
  "id": "GO:0036258",
  "name": "obsolete multivesicular body assembly",
  "isObsolete": true,
  "comment": "The reason for obsoletion is that the term is not clearly defined and usage has been inconsistent.",
  "replacements": [
    {
      "id": "GO:0032509",
      "type": "consider"
    }
  ],
  "history_OBSOLETION": [
    {
      "timestamp": "2026-10-20",
      "action": "Added",
      "category": "OBSOLETION",
      "text": "consider GO:0032509 (endosome transport via multivesicular body sorting pathway)"
    }
  ]
}
```

Independently re-run by the coordinating session, which obtained the same `replacements`
entry and the same 2026-10-20 OBSOLETION history line.


**Corrected count.** An earlier revision of this note said "127 of 137 such rows", which was
wrong twice: the scan had been truncated to the first 40 GOA files, and 127 was that
sample's row total rather than its MODIFY count. Recounted over the whole corpus, the
population is every review row whose **GOA-sourced** label begins `obsolete ` -- that is,
rows where the obsoletion was visible to the review's author -- which is 723 rows on 448
distinct (gene, term) pairs across 392 gene folders (367 distinct gene symbols; symbols
recur across organisms, so the folder count is the larger one). Of those: MODIFY 576 (79.7%, every one
carrying a replacement term), MARK_AS_OVER_ANNOTATED 53, REMOVE 52, ACCEPT 23,
KEEP_AS_NON_CORE 8, UNDECIDED 8, TOO_GENERAL 3. So repointing is the dominant practice but
not the only one, and the conclusion the count supports is the narrow one: a MODIFY onto a
term the gene already carries is normal for an obsolete row, not a defect. Counting review
labels instead of GOA labels gives a different and less relevant population, because it
also picks up `proposed_replacement_terms` labels and rows whose GOA label is current.
