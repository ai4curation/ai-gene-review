# UBL4A (P11441) — curation notes

De-novo review, December 2026. No deep-research provider was available in this
environment (no API keys except OpenScientist, which is not suited to this task), so the
literature work below was done by hand from the cached `publications/` entries, PubMed
and PMC. Nothing here is provider output.

## What the protein is

157 residues: an N-terminal ubiquitin-like (UBL) domain (residues 1–76,
PROSITE-ProRule:PRU00214) and a C-terminal helical domain that UniProt records as
"Required and sufficient for interaction with BAG6" (residues 96–138,
ECO:0000269|PubMed:25535373, PubMed:25713138). Named GdX when first cloned as an
X-linked housekeeping gene whose product resembles ubiquitin [source: PMID:2829204 "Residues 1-74 of GdX show 43% identity to ubiquitin, a highly conserved 76 amino acid protein."]. It is the mammalian homolog of yeast Get5 [source: PMID:34887561 "bridging factors Get4, Ubl4a and Bag6"].

## Core: the SGTA-docking subunit of the BAG6 complex

- The heterotrimer. BAG6 affinity-purified from reticulocyte lysate brought down an
  ~18 kDa and a ~35 kDa protein identified as UBL4A and TRC35/GET4 [source: PMID:20676083 "Bat3 affinity purified from reticulocyte lysate co-purified with proteins of ~18 kD and 35 kD"]. Architecture: BAG6's C terminus has separate binding sites for GET4 and
  UBL4A [source: PMID:25535373 "both TRC35 and Ubl4A have distinct C-terminal binding sites on Bag6 defining a minimal Bag6 complex"]; the UBL4A C-terminal domain (TUGS) is tethered
  to the BAG6 "BAGS"/mock-BAG domain, solved crystallographically [PMID:25713138].
  Cryo-EM of the metazoan pre-targeting complex places the BAG6–UBL4A module as a
  platform projecting from GET4 on GET3 [source: PMID:34887561 "These interactions may position the platform to maximize Ubl4a accessibility for SGTA recruitment."].
- The UBL domain binds SGTA, not ubiquitin-binding domains. NMR and pulldowns show the
  UBL4A UBL binds the SGTA N-terminal domain directly and specifically, and is a
  "type IIb" UBL that does not bind CUE or UBA domains [source: PMID:23246001 "A representative of the type IIb class is found in Ubl4A, which does not bind either CUE or UBA domains."] [source: PMID:23246001 "These results suggest that SGTA interacts with the Bag6 complex in cells likely through Ubl4A."]. Independently restated as a direct, dynamic interaction
  [source: PMID:24424410 "the interaction of Bag6 with SGTA is facilitated by Ubl4A as the latter binds directly to SGTA in a highly dynamic manner"].
- Function in targeting. The three-protein complex "bridges the SGTA-TRC40 interaction
  via Ubl4A and TRC35, respectively" [PMID:28104892]. The purified minimal complex
  transfers a tail-anchored client from SGTA to TRC40 [PMID:25535373], and the UBL4A
  L43A mutation, which disrupts SGTA binding, reduces that transfer — UniProt records it
  as "L->A: Reduces tail-anchored proteins delivery." Depleting BAG6 (which co-depletes
  UBL4A) lowers TRC40 capture of Sec61beta and add-back restores it [PMID:20676083].

This is why the review's authored molecular function is `GO:0030674`
protein-macromolecule adaptor activity: UBL4A's own contribution is to hold SGTA against
the GET3/GET4 machine. No existing GOA row states any molecular function for UBL4A other
than chaperone binding and (wrongly, see below) ubiquitin-like transferase activity.

## Secondary roles kept as non-core

