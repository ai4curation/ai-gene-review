# VPS37A review notes

## Scope

VPS37A is reviewed in the PN autophagophore sealing branch as an ESCRT-I component. PN entries without PMIDs were used as context only. Unlike VPS28, VPS37A has direct mammalian phagophore-closure evidence: the VPS37A PUEV-containing isoform recruits ESCRT machinery to phagophores and is required for autophagosome completion.

## Evidence synthesis

VPS37A is a core ESCRT-I subunit. UniProt describes it as a "Component of the ESCRT-I complex" and says it is "Required for the sorting of endocytic ubiquitinated cargos into multivesicular bodies" [source: file:human/VPS37A/VPS37A-uniprot.txt "Component of the ESCRT-I complex"] [source: file:human/VPS37A/VPS37A-uniprot.txt "Required for the sorting of endocytic ubiquitinated cargos into multivesicular bodies"]. UniProt also states that ESCRT-I consists of "TSG101, VPS28, a VPS37 protein" and that VPS37A interacts with TSG101, VPS28, and HGS [source: file:human/VPS37A/VPS37A-uniprot.txt "which consists of TSG101, VPS28, a VPS37"] [source: file:human/VPS37A/VPS37A-uniprot.txt "Interacts with TSG101, VPS28 and HGS"]. These lines support ESCRT-I complex membership and MVB/endosomal cargo-sorting annotations.

The original HCRP1/hVps37A study supports the endosomal sorting role. Its abstract reports that HCRP1/hVps37A "interacts with Tsg101, hVps28, and their upstream regulator Hrs", "cofractionates with Tsg101 and hVps28", "colocalizes with hVps28 on LAMP1-positive endosomes", and that HCRP1 depletion "retards epidermal growth factor (EGF) receptor degradation" [source: PMID:15240819 "interacts with Tsg101, hVps28, and their upstream regulator Hrs"] [source: PMID:15240819 "cofractionates with Tsg101 and hVps28"] [source: PMID:15240819 "colocalizes with hVps28 on LAMP1-positive endosomes"] [source: PMID:15240819 "retards epidermal growth factor (EGF) receptor degradation"]. The same abstract concludes that HCRP1 is "a subunit of mammalian ESCRT-I" and that its function is "essential for lysosomal sorting of EGF receptors" [source: PMID:15240819 "a subunit of mammalian ESCRT-I"] [source: PMID:15240819 "essential for lysosomal sorting of EGF receptors"].

The PN-specific autophagy term should be autophagosome assembly/phagophore closure rather than broad macroautophagy. The phagophore closure paper identifies "the ESCRT-I subunit VPS37A as a critical component for phagophore closure", shows that VPS37A localizes on the phagophore through its N-terminal PUEV domain, and says this domain is "required for autophagosome completion but dispensable for ESCRT-I complex formation" [source: PMID:31519728 "the ESCRT-I subunit VPS37A as a critical component for phagophore closure"] [source: PMID:31519728 "VPS37A localizes on the phagophore"] [source: PMID:31519728 "required for autophagosome completion but dispensable for ESCRT-I complex formation"]. It also reports that loss of VPS37A abrogates phagophore recruitment of VPS28 and CHMP2A and that VPS37A coordinates ESCRT machinery for phagophore closure [source: PMID:31519728 "loss of VPS37A abrogates the phagophore recruitment"] [source: PMID:31519728 "VPS37A coordinates the recruitment of a unique set of ESCRT machinery components for phagophore closure"].

Protein binding rows should not be accepted as informative molecular functions. They should be marked over-annotated in favor of ESCRT-I complex membership, MVB sorting, and autophagosome assembly. Viral budding rows are supported ESCRT contexts but are non-core for the proteostasis review. Nuclear/nucleoplasm rows are supported in UniProt as localization observations but should be non-core relative to ESCRT-I endosomal and phagophore functions.

## Falcon

