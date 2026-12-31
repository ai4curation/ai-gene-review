# TNNC2 (human, P02585) review notes

## 2026-12-25 de novo review

### Inputs

- `just fetch-gene human TNNC2`: 17 GOA rows; UniProt entry version 210.
- Deep research: `falcon` and the `perplexity-lite` fallback are not available in this
  environment (deep-research-client reported "Available: asta, openscientist,
  claude_code"). `just deep-research-asta human TNNC2` ran and wrote
  `TNNC2-deep-research-asta.md`, but its 20 retrieved papers are network-pharmacology and
  database papers that say nothing about troponin C function. It is kept verbatim and is
  not used as support anywhere in the review.
- Own literature search (PubMed, 2026-12-25). Queries: `TNNC2 OR "fast skeletal troponin
  C"` (72 hits, all titles read), `TNNC2 variant myopathy`, `Tnnc2` with mouse / knock-in /
  knockout, `tnnc2 zebrafish`, tirasemtiv / reldesemtiv mechanism, skeletal troponin
  crystal and NMR structures, TnC extraction from skinned fibres, Potter and Gergely on
  the calcium and magnesium sites. Result: the functional literature on the human gene
  itself is two papers (PMID:33755597 and PMID:40560134) plus one human structure
  (PMID:33703886); the mechanism rests on rabbit and chicken fast skeletal TnC. No
  Tnnc2 knockout or knock-in mouse and no zebrafish tnnc2 mutant paper was found.
- Full text read: PMID:33755597 (publisher site; the cached copy is abstract-only because
  PMC withholds the XML), PMID:40560134, PMID:34502093, PMID:22344294. Abstract only:
  PMID:17194691, PMID:2373703, PMID:33703886, PMID:15784741, PMID:8519752, PMID:124731,
  PMID:4056736, PMID:3166492, PMID:978749.
- `just deep-research-claude-code human TNNC2` also ran and wrote
  `TNNC2-deep-research-claude-code.md`. It is a list of paper summaries with retrieval
  commentary. It pointed to Szczesna et al. 1996 (PMID:8626536), which I then read.
- GO-CAMs: `gocams/index.tsv` has no row for TNNC2 (UniProtKB:P02585) or any troponin
  subunit, so there is no GO-CAM to review.

### What the protein is

Fast skeletal troponin C is the calcium sensor of the thin filament in fast-twitch
skeletal muscle fibres.

- Troponin is TnC + TnI + TnT [source: PMID:15784741 "Structures of skeletal muscle troponin composed of TnC (the sensor), TnI (the regulator), and TnT (the link to the muscle thin filament) have been determined."].
- TnC is a thin-filament protein that triggers contraction when calcium is released
  [source: PMID:8519752 "Troponin C (TnC) is an 18 kDa (162-residue) thin-filament calcium-binding protein responsible for triggering muscle contraction upon the release of calcium from the sarcoplasmic reticulum."].
- Four divalent cation sites, in two classes [source: PMID:124731 "two high affinity Ca-2+ binding sites that also bind Mg-2+ competitively (Ca-2+-Mg-2+ sites); two sites with lower affinity for Ca-2+ that do not bind Mg-2+ (Ca-2+-specific sites)"]. Activation
  needs only the calcium-specific pair [source: PMID:124731 "full activation by Ca-2+ occurs only upon binding of Ca-2+ to the two Ca-2+-specific binding sites in Tn but does not require binding of Ca-2+ to the Ca-2+-Mg-2+ sites"]. In the sequence these are the
  N-lobe loops 28-39 and 64-75 (regulatory) and the C-lobe loops 104-115 and 140-151
  (structural); see `TNNC2-bioinformatics/RESULTS.md`.
- Site-directed test of the two classes in fibres [source: PMID:8626536 "the low affinity Ca2+ binding sites (I and II) in TnC are responsible for the Ca2+-dependent activation of skeletal muscle contraction"]; the C-lobe sites hold the protein in the filament
  [source: PMID:8626536 "site III appears to be the primary determinant for maintaining the structural stability of TnC in the thin filament"].
- Calcium opens a hydrophobic pocket in the N-lobe [source: PMID:8519752 "resulting in the opening of a hydrophobic pocket presumably to present itself to its target protein troponin I"], and the TnI switch helix binds there [source: PMID:15784741 "binds specifically, together with the TnI switch helix, in a hydrophobic pocket of TnC upon activation by Ca ions"]. The result is withdrawal of the TnI inhibitory segment from actin
  [source: PMID:15784741 "Ca ions are thought to regulate contraction by controlling the presentation to and withdrawal of the TnI inhibitory segment from the thin filament."].
- In fibres, removing TnC lowers force and calcium sensitivity and adding it back
  restores both [source: PMID:4056736 "Partial extraction of TnC resulted in reductions in tension during maximal Ca activation and in a shift of the relative tension-pCa (i.e., -log[Ca2+]) relationship to lower pCa's."].
- Expression: skeletal muscle only [source: PMID:3166492 "The fast skeletal muscle TnC gene appears to be expressed exclusively in skeletal muscle."]; slow skeletal and cardiac
  muscle use TNNC1 [source: PMID:3166492 "Only the slow TnC gene is expressed in human cardiac ventricle."].
- Human protein differs from rabbit at one position in the 1976 protein sequence
  [source: PMID:978749 "The only difference between rabbit skeletal muscle troponin C and the major component of human skeletal troponin C was found at position 112: Ala (rabbit), Pro (human)."], which is why transfer from the rabbit and chicken work is safe.

### Human genetics and the direct functional evidence on the human protein

- Dominant missense variants D34Y and M79I cause congenital myopathy 15 [source: PMID:33755597 "Patients present with a distinct, dominantly inherited congenital muscle disease."].
- Measured in patient fibres and by protein exchange [source: PMID:33755597 "This pathomechanism was further confirmed in experiments in which contractile dysfunction was evoked by replacing TnC in myofibers from healthy control subjects with recombinant, mutant TnC."] and [source: PMID:33755597 "the contractile dysfunction of myofibers from patients was repaired by replacing endogenous, mutant TnC with recombinant, wild-type TnC"].
- Full text of PMID:33755597 (read on the publisher site, not in the cache). In patient
  fast-twitch fibres the calcium concentration for half-maximal force rose by 2.59 uM
  (D34Y) and 1.35 uM (M79I) (Results text). The dismech partner session read Table 4,
  which is an image in the copy I had: 1.81 uM in controls, 4.40 uM for D34Y (2.4-fold)
  and 3.16 uM for M79I (1.75-fold); these agree with the differences in the text. The
  Discussion rounds them to "3-fold" and "2-fold", which overstates both. In control
  fibres reconstituted with recombinant protein the order reverses (80% more calcium for
  D34Y, 137% more for M79I), so the alleles should not be ranked by severity. Maximal
  force of fast-twitch fibres was normal, slow-twitch fibres were normal, there was no
  fibre atrophy, and electron microscopy and low-angle X-ray diffraction showed intact
  myofibrils and unchanged thin-filament reflections.
- Dominance differs by allele. Reconstituting patient fibres with a 50:50 mix of
  wild-type and mutant TnC gave about half of the full rescue for D34Y (dose-dependent)
  and no rescue for M79I (dominant-negative-like).
- The molecular explanation is from simulation, not measurement [source: PMID:33755597 "Molecular dynamics simulations suggested that the pathomechanisms by which the variants cause muscle disease include disruption of the binding sites for Ca2+ and for troponin I."].
  No calcium affinity or TnI binding measurement on the mutant proteins is reported.
  My structural placement (see `TNNC2-bioinformatics/RESULTS.md`): Asp34 gives its
  backbone carbonyl to the site I calcium and its side chain hydrogen-bonds Thr70 in the
  site II loop, so D34Y breaks the link between the two regulatory loops and does not
  delete a carboxylate ligand; Met79 lines the calcium-opened pocket and the tirasemtiv
  site and is not in direct contact with the TnI switch segment. An earlier draft of
  these notes called Asp34 "a calcium ligand" without saying which atom; the partner
  session corrected that and the structure confirms the correction.
- Recessive loss of function: one family, homozygous c.314+1G>C [source: PMID:40560134 "This variant induces a splicing defect that leads to a complete loss of the TNNC2 physiological transcript."], with selective involvement of fast fibres [source: PMID:40560134 "A muscle biopsy was performed and revealed atrophied type II fibers along with type I fibers hypertrophy on hematoxylin and eosin (HE) and ATPase staining."]. The parents
  are heterozygous and are not reported as affected, so loss of one copy is tolerated.
  The paper itself argues against haploinsufficiency from the normal maximal force. The
  dominant alleles act by incorporating a poorly responding sensor into the filament.
  Population data from the partner session's gnomAD v4 query (not re-run here): pLI
  0.0004, loss-of-function observed/expected 0.70 (0.46-1.09), c.314+1G>C seen once
  heterozygous, no homozygous loss-of-function genotype.
- Pharmacology: fast skeletal troponin activators act on this protein [source: PMID:22344294 "CK-2017357 slows the rate of calcium release from troponin C and sensitizes muscle to calcium"]; the human structure places the drug at the TnC-TnI interface [source: PMID:33703886 "tirasemtiv binds in a hydrophobic pocket between the regulatory domain of troponin C and the switch region of troponin I"].

### Decisions on the GOA rows

- `skeletal muscle contraction` (IBA, IDA, IMP) and `troponin complex` (IBA, IDA):
  accepted. The IBA rows come from PTN004599308, the duplication node that is the common
  ancestor of the TNNC1 and TNNC2 clades; TNNC2 is itself a seed for both.
- `regulation of muscle contraction` (IMP, TAS): accepted. The TAS cites the 1990 gene
  cloning paper; its abstract has no functional statement, but a TAS needs only an author
  statement and the claim is correct.
- The two IMP rows from PMID:33755597 are MODIFY to the fast-twitch descendants
  GO:0031443 and GO:0031446, because that paper typed the fibres; the IBA, IDA and TAS
  rows on the general terms stay accepted, since their own evidence does not resolve
  fibre type. `core_functions` uses the fast-twitch terms. (A first version kept all
  rows on the general terms to avoid the `inconsistent_review_actions` warning; PR review
  pointed out that ACCEPT beside MODIFY is not a declared contradiction and that MYH2
  already refines to GO:0031443, so the rows were changed. The warning is expected.)
- `striated muscle thin filament` (GO:0005865) is used as the location in
  `core_functions` but is not proposed as a NEW row: `troponin complex` is part_of it, so
  a row would only restate an ancestor of a term the gene carries. `just validate`
  reports the location as not reflected in `existing_annotations`; that warning is
  expected.
- `calcium ion binding` (IEA): accepted; the informative statement is the proposed
  `calcium ion sensor activity` (GO:0061891).
- `protein binding` with TNNI3 (two yeast two-hybrid rows): MODIFY to `troponin I
  binding`. TNNI3 is the cardiac isoform, so the pair is not the physiological one, but
  the interaction is the conserved TnC-TnI contact. With TBC1D1 (one two-hybrid row, one
  cell-map row): REMOVE under the protein-binding policy; nothing links the pair to a
  function.
- `cytosol` (four Reactome TAS rows): MARK_AS_OVER_ANNOTATED, as in the TNNT1, TNNT2 and
  TNNT3 reviews. Three of the four reactions are myosin cross-bridge steps in which
  troponin C is only a bystander on the filament.
- `actin binding` (contributes_to, IDA, PMID:17194691): MARK_AS_OVER_ANNOTATED. The paper
  reconstitutes thin filaments and measures ATPase and force; TnC makes no actin contact
  in the troponin structures. Full text not read (paywalled), so this is not a REMOVE.

### Comparator checks for the NEW row

- `calcium ion sensor activity` GO:0061891: QuickGO, human, term and descendants, returns
  77 rows; carriers include MICU1, MICU2 and MICU3 (IDA), EFHD2 (IDA), EFHB and EFHD1
  (IMP) and the synaptotagmins (IBA). These are EF-hand or C2 proteins whose calcium
  binding switches a partner, which is the role TnC has in troponin. TNNC1 does not carry
  it; it carries `calcium ion binding` and `troponin I binding` by IDA and
  `calcium-dependent protein binding` by IPI.
- `regulation of skeletal muscle contraction by calcium ion signaling` GO:0014722 was
  considered and rejected: its 12 annotations are DMPK, Rem1 and unc-89, which act on the
  calcium signal itself, and the term sits under calcium-mediated signalling.

### PANTHER

- The UniProt record cross-references PTHR23048 (subfamily SF57), and the PAINT rows are
  filed under `interpro/panther/PTHR23048/`. In the PANTHER 19.0 tree used by
  `just phylo`, P02585 is a leaf of PTHR23064 (TROPONIN), subfamily SF72. The node id
  PTN004599308 is the same in both.
- The TNNC1 clade node PTN002747085 carries `calcium ion binding`, `troponin I binding`
  and `calcium-dependent protein binding`; the node above it that also covers TNNC2
  (PTN004599308) carries only `troponin complex` and `skeletal muscle contraction`. So
  the TNNC2 clade gets no molecular-function IBA. See the family review.

### Open question (wet lab)

- What does complete absence of fast TnC do to the fast-fibre thin filament in humans:
  is TNNC1 incorporated in its place, and is the troponin complex stable without it? The
  recessive family shows type II atrophy, but protein-level data are missing.

### Co-review with the dismech session (2026-12-25)

- Agreed: core molecular functions (calcium ion sensor activity, troponin I binding),
  location (troponin complex on the thin filament), cytosol and actin binding as
  non-core, N-lobe regulatory against C-lobe structural, and the mechanism class
  (incorporated hypomorphic or poison sensor, not haploinsufficiency).
- Changed here after its review: the magnitudes, the per-allele dominance wording and
  the description of Asp34 above; `RESULTS.md` and the feature-map script now report the
  coordinating atom of every calcium ligand.
- Changed there after this review's feature map: Met79 is described as a pocket and
  drug-site residue, not as a direct TnI switch contact.
- `regulation of skeletal muscle contraction by modulation of calcium ion sensitivity
  of myofibril` (GO:0014723), which the disease entry uses for the disease state, is not
  proposed for the gene. Its definition is a process that changes the calcium binding
  affinity of the myofibril, and its only annotations are to protein kinase D1 (rat IMP,
  mouse and human by transfer), a kinase that modifies the filament. TnC is the binding
  site whose affinity is being modulated. Using the term for the disease state, where a
  variant changes that affinity, is reasonable.
- The fast-twitch refinement of the gene's IMP rows, first left out, was adopted after
  PR review; it matches the disease entry's tissue node.

### PR review round 2 (2026-12-25)

- The two fast-twitch MODIFY rows now quote the fibre typing: three sentences from the
  full text of PMID:33755597 as `supporting_text_fulltext` (the cache is abstract-only)
  and one from the cached review [source: PMID:34502093 "Improvement might occur because of the switch from predominantly fast-twitch (TNNC2-expressing) myofibers in muscles after birth to a 50/50 distribution of slow- and fast-twitch myofibers at older age."].
  PMID:3166492 is a tissue statement (skeletal muscle against heart), not a fibre-type
  statement, and is no longer cited for this.
- The description no longer names reldesemtiv, for which no paper is cited here. The
  activator site is at a subunit interface, not on isolated TnC [source: PMID:22344294 "suggesting the CK-2017357 binding site lies at an interface between two or more troponin subunits"].
- The two troponin I binding rows quote the UniProt INTERACTION lines that name TNNI3.
- Family review: the SF57 `clade_node_id` was dropped (nothing can check it), and the
  notes record the tooling gap that keeps the pruning request out of
  `proposed_action`. No tracking issue was opened from this session; that is left for a
  maintainer to decide.
