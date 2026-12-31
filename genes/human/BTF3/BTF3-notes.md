# BTF3 notes

- 2026-04-20: True human BTF3 for this review is UniProt `P20290`; UniProt
  `gene_exact:BTF3` queries also return `BTN3A3` and `BTN3A2` because `BTF3`
  is carried as a synonym on those entries, so accession pinning was required
  during fetch.

- BTF3/P20290 is the human NAC-beta subunit and the NAC heterodimer associates
  with ribosomes through BTF3. [source: file:human/BTF3/BTF3-uniprot.txt "Part of the nascent polypeptide-associated complex (NAC), which is a heterodimer of NACA and BTF3 (via NAC-A/B domains). NAC associates with ribosomes through the BTF3/NACB subunit."] [source: PMID:21203952 "Nascent polypeptide associated complex (NAC) and its two isolated subunits, αNAC and βNAC, play important roles in nascent peptide targeting."] (Crystal structures of NAC domains of human nascent polypeptide-associated complex (NAC) and its alphaNAC subunit)

- UniProt summarizes that, when associated with NACA, BTF3 prevents
  inappropriate targeting of non-secretory polypeptides to the ER. The cached
  abstract for PMID:10982809 supports assigning this process to BTF3 directly:
  both subunits contribute to preventing inappropriate interactions, and
  betaNAC alone binds ribosomes and is sufficient to prevent ribosome binding
  to the ER membrane. [source: file:human/BTF3/BTF3-uniprot.txt "When associated with NACA, prevents inappropriate targeting of non-secretory polypeptides to the endoplasmic reticulum (ER). Binds to nascent polypeptide chains as they emerge from the ribosome and blocks their interaction with the signal recognition particle (SRP), which normally targets nascent secretory peptides to the ER."] [source: PMID:10982809 "both subunits are in direct contact with nascent polypeptide chains on the ribosome and that both contribute to the prevention of inappropriate interactions. However, betaNAC alone directly binds to the ribosome and is sufficient to prevent ribosome binding to the endoplasmic reticulum membrane."] (The alpha and beta subunit of the nascent polypeptide-associated complex have distinct functions)