Falcon deep research was started for VPS37A on 2026-06-02 but timed out after 600 seconds and did not produce a usable report. The review therefore relies on UniProt, cached primary literature, and PN context rather than Falcon output.

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: the prior wording described VPS37A's phagophore-closure role as PN-relevant.

## Re-review 2026-12-25 (PTHR13678 batch)

Re-reviewed every `existing_annotations` row against its own evidence, with the PANTHER
tree read from `VPS37A-phylo.yaml` (`just phylo human VPS37A`, PANTHER 19.0). Changes:

- **`GO:0006612` protein targeting to membrane (IBA) MODIFY -> REMOVE.** The previous
  revision modified it to `GO:0000045` autophagosome assembly, which is neither a
  descendant of `GO:0006612` nor supported by this row's own evidence. The IBD sits at the
  PTHR13678 root `PTN000342502` with a single seed, yeast VPS37/SRN2, whose own annotation
  is IMP from the ESCRT-I discovery paper [source: PMID:11511343 "that recognizes ubiquitinated MVB cargo and whose function is required"] -- an MVB cargo-sorting experiment, not
  delivery of a protein to a membrane. PAINT asserts `GO:0043162` at the same node from the
  same seed in the 2025 snapshot. Recorded upstream as `TERM_SUPERSEDED` with a
  `REMOVE_IBD` request in `interpro/panther/PTHR13678/PTHR13678-review.yaml`.
- **`GO:0006623` protein targeting to vacuole (IBA) MODIFY -> ACCEPT.** The previous
  replacements (`GO:0043162`, `GO:0043328`) are not descendants of `GO:0006623`. The
  human-appropriate descendant would be `GO:0006622` protein targeting to lysosome, but a
  eukaryote-wide node stops at "vacuole" by construction, so the row's own evidence does
  not reach it. The term names a compartment, so it is not `TOO_GENERAL` either.
- **`GO:0036258` multivesicular body assembly ACCEPT -> MODIFY -> `GO:0032509`.** GO
  obsoleted `GO:0036258` on 2026-10-20 ("the term is not clearly defined and usage has been
  inconsistent") with `consider GO:0032509`. The GOA file still carries the live label, so
  neither offline obsolete-term signal fires; confirmed against QuickGO. Also removed from
  `core_functions.directly_involved_in`, where it was an author-supplied obsolete id.
- **`GO:0016236` macroautophagy MODIFY -> ACCEPT.** Macroautophagy is true and core for
  VPS37A, but neither row's own evidence reaches `GO:0000045` (one is an ARBA rule, the
  other a 2010 review that says only "probably, autophagy"), and the precise claim already
  sits on its own IMP row.
- **`GO:0005515` protein binding MARK_AS_OVER_ANNOTATED -> REMOVE** on all five rows, per
  the protein-binding policy (`protein_binding_policy.py`), which excludes
  MARK_AS_OVER_ANNOTATED for this term by name. All five sources are high-throughput
  interaction screens with no molecular function to substitute.
- **Fixed the shared `supported_by` block on the nucleus and nucleoplasm rows.** Both
  previously cited quotations about HIV budding and autophagy, which say nothing about a
  nuclear location. They now cite the UniProt `CC SUBCELLULAR LOCATION` line that is the
  actual basis of the annotation.
- **Added a `NEW` `GO:0061908` phagophore row** (IDA, PMID:31519728). The paper images
  VPS37A on the phagophore and shows it accumulates there when closure is blocked; no
  existing cellular-component row on this gene is an ancestor or descendant of it.

### Project framing (moved out of the YAML `description`)

VPS37A is reviewed in the PN autophagophore sealing branch as an ESCRT-I component. The
`description` field now carries only project-independent biology, including SPG53, the
recessive spastic paraplegia caused by biallelic VPS37A loss of function, which the earlier
`description` omitted. Viral budding and the nuclear/nucleoplasmic pools are supported but
non-core for this review; generic protein binding is not retained at all.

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
