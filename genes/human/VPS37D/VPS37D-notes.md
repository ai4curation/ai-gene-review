# VPS37D review notes

## Scope

VPS37D is reviewed in the PN ESCRT-I branch. PN entries without PMIDs were used as context only. The direct phagophore-closure evidence in this ESCRT-I neighborhood is VPS37A-specific, and the ESCRT-I structural/autophagy paper used a VPS37B-containing headpiece. For VPS37D, the supported core is ESCRT-I membership, endosomal MVB cargo sorting, and late-endosome/endosome-membrane localization.

## Evidence synthesis

VPS37D is a VPS37-family ESCRT-I subunit, but it has less direct functional literature than VPS37A, VPS37B, and VPS37C. UniProt describes it as a "Component of the ESCRT-I complex" and says it is "Required for the sorting of endocytic ubiquitinated cargos into multivesicular bodies" [source: file:human/VPS37D/VPS37D-uniprot.txt "Component of the ESCRT-I complex"] [source: file:human/VPS37D/VPS37D-uniprot.txt "Required for the sorting of endocytic"]. UniProt also states that ESCRT-I "consists of TSG101, VPS28, a VPS37 protein" and that VPS37D interacts with TSG101 and MVB12A [source: file:human/VPS37D/VPS37D-uniprot.txt "which consists of TSG101, VPS28, a VPS37"] [source: file:human/VPS37D/VPS37D-uniprot.txt "Interacts with TSG101 and MVB12A"]. These support ESCRT-I complex membership and MVB sorting, but the review should not overstate VPS37D-specific experimental testing.

The original human ESCRT-I paper identified a family of human VPS37 proteins, including VPS37D, by sequence similarity to yeast Vps37p, but the detailed functional experiments were on VPS37B [source: PMID:15218037 "proteins (VPS37A-D) that share weak but significant sequence similarity"] [source: PMID:15218037 "Detailed studies produced four lines of evidence that human VPS37B is a Vps37p ortholog"]. Thus PMID:15218037 supports VPS37D family membership but is not direct VPS37D functional evidence.

Shared ESCRT-I composition papers support the complex architecture. PMID:18005716 says human ESCRT-I plays roles in HIV budding and endosomal protein sorting and that all ESCRT-I complexes contain TSG101, VPS28, and VPS37 [source: PMID:18005716 "plays essential roles in HIV budding and endosomal protein sorting"] [source: PMID:18005716 "TSG101, VPS28, and VPS37"]. PMID:22405001 says UBAP1 coassembles in a stable complex with Vps23/TSG101, VPS28, and VPS37 [source: PMID:22405001 "complex with Vps23/TSG101, VPS28, and VPS37"]. These support a VPS37D ESCRT-I complex annotation when combined with UniProt/ComplexPortal, but they do not provide VPS37D-specific autophagy or membrane-scission assays.

Structural ESCRT-I evidence should not be over-transferred to VPS37D. PMID:32424346 determined a human ESCRT-I headpiece "comprising TSG101-VPS28-VPS37B-MVB12A" and found that ESCRT-I has a scaffolding/mechanical role in reverse-topology scission [source: PMID:32424346 "comprising TSG101-VPS28-VPS37B-MVB12A"] [source: PMID:32424346 "ESCRT-I is not merely a bridging adaptor"]. This supports the general ESCRT-I mechanism, but for VPS37D it should not be treated as direct support for `membrane fission` or autophagosome closure.

The `macroautophagy` row should be treated cautiously. PMID:20588296 says ESCRT-III-mediated neck cleavage is crucial for MVBs, viral budding, cytokinesis, and "probably, autophagy", and notes that direct ESCRT neck closure in autophagy remained unresolved [source: PMID:20588296 "viral budding, cytokinesis and, probably, autophagy"] [source: PMID:20588296 "direct neck closure reaction in autophagy"]. The direct mammalian phagophore-closure paper identifies VPS37A, not VPS37D, as the ESCRT-I subunit needed for phagophore closure [source: PMID:31519728 "identify the ESCRT-I subunit VPS37A as a critical component"] [source: PMID:31519728 "required for autophagosome completion"]. This argues against transferring an autophagosome assembly or macroautophagy core annotation to VPS37D.

The generic `protein binding` row comes from a broad interactome annotation and is not informative for VPS37D function. Extracellular exosome and viral budding rows are supported as ESCRT-I contexts but should remain non-core for this proteostasis review.

## Falcon

Falcon deep research was started for VPS37D on 2026-06-02 but timed out after 600 seconds and did not produce a usable `VPS37D-deep-research-falcon.md` report. The review therefore relies on the local UniProt, GOA, cached-publication, Reactome, and PN-context evidence summarized above.

## Re-review 2026-12-25 (PTHR13678 batch)

Re-reviewed every `existing_annotations` row against its own evidence, with the PANTHER
tree read from `VPS37D-phylo.yaml` (`just phylo human VPS37D`, PANTHER 19.0). VPS37D sits in
`PTHR13678:SF12`. Changes shared with the other three paralogs:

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

- **`GO:0090148` membrane fission and `GO:0016236` macroautophagy keep
  MARK_AS_OVER_ANNOTATED but lose their `proposed_replacement_terms`** (a
  cellular-component term and the now-obsolete `GO:0036258` cannot replace a process claim).
- **Added a `knowledge_gaps` entry.** VPS37D's ESCRT-I membership is established, but no
  cargo, partner outside the core subunits, compartment, tissue restriction or
  loss-of-function phenotype has been reported for it, so what a VPS37D-containing ESCRT-I
  complex does is genuinely unknown rather than merely uncurated. The gap is `BIOLOGY`,
  `BP_DARK`, and pairs with a new interactome-and-compartment experiment; the provenance
  quotes the UBAP1 paper's own hypothesis that the paralogs "could generate several ESCRT-I
  complexes, each targeted to a different compartment". This is deliberately not a
  `CURATION` gap: no amount of reading closes it.

### Project framing (moved out of the YAML `description`)

VPS37D is reviewed in the PN ESCRT-I branch. The sentence saying that current evidence does
not support transferring the VPS37A phagophore-closure role to VPS37D was curation commentary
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
