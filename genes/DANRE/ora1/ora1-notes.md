# ora1 (zebrafish) — review journal

Gene: `ora1`, olfactory receptor class A-like protein 1 (ORA1; older names V1r2, Vlr2), UniProt A0A0R4IM31,
ZFIN:ZDB-GENE-050510-2, PANTHER family PTHR24062 (VOMERONASAL TYPE-1 RECEPTOR).

## How the source files were made

- `ora1-uniprot.txt` (EBI dbfetch) and `ora1-goa.tsv` (QuickGO through the repo's code) were fetched before this
  session and were not edited. The stub `ora1-ai-review.yaml` carried all eleven GOA rows; every row is reviewed and
  no row was added.
- Papers were cached with `pubs.py`: PMID:30833327, 36045218, 26842458, 32523992, 12436115, 26236183, 18096815,
  22355687, 39936981, 26818853, 21937988, 18562612, 12214233, 25797832, 37263784, 42339998, 22908939, 25073926,
  38092113, 33433690, 40826961. PMID:24831010, 17440615, 15809442 and 17717047 were already cached.
  Abstract-only in the cache: 12436115 (title only), 18096815, 12214233, 25797832, 33433690, 38092113, 40826961.
- `data.pantherdb.org`, `rest.uniprot.org` and `zfin.org` are unreachable from this environment, so `just phylo`
  and `just phylo-family` could not be run: there is no `ora1-phylo.yaml` and no `PTHR24062-tree-nodes.yaml` or
  PAINT slice. Everything said about PTN009078586 comes from the QuickGO rows in
  a table made from QuickGO in the session and not committed: `ora1-PTN009078586-members.tsv` (seeds, date, receiving proteins) and from per-protein
  QuickGO queries for family members.
- Other family members' records were read with EBI dbfetch; their PANTHER family assignment was confirmed through the
  InterPro API (`entry/panther/protein/uniprot/<acc>`).

## What the seed paper actually shows (PMID:24831010, full text cached)

Behrens et al. expressed ORA1 and ORA2 in HEK 293T cells stably carrying the promiscuous G protein chimera
Galpha16gust44 and read activation as a calcium rise.

- Surface expression: [source: PMID:24831010 "a large fraction of the expressed protein appears to be localized at the level of the plasma membrane as seen by the superposition of the receptor signals with those of the cell surface label"].
  ORA2 was expressed as well but was activated by nothing tested.
- Pheromones tested did not work: [source: PMID:24831010 "None of the pheromones tested, among them those known to activate some zebrafish glomeruli"] — i.e. the known fish steroid and prostaglandin pheromones are not ORA1 ligands.
- The amino-acid screen gave a single hit: [source: PMID:24831010 "Only one amino acid, tyrosine, mimicked the response elicited by the mixture of amino acids"], and this was then retracted in the same section:
  [source: PMID:24831010 "This excludes l -tyrosine as ligand and suggests a contaminant as the active compound."]
  The active compound was purified from the aged reagent (5.2% of the peak area) and identified by LC-TOF/MS and NMR
  as 4-hydroxyphenylacetic acid.
- Agonist: [source: PMID:24831010 "4-hydroxyphenylacetic acid is a high potency agonist for the receptor ORA1"], EC50
  1.9 ± 0.3 microM, threshold ~0.1 microM; 11 of 55 compounds tested were partial agonists.
- Structure-activity: [source: PMID:24831010 "the negative charge of the carboxyl group is required at a particular distance from the ring for efficient binding and in particular signal transduction"], and
  [source: PMID:24831010 "Decreasing the distance of the carboxyl group from the ring abolishes the activity completely (4-hydroxybenzoic acid)"], while [source: PMID:24831010 "the exact shape and size of the para- substituent is not important"].
- Behaviour: [source: PMID:24831010 "We report that oviposition frequency increased severalfold after addition of 100"]
  microM 4-hydroxyphenylacetic acid, and [source: PMID:24831010 "This increase was blocked after closing the nostrils of the female with tissue glue"]. No attraction or aversion was seen.
- The pheromone claim is explicitly a hypothesis: [source: PMID:24831010 "We hypothesize that 4-hydroxyphenylacetic acid might function as a pheromone for reproductive behavior in zebrafish."],
  [source: PMID:24831010 "Further experiments will be required to firmly demonstrate this link and to rule out (or establish) the presence of other olfactory receptors for 4-hydroxyphenylacetic acid."],
  [source: PMID:24831010 "Although we cannot exclude that 4-hydroxyphenylacetic acid may be mimicking a so far unknown endogenous steroid or prostaglandin, several known steroid and prostaglandin pheromones"] could not activate ORA1.
  The compound is not zebrafish-specific: [source: PMID:24831010 "4-Hydroxyphenylacetic acid is produced in species as diverse as humans, insects, fungi, and bacteria"]. (It has since been proposed as a sex-pheromone component of an
  invasive snail, PMID:40826961 — a reminder that it is a general biogenic acid.)
- Open mechanism: [source: PMID:24831010 "Currently, both the olfactory sensory neuron type, in which ora1 is expressed, and its signal transduction mechanism are not known."]

PMID:26842458 is a commentary by the same senior author and repeats the "putative" wording.

## Later work on ORA/V1R ligands

- Bile acids (PMID:30833327, full text): [source: PMID:30833327 "All the six zebrafish ORAs turned out to respond to both norlithocholic acid (NLCA) and LCA with different potency"];
  [source: PMID:30833327 "The six receptors responded specifically to lithocholic acid (LCA) and closely related C 24 5β-bile acids/salts."] NLCA is the most potent ligand of ORA1-ORA4. Docking plus mutagenesis identify an acid anchor:
  [source: PMID:30833327 "R 2.57 is likely the conserved acid anchor in ORA1–ORA4"]. In vivo,
  [source: PMID:30833327 "LCA attracted zebrafish as strongly as food in behavioral tests"], and the authors call these
  compounds [source: PMID:30833327 "Bile acids/salts are putative fish semiochemicals or pheromones sensed by the olfactory system with high specificity."] Bile acid binding (GO:0032052) sits under GO:0033293, which the gene already carries, so it is not proposed as a NEW row.
- Mouse: V1rj2/V1rj3 are cognate receptors for sulfated estrogens [source: PMID:26236183 "The ectopic expression of vomeronasal receptors in their native environment enables us to identify V1rj2 and V1rj3 receptors as the cognate receptors for sulfated estrogens (SEs)."]; deletion of a 16-gene V1r cluster impairs pheromone responses
  [source: PMID:12214233 "chemosensory deficit support a role of V1r receptors as pheromone receptors."]. But the receptor
  repertoire is dominated by heterospecific detection: [source: PMID:21937988 "The detection of kairomones thus emerges as a major function of the VNO"], [source: PMID:21937988 "Nearly half of the V1Rs (27 out of 56) exhibit generalized activation by multiple cues"], and some identified steroid ligands are not even emitted:
  [source: PMID:21937988 "although these two receptors were not activated by female bedding, indicating that these steroids are not secreted under normal conditions"]. Five mouse V1Rs are enriched in bile-acid-sensitive vomeronasal
  neurons [source: PMID:32523992 "FLICCR-seq analysis revealed five specific V1R family receptors enriched in BA-sensitive VSNs."], which may mean the acid preference is old.
- Human: all five VN1Rs are functional in HeLa/Olf cells and answer ordinary volatiles
  [source: PMID:18096815 "differentially to 19 of 140 odorants in a combinatorial way. C9-C10 aliphatic"] alcohols or
  aldehydes, through Galphaolf [source: PMID:18096815 "mouse V1rb2, all human vomeronasal type-1 receptors activated cAMP signaling via"], and the authors conclude [source: PMID:18096815 "that their major functional characteristics are similar to those of odorant"] receptors. VN1R1 binds myrtenal [source: PMID:22355687 "Microscale thermophoresis showed that hVN1R1 bound its known ligand myrtenal"] and Hedione (PMID:25797832), a synthetic jasmonate.

## Expression and family context

[source: PMID:15809442 "In zebrafish, this V1r gene is expressed in chemosensory neurons of the olfactory rosette with a punctate distribution, strongly suggesting a role in chemodetection."]; [source: PMID:17440615 "V1r1 and V1r2 transcripts were consistently observed in this tissue"]; [source: PMID:36045218 "ORA1 shows the most basal distribution, and is ancestral to all mammalian V1Rs"] and [source: PMID:36045218 "Thus ORA1 conceivably might be expressed in microvillous neurons."]. The family is six canonical ora genes in teleosts [source: PMID:26818853 "We confirm the presence of six canonical ora genes in all newly analyzed species."], in three pairs [source: PMID:17717047 "The six ora genes subdivide into three pairs"]. In mandarin fish, ORA1 is confined to the olfactory epithelium [source: PMID:39936981 "ORA1 and ORA3 were highly expressed exclusively in the olfactory epithelium"].

Note for anyone extending this: only ora1 and ora2 of the zebrafish ORA receptors are in PTHR24062. UniProt places
ora3.1 and ora4 in PTHR11394, ora5 in PTHR24230 and ora6 in PTHR24229, so the "all six ORAs" bile-acid result touches
this family through ORA1/ORA2 only.

## Seed and node

**PTN009078586, GO:0005550 pheromone binding, sole seed ZFIN:ZDB-GENE-050510-2 (ora1), 20250408, 704 proteins in
16 species.** The members file confirms the sole-seed claim, and confirms that the same node carries GO:0005886
plasma membrane with two seeds (ora1 and ora2).

Verdict: the seed row is real but mis-termed, and the term should sit at no node of this family.

- Right gene, right assay: ORA1 was deorphanized and does bind a small odorant. Wrong term: GO:0005550 requires a
  substance "secreted and released by an organism and detected by a second organism of the same or a closely related
  species". The paper does not show that; it hypothesises it, says the link to ORA1 is undemonstrated, notes the
  compound may be mimicking an unknown endogenous signal, and reports that the known fish pheromones do not activate
  ORA1. The oviposition assay shows olfaction-dependent behaviour of whole fish, not that ORA1 mediates it.
- The spread makes it worse rather than better. Among the 704 receivers are the human VN1R1-VN1R5, whose only known
  agonists are aliphatic volatiles and plant/synthetic odorants, the human pseudogene product VN1R17P, 211 mouse and
  52 rat V1Rs of which the mapped majority answer heterospecific predator cues, and the fish ORA receptors whose other
  ligand class, bile acids, behaves as a food-like attractant. Pheromone ligands are established for individual
  rodent receptors (V1rb2, V1rj2, V1rj3) scattered within the radiation — a per-receptor property, not an ancestral
  one.
- Both ora1 rows for this term are therefore MODIFY to the parent, GO:0005549 odorant binding, which is safe
  family-wide; at the node the proposed PAINT action is REMOVE_IBD on the pheromone-binding row, and odorant
  binding is the assertion the evidence can support there (a PTHR24062 family review is drafted but not in the
  repository yet). The gene is itself the seed, which is expected for an IBA and is not
  treated as circular.
- The same question reaches the gene twice more as GO:0016503 pheromone receptor activity: once by InterPro2GO from
  IPR004072, once by a 2007 ZFIN ISS from mouse Q8R296 (Vmn1r237, then V1rf3). The ISS donor has no experimental
  annotation of its own — every GO row on Q8R296 is an ISS from PMID:11802169, a genome survey — and V1rf3 was later
  deorphanized as a sulfated-estrogen receptor whose ligands are not normally secreted. Both rows are MODIFY to
  GO:0038022 G protein-coupled olfactory receptor activity.
- GO:0005886 at the same node is sound: two IDA seeds, and every member is a multi-pass plasma-membrane GPCR.

**L-tyrosine binding (GO:0072545, IDA, PMID:24831010, ZFIN, 2014-12-23)** is the clearest defect found: the cited
paper excludes L-tyrosine as a ligand. REMOVE, with a `WRONG_TERM` / `DELETE_ROW` source defect at CONFIRMED
confidence (the retraction is one sentence of the Results, and the real agonist was purified and structurally
identified). UniProt mirrors the row as a `DR GO` line and would need the same fix.

## What could not be checked

- The PANTHER tree: node taxon, event, leaf count, seed position, PAINT losses, and whether PTN009078586 is the
  family root. Nothing in the verdicts depends on it — the argument is about the term, not the placement — but the
  node assessment is recorded with `review_status: IN_PROGRESS` and no `paint_snapshot`.
- PANTHER subfamily assignment for any member: `PTHR24062-entries.csv` has empty subfamily columns and UniProt's
  PANTHER cross-references for these proteins carry no `:SF` suffix, so no subfamily accession or per-clade
  scope is asserted.
- ZFIN's own annotation pages (zfin.org unreachable), so the curator's note on the L-tyrosine row could not be read.
- V1rj2 and the V1rc/V1rh receptors of PMID:21937988 could not be mapped to UniProt accessions from the old V1r
  nomenclature; V1rb2 = Vmn1r49 (Q9WUF1), V1rj3 = Vmn1r85 (Q2TBB9) and V1rf3 = Vmn1r237 (Q8R296) were resolved
  through QuickGO synonyms.
- PMID:12436115 (Boschat et al., V1rb2/2-heptanone) is title-only in the cache, so the 2-heptanone statement is taken
  from the review sentence in PMID:18096815 rather than from the primary paper.

## Second review, 2026-12-27

An independent agent reviewed the files. Changes: the NEW bile acid binding row was dropped as redundant under GO:0033293; the 2007 paper's
V1r1 is ora2 and V1r2 is ora1, so the quote was replaced with one that covers both.
