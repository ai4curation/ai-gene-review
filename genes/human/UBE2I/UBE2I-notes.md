# UBE2I / UBC9 (P63279) — curation notes

De-novo review, December 2026, of all 319 GOA rows. No deep-research provider was
available in this environment, so the literature was read by hand from the cached
`publications/` entries, the cached Reactome events, the UniProt record and PubMed.
Nothing in this folder is provider output.

## One activity, hundreds of substrates

UBE2I is the sole SUMO E2 in human cells. UniProt states the chemistry: "Accepts the
ubiquitin-like proteins SUMO1, SUMO2, SUMO3, SUMO4 and SUMO1P1/SUMO5 from the
UBLE1A-UBLE1B E1 complex and catalyzes their covalent attachment to other proteins with
the help of an E3 ligase such as RANBP2, CBX4 and ZNF451. Can catalyze the formation of
poly-SUMO chains." The thioester forms on Cys93 ("Glycyl thioester intermediate"),
transferred from UBA2 Cys173 [Reactome:R-HSA-2993780], and residues 100-101 are curated
as the substrate-binding site.

This shape — a single catalytic activity feeding a very large number of downstream
processes — governed most of the review. The catalytic rows and the nuclear rows are
accepted; the many process rows that record consequences of sumoylating one substrate
(transcriptional repression, nuclear import of a cargo, mitotic membrane reassembly,
cell migration) are kept as non-core rather than treated as separate functions, with the
reason given row by row.

## Decisions worth recording

- `GO:0019789` SUMO transferase activity (15 rows) is **kept, not marked too general**,
  even though `GO:0061656` SUMO conjugating enzyme activity is its child and is asserted
  on five rows. "SUMO transferase activity" names the modifier and the chemistry and is
  respectably specific; the repository's rule reserves `TOO_GENERAL` for terms that are
  imprecise on their own.
- `GO:0006511` ubiquitin-dependent protein catabolic process (TAS, PMID:8565643, PINC)
  is **removed**. That 1996 paper cloned the gene from homology — "a novel gene sharing
  significant homology with two yeast genes, UBC9 and hus5, which encode
  ubiquitin-conjugating enzyme 9 (UBC9)" — before SUMO was known, and UBE2I conjugates
  SUMO, not ubiquitin. Recorded as a `WRONG_TERM` source defect with `DELETE_ROW`. The
  companion row `GO:0036211` protein modification process (TAS, PMID:8798754) is true but
  an ancestor of protein sumoylation, so it is `TOO_GENERAL`.
- `GO:0051170` import into nucleus (IDA, PMID:17446168) is **kept as non-core with a
  qualifier defect**. UBC9 sumoylates cSHMT/SHMT1 and the modification "leads to
  RAN-dependent nuclear import of SHMT1" (UniProt), but the translocation is done by the
  RAN system: `acts_upstream_of_or_within` fits, `involved_in` does not. Recorded as a
  `SUSPECTED` `WRONG_QUALIFIER` with `requested_change: CHECK`, judged from the abstract.
- `GO:0030335` positive regulation of cell migration (IMP, PMID:20023705) is kept, not
  dismissed as a knockdown artefact: the paper is specifically about this effect and
  reports it as "sumoylation-independent", which makes it a real if unexplained claim.
- `GO:0003723` RNA binding (HDA, PMID:22658674) is marked over-annotated, as the same
  mRNA-interactome study was in the SUMO1 review.
- `GO:0005737` cytoplasm (3 rows) is `TOO_GENERAL`: the review asserts cytosol from the
  Reactome events, all the cytoplasm rows are `located_in`, and cytoplasm says little in
  a eukaryote.
- `GO:1990234` transferase complex is `TOO_GENERAL` beside `GO:0106068` SUMO ligase
  complex, which is accepted from UniProt's ZNF451-UBE2I-SUMO2 and RanBP2 complexes.
- The nuclear pore and nuclear envelope rows are kept as non-core: UniProt records that
  UBE2I "Forms a tight complex with RANGAP1 and RANBP2", and that complex both ligates
  SUMO at the pore [PMID:22194619] and disassembles Crm1 export complexes
  [source: PMID:27160050 "the RanBP2/RanGAP1*SUMO1/Ubc9 complex functions as an autonomous disassembly machine with a preference for the export receptor Crm1"], which is also why
  the `GO:0051168` nuclear export row is kept.
- Synapse rows (`GO:0050804`, `GO:0098685`, `GO:0098978`, `GO:0099523`, `GO:0099524`) are
  all IEA transfers from the rodent ortholog; kept as non-core, since nothing was shown
  for the human protein.

## The 104 protein-binding rows

Modified where the partner identity carries real information:

- SUMO1, SUMO2 and SUMO1P1/SUMO5 (15 rows) → `GO:0032183` SUMO binding. Besides the
  thioester, UBE2I binds SUMO non-covalently: UniProt curates `REGION 13..18
  "Interaction with SUMO1"`, and in the ZNF451 complex "one bound to the UBE2I active
  site and the other to another region of the same UBE2I molecule".
- UBA2 (4 rows) → `GO:0044388` small protein activating enzyme binding, the term the gene
  already carries for the E1 that charges it.

The remaining 85 rows are removed as uninformative bare binding. Most of those partners
are sumoylation substrates or E3 ligases; where that is established, UniProt's SUBUNIT
section and the substrates' own annotations record it, and a `GO:0005515` row on UBE2I
does not. Removal does not dispute any interaction.

## Phylogeny

`just phylo human UBE2I` wrote `UBE2I-phylo.yaml` (PTHR24067, subfamily PTHR24067:SF280).
All three IBA rows descend from `PTN000629675`, a Eukaryota speciation node, and in each
case UBE2I is itself one of the seeds, with the mouse ortholog at 100% identity over the
aligned columns. For the activity row the seeds sit in one branch whose common ancestor
is an Opisthokonta node that contains UBE2I. All three are accepted.

## Not done

GO-CAM model `68b0f0d000008340` lists UBE2I with `GO:0061656` (`gocams/index.tsv`); the
model itself was not reviewed here. UBE2I's many substrate-specific papers were not read
individually — the review relies on the UniProt curated function statement, the cached
abstracts of the rows' own references, and Reactome.