- ERAD / proteasomal triage. The gp78-associated BAG6–UBL4A–TRC35 complex keeps
  retrotranslocated polypeptides soluble en route to the proteasome [PMID:21636303,
  abstract only in cache]. UBL4A itself is ubiquitinated by gp78 on Lys48 and
  deubiquitinated by USP13; forcing ubiquitination (Ub-UBL4A fusion) slows degradation of
  the ERAD substrate TCRalpha [source: PMID:24424410 "Moreover, expression of Ub-Ubl4A also significantly reduced the rate of TCRα degradation"]. That is a regulatory input on the
  complex, and is the reason the review keeps an ERAD row and the membrane row (see
  next) rather than treating UBL4A as purely cytosolic.
- Membrane association is ER, and indirect. The UBL4A–BAG6 complex was purified from an
  ER-enriched membrane fraction, with the tether attributed to BAG6 binding gp78
  [source: PMID:23246001 "the association of Ubl4A with the membrane is mediated by Bag6 binding to gp78"]. UBL4A has no transmembrane segment, so the bare `GO:0016020` row was
  MODIFYed to ER membrane (the same replacement the BAG6 review uses for the row from
  this paper), not to a cytoplasmic-side term: this is a sub-pool recruited through a
  ligase, not stable tethering of the whole protein.
- Nuclear pool. UBL4A and GET4 move into the nucleus with BAG6 after DNA damage
  [source: PMID:23723067 "UBL4A and GET4 translocate to the nucleus upon DNA damage and appear to play redundant roles in cell killing, as depletion of either one has no effect but co-depletion leads to resistance."] (abstract only). Kept non-core.

## Two removals

`GO:0019787` ubiquitin-like protein transferase activity (TAS) and `GO:0036211` protein
modification process (TAS), both from PMID:2829204. That paper cloned GdX and reported
sequence similarity to ubiquitin; it proposes no enzymatic activity. UBL4A has no
catalytic domain, no free ubiquitin-like C-terminal glycine (the UBL domain is followed
by the BAG6-binding domain), and is explicitly described as having none of this activity
[source: PMID:27998771 "Ubiquitin-like protein Ubl4A is a small, multi-functional protein with no ubiquitination activity."]. These rows read "resembles ubiquitin" as "conjugates
ubiquitin-like proteins". Recorded as a MISCITED reference review on PMID:2829204.

## Claims examined and not annotated

A series of papers from one laboratory report that mouse Ubl4A binds the Arp2/3 complex
through its C terminus and promotes actin branching, with downstream effects on cell
migration, mitochondrial fusion under starvation, and starvation survival
[PMID:30146258; PMID:27998771; PMID:33211772]. The mapped Arp2/3-binding region (C
terminus, D122A abolishes binding) is the same region that is tethered to BAG6, and
UBL4A is unstable without BAG6 [PMID:25713138]. Because loss-of-UBL4A phenotypes in those
studies could equally reflect loss of the BAG6 complex, no actin or mitochondrial-fusion
annotation is proposed; the open question is recorded as a knowledge gap and a suggested
separation-of-function experiment. Likewise, GdX/UBL4A reports on STAT3 dephosphorylation
[PMID:24530303] and TRAF6 K63 ubiquitination in innate immunity [PMID:31451677] are
single-laboratory overexpression/knockdown studies with no GOA row; they are not
annotated here.

UBL4B, an autosomal retrogene of UBL4A, is dispensable for spermatogenesis, as is UBL4A
itself in the double knockout [PMID:34249105], so no reproductive-process annotation
follows from the family.

## Phylogeny

`just phylo human UBL4A` wrote `UBL4A-phylo.yaml` from the pinned PANTHER 19.0 release:
family PTHR46555, subfamily PTHR46555:SF1, 32 leaves. All four IBA rows (`GO:0006620`,
`GO:0051087`, `GO:0071816`, `GO:0071818`) descend from `PTN000839430`, a Eumetazoa
speciation node 13 steps above UBL4A with no duplication on the path, and UBL4A is itself
the single seed of each: the node rests on this gene's own experimental annotations, so the
IBA adds the claim that the function is inherited rather than human-specific. All four are
accepted. (An earlier draft of these notes said the tree could not be used because
PANTHER's API serves release 20; that was wrong — the message came from `just paint-losses`,
which did not check losses. PAINT losses on the lineage therefore remain unverified.)
