# MAT1A (Q00266) review notes

Note: falcon deep research was OUT OF CREDITS (HTTP 402) at review time, so there is no
`-deep-research-falcon.md`. This review is grounded in the UniProt record
(`MAT1A-uniprot.txt`), the seeded GOA (`MAT1A-goa.tsv`), and cached `publications/PMID_*.md`.

## Gene identity
- UniProtKB Q00266, METK1_HUMAN, "S-adenosylmethionine synthase isoform type-1" / AdoMet
  synthase 1 / Methionine adenosyltransferase 1 / MAT-I/III.
- HGNC:6903, GeneID 4143, chromosome 10. EC 2.5.1.6.
- 395 aa. Belongs to the AdoMet synthase (MAT) family.

## Core function
- Catalyzes SAM (AdoMet) synthesis from L-methionine + ATP.
  UniProt CATALYTIC ACTIVITY: "L-methionine + ATP + H2O = S-adenosyl-L-methionine + phosphate
  + diphosphate" (Rhea:RHEA:21080; EC 2.5.1.6; ECO:0000269|PubMed:10677294).
- Unusual two-step reaction, both steps catalyzed by the same enzyme: formation of AdoMet +
  tripolyphosphate (PPPi), then hydrolysis of PPPi to PPi + Pi
  [source: PMID:23425511 "MAT catalyses the transfer of the adenosyl group from ATP to the sulfur atom of Met (L-methionine), in an unusual two-step reaction cleaving at both ends of the ATP triphosphate chain"].
- SAM is the principal methyl donor of the cell; committed entry to the methionine cycle
  [source: PMID:23425511 "MAT constitutes the first reaction step of the essential 'methionine cycle'"].
- Cofactors: 2 Mg2+ and 1 K+ per subunit (UniProt COFACTOR, by similarity to P13444).

## Isoforms / oligomerization
- MAT1A gene product = α1 catalytic subunit. Assembles into MAT I (homotetramer) and
  MAT III (homodimer) [source: PMID:10677294 "MAT I and MAT III are homotetramers and homodimers of the α1 subunit, encoded by the MAT1A gene"].
- Crystal structure of human MAT1A (PDB 2OBV) solved bound to product SAM; dimer of dimers
  [source: file:human/MAT1A/MAT1A-uniprot.txt "Homotetramer (MAT-I); dimer of dimers ... Homodimer (MAT-III)"] (UniProt SUBUNIT) (PMID:23425511).
- MAT2A (α2, ubiquitous) is the paralog; MAT II is its product; MAT2B is the regulatory
  β subunit that partners MAT2A (not MAT1A in vivo).

## Tissue / localization
- Liver-specific: "Expressed in liver" (UniProt TISSUE SPECIFICITY, ECO:0000269|PubMed:8393662);
  HPA "Tissue enriched (liver)". MAT1A is the adult-liver isoform.
- Cytosolic (GO:0005829; IBA + Reactome TAS).

## Disease
- Methionine adenosyltransferase deficiency (MATD; MIM 250850) = isolated persistent
  hypermethioninemia, without elevated homocysteine or tyrosine. Usually benign; severe
  (biallelic null) forms have hepatic SAM deficiency and CNS demyelination
  [source: file:human/MAT1A/MAT1A-uniprot.txt "Demyelination of the brain is associated with methionine adenosyltransferase I/III deficiency"] (abstract + discussion) (PMID:10677294) (PMID:8770875).
- PMID:10677294 characterized MATD missense variants by transient-expression enzyme assays
  (S38N abolishes activity; R264C virtually none; G336R 23%; E344A 12%; I322M 46%), directly
  supporting MF (GO:0004478 IDA) and the SAM-biosynthesis / methionine-catabolism processes (IMP).

## PTM / regulation
- S-nitrosylation of Cys120 inactivates the enzyme (UniProt PTM, by similarity to P13444).
- Formaldehyde reacts with the isoform-specific hyperreactive Cys120 of MAT1A, inhibiting
  activity and lowering SAM [source: PMID:37917677 "formaldehyde dose-dependent inhibition of SAM production through targeting S-adenosylmethionine synthase isoform type-1 (MAT1A), the terminal enzyme in SAM biosynthesis, at a privileged, isoform-specific Cys120"].

