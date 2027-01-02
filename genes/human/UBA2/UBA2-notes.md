# UBA2 / SAE2 (Q9UBT2) — curation notes

De-novo review, December 2026. No deep-research provider was available in this
environment, so the literature below was read by hand from the cached `publications/`
entries, the cached Reactome events and PubMed. Nothing in the gene folder is provider
output.

## The catalytic subunit

UBA2 and SAE1 form one enzyme in two chains, corresponding to the two halves of a
single-chain ubiquitin E1 (UniProt SUBUNIT). The reaction has two steps, and UBA2 holds
the machinery for both:

- Adenylation. UBA2 carries six mapped ATP-contacting segments (curated BINDING features
  with ECO:0000269|PubMed:15660128) and a structural zinc site; the structures were solved
  with Mg-ATP [PMID:15660128].
- Thioester transfer. The active site is UBA2 Cys173, recorded by UniProt as "Glycyl
  thioester intermediate". The structures of the reaction intermediates show the helix
  carrying it melting so that the cysteine reaches the adenylate: "the H6 helix that
  contains the active site cysteine (aa 172–178) melts in the closed conformation and the
  catalytic cysteine is now observed adjacent to the catalytic machinery of the
  adenylation pocket and the SUMO adenylate" [PMID:20164921]. Reactome states the same
  [source: Reactome:R-HSA-2990833 "The UBA2:SAE1 complex catalyzes the formation of a thioester bond between SUMO1 and cysteine-173 of UBA2"].
- Handoff to the E2. An interface on the UBA2 Cys domain binds UBE2I and brings the two
  catalytic cysteines together [source: PMID:17643372 "places the two catalytic Cys residues of the two enzymes in close proximity"], and mutating it impairs transfer [source: PMID:17643372 "Site-directed mutagenesis and enzymatic assays indicate that the interaction is fundamentally important for the transfer of SUMO from E1 to E2."].

## enables vs contributes_to (companion decision to the SAE1 review)

GOA uses `enables` on most UBA2 `GO:0019948` rows and `contributes_to` on the IDA from
PMID:10187858. Both are defensible for a two-chain enzyme, and this review treats neither
as a defect. The reviews are deliberately asymmetric:

- UBA2 keeps `enables`, because every catalytic element — Cys173, the ATP site, the zinc
  site — is on this chain.
- SAE1 keeps `contributes_to`, because it has no catalytic cysteine but supplies
  adenylation-site helices whose loss abolishes adenylation [PMID:20164921].

The qualifier plays no part in the review decisions themselves; it is discussed because
the two subunits were reviewed together and consistency was asked for.

## Specific binding terms kept in preference to bare binding

UBA2's 20 bare `GO:0005515` rows resolve into three partners, each of which already has
an informative term on the gene, so those rows were MODIFYed rather than removed:

- SAE1 (9 rows) → `GO:0044388` small protein activating enzyme binding plus `GO:0046982`
  protein heterodimerization activity.
- UBE2I (4 rows) → `GO:0044390` ubiquitin-like protein conjugating enzyme binding.
- SUMO1 (4 rows) → `GO:0032183` SUMO binding. Beyond the substrate in the adenylation
  site, UBA2 contacts SUMO1 through a C-terminal SUMO-interacting motif: "E1 amino acids
  607–640 of UBA2 were observed in contacts with SUMO1 via a C-terminal SIM motif (aa
  632–640; ELDDVIALD" [PMID:20164921].

Three rows were removed: the SUMO1P1 pseudogene product (not established as a SUMO-like
protein, so not promoted to SUMO binding), PARK7/DJ-1 (a known sumoylation substrate, but
the row shows binding only and the cached abstract is about DJ-1 and Daxx), and a MEOX2
two-hybrid hit.

## Other calls

- `GO:0033235` positive regulation of protein sumoylation → MODIFY to `GO:0016925`: the
  E1 performs the step. Note the converse is true at the regulatory level — sumoylation
  of UBA2 Lys236 inhibits its activity (UniProt PTM) — which makes UBA2 a target of
  regulation, not a regulator.
- `GO:0008641` (InterPro IPR035985) and `GO:0032446` (ARBA) are `TOO_GENERAL`: both are
  parents of terms the review asserts, and neither source can tell which Ubl is involved.
- Cytoplasm. Two rows, one IBA (is_active_in) and one UniProt mapping (located_in), both
  `KEEP_AS_NON_CORE`. UBA2 genuinely shuttles ("Shuttles between the cytoplasm and the
  nucleus, sumoylation is required either for nuclear translocation or nuclear
  retention"), so the claim is not false; but cytoplasm is uninformative in a eukaryote,
  both rows are propagated or automatic and so cannot be refined from their own evidence,
  and the nucleoplasm rows are `located_in`, which does not entail the IBA's
  `is_active_in` claim.

## Phylogeny

`just phylo human UBA2` wrote `UBA2-phylo.yaml` (PTHR10953, subfamily PTHR10953:SF5). The
sumoylation, activity and complex rows all descend from `PTN000102239`, a Eukaryota
speciation node with no duplication on the path to UBA2 and seeds that are one-to-one
orthologs, with UBA2 itself among the seeds for two of them; all accepted. The cytoplasm
row descends instead from the family root at LUCA, where 24 of the 27 seeds are
paralogous E1 enzymes — a second reason for keeping that row non-core.

## Disease

Heterozygous UBA2 variants cause ACCES syndrome (MIM:619959; aplasia cutis congenita,
ectrodactyly, skeletal and neurodevelopmental features) [UniProt DISEASE, citing
PMID:28110515 and PMID:34040189]. No GOA row encodes this and none is proposed: the
phenotype follows from reduced sumoylation capacity rather than from a distinct molecular
function.