- UniProt also reports BTF3 in both cytoplasm and nucleus, while noting that
  the heterodimer with NACA is cytoplasmic. In PN framing, that supports
  keeping the NAC-linked cytoplasmic role as core and the nuclear/transcription
  role as contextual. [source: file:human/BTF3/BTF3-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm {ECO:0000269|PubMed:10982809}. Nucleus {ECO:0000269|PubMed:10982809}. Note=The heterodimer with NACA is cytoplasmic."]

- The large-scale RNA interactome and protein-interactome papers support
  association calls but do not, from the accessible text here, define a
  specific core molecular function beyond NAC-linked nascent-chain handling.
  [source: PMID:22658674 "We identify 860 proteins that qualify as RBPs by biochemical and statistical criteria"] (Insights into RNA biology from an atlas of mammalian mRNA-binding proteins) [source: PMID:22681889 "Application to a human embryonic kidney cell line identified close to 800 proteins"] (The mRNA-bound proteome and its global occupancy profile on protein-coding transcripts) (PMID:25416956 A proteome-scale map of the human interactome network.; PMID:33961781 Dual proteome-scale networks reveal cell-specific remodeling of the human interactome.)

- PMID:18433331 documents BTF3 interaction with HEPIS (Q86VG3), a SARS
  nsp10-binding repressor, which supports a context-specific physical
  association claim but not a core GO molecular function for human BTF3.
  [source: PMID:18433331 "we co-immunoprecipitated HEPIS with BTF3, a component of the RNA pol II initiation complex"] (Identification of a novel transcriptional repressor (HEPIS) that interacts with nsp-10 of SARS coronavirus)

- PMID:30242148 supports a contextual transcription-related interaction for BTF3
  rather than the PN core role. The paper links BTF3 to Connexin-43-tail and
  Pol II in an N-cadherin transcriptional mechanism that is separate from
  conserved NAC-mediated nascent-chain sorting. [source: PMID:30242148 "we identify its mechanism of action, showing that Cx43 regulation of N-cadherin is due to a direct interaction with the basic transcription factor 3 (BTF3)"] (Gap junction protein Connexin-43 is a direct transcriptional regulator of N-cadherin in vivo)

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: PN-supported core role was interpreted as cytoplasmic cotranslational nascent-peptide handling rather than a broad transcriptional regulator assignment.

## Re-review, 2026-12-25

Second pass over the whole review as part of the PANTHER PTHR10351 family re-review
(human BTF3, human BTF3L4, yeast EGD1, yeast BTT1).

- **Protein-binding rows.** The four `GO:0005515` IPI rows were
  `MARK_AS_OVER_ANNOTATED`; the project's protein-binding policy excludes that action for
  this term by name, because the problem is lack of functional information rather than a
  claim exceeding the evidence. All four are now `REMOVE`, with each reason stating
  explicitly that removal is a judgement on the term and that the interaction itself is
  not disputed and remains in IntAct. GOA carries four rows for three PMIDs
  (PMID:25416956 contributes TXLNA and TXLNB); the partners are now recorded per row in
  `supporting_entities`.

- **Cytoplasm.** Both `GO:0005737` rows were `ACCEPT`, which `projects/CYTOPLASM.md`
  forbids in a eukaryote. Both are now `TOO_GENERAL`: the review asserts `GO:0005829`
  cytosol with `located_in` (HPA IDA) and `GO:0005854` NAC membership, either of which
  entails them. Neither is `MODIFY`: the IEA row is a keyword mapping, and the IDA row's
  own evidence is a cytoplasm-versus-nucleus distinction rather than a high-speed
  supernatant or diffuse cytosolic staining.

- **IBA rows read from the tree.** `just phylo human BTF3` was run and
  `BTF3-phylo.yaml` committed. The `GO:0005854` IBD sits at the family root
  PTN000039173 (Eukaryota, 263 leaves) and BTF3 is itself one of five seeds; the other
  four are orthologs by the tree, their MRCA is two steps below the node, BTF3 is inside
  that clade, and `paint_losses_on_path` is empty. The `GO:0005829` IBD has a single
  seed, BTF3 itself. Both rows stay `ACCEPT`, with the tree reading now in `reason`
  rather than a donor-count argument.

- **UniProt FUNCTION source defect.** The record's FUNCTION block ends with
  "BTF3 is also a general transcription factor that can form a stable complex with RNA
  polymerase II. Required for the initiation of transcription." and carries one evidence
  tag for the whole block, `ECO:0000269|PubMed:10982809` — Beatrix et al. 2000, whose
  abstract is wholly about NAC subunit function and never mentions transcription or Pol
  II. The claim traces instead to Zheng et al. 1990 (PMID:2320128), which the record
  cites only under `RP NUCLEOTIDE SEQUENCE`, and to Kanno et al. 1992 (PMID:1386332),
  whose own title calls the protein a *putative* BTF3 transcription factor. Recorded as
  an `OUTDATED_STATEMENT` source defect on the UniProt reference with
  `requested_change: CHECK` and `confidence: PROBABLE` — probable rather than confirmed
  because only the abstract of Beatrix et al. was read.

- **Nucleus kept, not challenged.** PMID:30242148 (Cx43 tail binds BTF3 directly in an
  N-cadherin transcription mechanism) is the one modern result that puts BTF3 in a
  nuclear, transcription-linked process. It does not reinstate the 1990 basal-factor
  claim, but it is a real reason to keep both nucleus rows as `KEEP_AS_NON_CORE` rather
  than mark them over-annotated.

- **Ribosome binding.** The `NEW` `GO:0043022` row gains PMID:16316984 (Wegrzyn et al.
  2006), fetched for this re-review: "We identified a conserved RRK(X)nKK ribosome
  binding motif within the beta-subunit of NAC that is essential for the entire NAC
  complex to attach to ribosomes". Human BTF3 carries the cluster as `RRKKK` at 71-75
  (checked against the sequence in the companion bioinformatics analysis under
  `genes/human/BTF3L4/BTF3L4-bioinformatics/`). `core_functions` now also records
  `contributes_to_molecular_function: GO:0044183 protein folding chaperone`, the
  complex-level activity, alongside the subunit's own ribosome binding.

- **Description.** Rewritten to drop the project framing ("retains legacy
  transcription-factor literature", "best-supported core role"). The historical naming is
  kept as a factual statement about the protein, not as curation commentary.

- **RNA binding.** The two HDA rows stay `MARK_AS_OVER_ANNOTATED`. A protein tethered to
  translating ribosomes by a highly basic motif at the exit tunnel is exactly what
  poly(A)-capture recovers without contacting mRNA itself; no BTF3-specific target or
  binding site has been reported.

### Review response, 2026-12-26

The automated reviewer on PR #9817 raised the foldase/holdase question, which the first
pass of this re-review had not engaged with, and it was right.

`GO:0044183` protein folding chaperone had been put in
`core_functions.contributes_to_molecular_function` as the complex-level activity. But
`projects/UNFOLDED_PROTEIN_BINDING.md` reserves that term for foldases — "Actively assists
protein folding through iterative binding/release cycles", ATP yes, GroEL/ES and TRiC/CCT
as the examples — and NAC has no ATPase and no binding-and-release cycle. Everything this
review itself quotes is holdase language: betaNAC "in direct contact with nascent
polypeptide chains on the ribosome" and contributing to "the prevention of inappropriate
interactions", UniProt's "blocks their interaction with the signal recognition particle".
`GO:0140309` does not fit either: it was written for carrier-holdases and requires escort
to an acceptor or location, which NAC does not do.

So `contributes_to_molecular_function` is dropped, and a second `core_functions` entry
carries `proposed_molecular_function: holdase chaperone activity` with a matching
top-level `proposed_new_terms` entry, using the wording already shared by 22 other reviews
in the corpus (the pending NTR from go-ontology#30552) so the requests merge rather than
compete. Human BTF3 is the case the reviewer singled out, correctly: unlike EGD1 and BTT1
it has no `GO:0051082` row to repoint, so there was no annotation behind the
`GO:0044183` assertion at all. The proposed term says so.

Also fixed: the `TOO_GENERAL` reason on the `GO:0005737` IDA row asserted that the row's
evidence was "a whole-cell cytoplasm-versus-nucleus distinction rather than a high-speed
supernatant or diffuse cytosolic staining". The cached entry for PMID:10982809 is
abstract-only and says nothing about how the localisation was determined, so that was an
inferred assay detail of exactly the kind CLAUDE.md says not to assert. The reason now says
the assay cannot be read from what is cached. The verdict is unchanged, since
`projects/CYTOPLASM.md` leaves the row `TOO_GENERAL` either way.

`qualifier: enables` added to the `NEW GO:0043022` row, matching corpus convention for new
molecular-function rows.
