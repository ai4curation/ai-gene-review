# VPS37C review notes

## Scope

VPS37C is reviewed in the PN ESCRT-I branch. PN entries without PMIDs were used as context only. The direct phagophore-closure evidence in this ESCRT-I neighborhood is VPS37A-specific; for VPS37C the supported core is ESCRT-I membership, endosomal MVB cargo sorting, late-endosome/endosome-membrane localization, and secondary ESCRT-I viral budding context.

## Evidence synthesis

VPS37C is a VPS37-family ESCRT-I subunit. UniProt describes it as a "Component of the ESCRT-I complex" and says it is "Required for the sorting of endocytic ubiquitinated cargos into multivesicular bodies" [source: file:human/VPS37C/VPS37C-uniprot.txt "Component of the ESCRT-I complex"] [source: file:human/VPS37C/VPS37C-uniprot.txt "Required for the sorting of endocytic"]. UniProt also states that human ESCRT-I "consists of TSG101, VPS28, a VPS37 protein" and that VPS37C interacts with TSG101, VPS28, MVB12A, MVB12B, HGS, STAM2, and CEP55 [source: file:human/VPS37C/VPS37C-uniprot.txt "which consists of TSG101, VPS28, a VPS37"] [source: file:human/VPS37C/VPS37C-uniprot.txt "Interacts with TSG101, VPS28, MVB12A and MVB12B"] [source: file:human/VPS37C/VPS37C-uniprot.txt "Interacts with HGS and STAM2"]. These support ESCRT-I complex and endosomal MVB sorting annotations.

The main VPS37C paper identifies it as a functional mammalian ESCRT-I component. Its abstract reports that VPS37C is a Tsg101-binding protein, that "VPS37C can form a ternary complex with Tsg101 and VPS28", that it binds Hrs, and that it is recruited to aberrant endosomes induced by Tsg101, Hrs, or dominant-negative VPS4 [source: PMID:15509564 "VPS37C can form a ternary complex with Tsg101 and VPS28"] [source: PMID:15509564 "binds to another class E VPS factor, namely Hrs"] [source: PMID:15509564 "VPS37C is recruited to aberrant endosomes"]. The same paper shows a direct viral budding context: VPS37C is recruited to the plasma membrane with HIV-1 Gag, Gag-VPS37C fusion bypasses the PTAP requirement, and engineered ESCRT-I-dependent virus budding is inhibited by VPS37C depletion [source: PMID:15509564 "VPS37C is recruited to the plasma membrane"] [source: PMID:15509564 "direct fusion of VPS37C to HIV-1 Gag"] [source: PMID:15509564 "inhibited by VPS37C depletion"]. Viral budding should be kept as a supported non-core context for this proteostasis review.

Human ESCRT-I composition papers support the shared complex architecture, but some should not be over-read as VPS37C-specific MVB evidence. PMID:18005716 says human ESCRT-I plays roles in HIV budding and endosomal sorting and that all ESCRT-I complexes contain TSG101, VPS28, and VPS37 [source: PMID:18005716 "plays essential roles in HIV budding and endosomal protein sorting"] [source: PMID:18005716 "TSG101, VPS28, and VPS37"]. By contrast, the UBAP1 endosome-specific ESCRT-I paper says the UBAP1 complex "also contains VPS37A but not VPS37C" [source: PMID:21757351 "contains VPS37A but not VPS37C"]. Therefore PMID:21757351 is not used as direct support for VPS37C's core endosome-specific UBAP1 pathway, although the ESCRT-I complex term itself is supported by other references.

Structural ESCRT-I evidence supports the general mechanism but is not VPS37C-specific. PMID:32424346 determined the structure of a human ESCRT-I headpiece "comprising TSG101-VPS28-VPS37B-MVB12A" and found that ESCRT-I forms helical filaments with a scaffolding/mechanical role in reverse-topology scission [source: PMID:32424346 "comprising TSG101-VPS28-VPS37B-MVB12A"] [source: PMID:32424346 "ESCRT-I is not merely a bridging adaptor"]. This supports the general ESCRT-I mechanism, but for VPS37C it should not be treated as direct evidence for autophagosome closure or a VPS37C-specific membrane-fission assay.

The `macroautophagy` rows should be treated cautiously. PMID:20588296 says ESCRT-III-mediated neck cleavage is crucial for MVBs, viral budding, cytokinesis, and "probably, autophagy", and explicitly notes that whether ESCRTs directly close autophagic necks remained unresolved [source: PMID:20588296 "viral budding, cytokinesis and, probably, autophagy"] [source: PMID:20588296 "direct neck closure reaction in autophagy"]. The direct mammalian phagophore-closure paper identifies VPS37A, not VPS37C, as the VPS37-family ESCRT-I subunit needed for phagophore closure [source: PMID:31519728 "identify the ESCRT-I subunit VPS37A as a critical component"] [source: PMID:31519728 "required for autophagosome completion"]. This argues against transferring an autophagosome assembly or macroautophagy core annotation to VPS37C without additional gene-specific evidence.

VPS37C has a secondary calcium-dependent ALIX/ALG-2 interaction context. PMID:23924735 reports that VPS37B and VPS37C interact with ALG-2 more strongly than TSG101 and that ALG-2 bridges ALIX and ESCRT-I [source: PMID:23924735 "VPS37B and VPS37C appeared to interact with ALG-2"] [source: PMID:23924735 "adaptor protein that bridges ALIX and ESCRT-I"]. This supports keeping calcium-dependent protein binding as non-core rather than using generic `protein binding` as a molecular function.

Generic `protein binding` rows are over-annotated. The meaningful curation targets are ESCRT-I complex membership, MVB/endosomal sorting, late-endosome/endosome-membrane localization, and supported secondary ESCRT-I interaction contexts. Extracellular exosome and nucleoplasm rows come from high-throughput localization/proteomics and should remain non-core.

## Falcon

Falcon deep research was started for VPS37C on 2026-06-02 but timed out after 600 seconds and did not produce a usable `VPS37C-deep-research-falcon.md` report. The review therefore relies on the local UniProt, GOA, cached-publication, Reactome, and PN-context evidence summarized above.

## Re-review 2026-12-25 (PTHR13678 batch)

Re-reviewed every `existing_annotations` row against its own evidence, with the PANTHER
tree read from `VPS37C-phylo.yaml` (`just phylo human VPS37C`, PANTHER 19.0). VPS37C sits in
`PTHR13678:SF8`. Changes shared with the other three paralogs:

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
  MARK_AS_OVER_ANNOTATED but lose their `proposed_replacement_terms`.** The previous
  revision offered `GO:0000813` (a cellular-component term) and the now-obsolete
  `GO:0036258` as replacements for process claims, which is incoherent; a term judged
  over-annotated does not take a replacement.
- **PMID:21757351 reference review.** The abstract states that the UBAP1 complex "contains
  VPS37A but not VPS37C", so the `GO:0000813` IPI row this reference carries on VPS37C
  rests on the paper's general statement that mammalian ESCRT-I comprises VPS37A-D, not on
  membership of the endosome-specific complex. Recorded in `reference_review.review_notes`
  rather than as a `source_defects` entry: the full text was not read and could report
  co-purification of VPS37C in non-UBAP1 ESCRT-I, so the claim would be a query at most.

### Project framing (moved out of the YAML `description`)

VPS37C is reviewed in the PN ESCRT-I branch. The sentence saying that current evidence does
not support transferring the VPS37A phagophore-closure role to VPS37C was curation commentary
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