## Annotation-review reasoning
- GO:0004478 (MF), GO:0006556 (SAM biosynthetic process), GO:0005829 (cytosol): core; ACCEPT
  across IBA/IDA/IMP/TAS lines.
- GO:0009087 L-methionine catabolic process (IMP, PMID:10677294): methionine + ATP -> SAM
  consumes methionine, so this is defensible as the disposal route of methionine via SAM
  synthesis; KEEP (methionine metabolism), non-core relative to the SAM-synthesis framing.
- GO:0051289 protein homotetramerization (IDA, PMID:23425511) and GO:0042802 identical protein
  binding (homodimer/tetramer): supported by the crystal structure and SUBUNIT line; ACCEPT
  homotetramerization; identical protein binding is the MF shadow of the same homo-oligomer.
- GO:0048269 methionine adenosyltransferase complex (part_of): MAT I/III is a homo-oligomeric
  MAT complex; supported. ComplexPortal CPX-3168/CPX-3169 = MAT complex variant 1/3. ACCEPT.
- GO:0005515 protein binding IPIs (PMID:28514442, 32296183, 32814053, 33961781, 40205054):
  high-throughput AP-MS / Y2H interactome screens; uninformative bare "protein binding".
  Per policy: MARK_AS_OVER_ANNOTATED (do not REMOVE experimental IPIs). Note several report
  the MAT1A-MAT2A(P31153) interaction; APP/HTT interactors are from a neurodegeneration screen.
- GO:0005524 ATP binding (IEA, InterPro): true (ATP is a substrate); ACCEPT but non-core (the
  substrate binding is captured within the catalytic MF).
- GO:0051259 protein complex oligomerization (IEA/ARBA): correct but generic vs the specific
  homotetramerization IDA; MODIFY toward GO:0051289.
</content>

## Re-review 2026-12-22 (second look, no history record existed)

Refetched UniProt and GOA (`just fetch-gene human MAT1A --force`). GOA had two new rows since the
first review: an Ensembl-Compara `is_active_in` cytosol (GO_REF:0000107, from mouse Q91X83) and an
ARBA `part_of` methionine adenosyltransferase complex (GO_REF:0000117). Both reviewed and accepted;
no PENDING left.

Changes to earlier actions, with reasons:

- **Five bare `GO:0005515` IPI rows: MARK_AS_OVER_ANNOTATED → REMOVE.** The protein-binding policy
  (`src/ai_gene_review/validation/protein_binding_policy.py`) names MARK_AS_OVER_ANNOTATED as the one
  action it excludes for this term: the problem is that the term carries no functional information,
  not that the claim exceeds the evidence. The yeast SAM1/SAM2 and E. coli metK reviews in this
  family already use REMOVE.
- **`GO:0051259` protein complex oligomerization: MODIFY → TOO_GENERAL.** MODIFY needs this row's own
  evidence for the deeper term. The row is an ARBA rule; the rule supports only the general term. The
  specific claim is already asserted by the `GO:0051289` IDA row, which is what TOO_GENERAL is for.
- **`GO:0051289` protein homotetramerization: ACCEPT → KEEP_AS_NON_CORE.** Assembly is a structural
  prerequisite of the MAT I form, not a biological role of the gene; the rat Mat1a review treats the
  same row this way, and the two reviews now agree.
- **`GO:0005524` ATP binding: ACCEPT → KEEP_AS_NON_CORE.** The reason given already said "non-core";
  the action now matches it.

Quote problems fixed. Four cytosol rows (IBA + three Reactome TAS) cited
[source: PMID:10677294 "The MAT1A gene is expressed primarily in the liver, the organ in which synthesis of the predominant portion of AdoMet occurs"], which is about tissue expression and says nothing about
subcellular location. Replaced with [source: PMID:19497982 "The methyl donor S-adenosylmethionine is synthesized in mammalian cytosol by three isoenzymes"]. The IEA molecular-function row cited the
`DE` EC-number line, which is a label and not evidence; replaced with the CATALYTIC ACTIVITY
reaction. The IMP SAM-biosynthesis row cited the same tissue-expression sentence; replaced with
[source: PMID:10677294 "mutations in MAT1A that abolish or greatly reduce MAT I/III activity cause a persistent form of hypermethioninemia"].

PMID:25075345 was read in full and does **not** support what two rows claimed. Its activity assays
are of MATα2 complexes; for MATα1 it shows only that an α1/βV1 complex can be assembled in vitro, and
it says in so many words that "in vivo, MATβ has so far been found to only interact with MATα2". The
ComplexPortal IDA row for GO:0006556 is kept (the process is right) but its support is now
[source: PMID:37917677 "To probe the effects of formaldehyde on MAT1A activity, we performed kinetic enzyme assays to monitor SAM production in vitro"], which did assay purified MAT1A. The complex row keeps
the α1 quote and gains the in-vivo caveat.

New row: **GO:0005759 mitochondrial matrix, IC, NEW.** Two papers from one group report a
mitochondrial pool of MATα1 in hepatocytes [source: PMID:31077594 "Normal human liver showed the presence of MATα1 within the mitochondria"]. In mouse liver, two independent sub-organelle assays agree on the
matrix — subfractionation with compartment markers, and immunogold EM used specifically to rule out
contamination [source: PMID:31077594 "the presence of MATα1 can be seen as discrete concentric gold particles within the mitochondrial matrix and cytosol"] — which is the two-independent-lines bar in `projects/ORGANELLES.md`
for adding a sub-compartment. The human evidence does not resolve the compartment, so the matrix is
an inference (IC) for human, and it is a secondary location: `core_functions.locations` stays cytosol.
There is no targeting sequence, which is itself recorded as a knowledge gap: how the protein gets in,
and whether local synthesis matters, is not established.

MAT1A/MAT2A kept apart: no MAT2A-derived claim is used. The interactome rows record MAT1A-MAT2A
association, which the questions now ask about explicitly, since liver expresses both genes and
Reactome models a MAT1A:MAT2A heterodimer (R-HSA-2408551).

Checked and left alone: all `GO:0004478`, `GO:0006556` and cytosol accepts; the two
`GO:0042802` identical-protein-binding accepts (informative here — active sites lie at the dimer
interface); `GO:0009087` L-methionine catabolic process as KEEP_AS_NON_CORE; both
`GO:0048269` IPI rows.

Not asserted, deliberately: a nuclear row. Nuclear MAT I/III is established in **rat** tissues
[PMID:19497982] and the Human Protein Atlas reports nucleoplasm staining for MAT1A, but neither is
evidence on the endogenous human liver protein, so it is a suggested question instead.

`just phylo human MAT1A` was run. The three IBA rows all come from PTN000239344, the family root at
LUCA; MAT1A is itself a seed for two of them, the seeds bracket the node, and there is no PAINT loss
on the path — so the rows are sound and no tree-evidence quote is needed (none is required for a
kept row).

### Microsomal / ER fraction in PMID:31077594 — checked, no row added

The same paper that grounds the matrix row also reports MATα1 in a microsomal fraction: "Upon
isolation of microsomes from mouse liver, the presence MATα1 could be seen via Western blot, along
with calnexin, a marker of the endoplasmic reticulum, and absence of tubulin, a marker of the
cytosol, to show the purity of the isolation (Fig 7D)." No ER row is proposed. Under rule 7 of
`projects/ORGANELLES.md` a crude fraction is not enough: a `GO:0005789` ER membrane row would need a
TM or tail anchor, which MATα1 does not have, plus an ER-specific assay on the endogenous protein,
and a `GO:0098554` cytoplasmic-side row would need a named integral partner whose loss releases it.
The microsomal signal here is explained by the CYP2E1 interaction the paper is about, and a
microsomal fraction is not resolved from other membranes. Recorded so the next reviewer does not
repeat the check.
