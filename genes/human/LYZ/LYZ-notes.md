# LYZ (human lysozyme C, UniProtKB:P61626) — curation notes

Working journal for the GO annotation review in `LYZ-ai-review.yaml`. 33 GOA rows, all adjudicated.

## 1. Orientation and identity check

P61626 is `LYSC_HUMAN`, lysozyme C, EC 3.2.1.17, glycoside hydrolase family GH22, PANTHER
`PTHR11407:SF28` (LYSOZYME C), CAZy GH22. 148-residue precursor, `SIGNAL 1..18`, `CHAIN 19..148`,
four disulfides, `ACT_SITE 53` and `ACT_SITE 71`. UniProt curates the reaction verbatim
[source: file:human/LYZ/LYZ-uniprot.txt "Reaction=Hydrolysis of (1->4)-beta-linkages between N-acetylmuramic acid and N-acetyl-D-glucosamine residues in a peptidoglycan and between N-acetyl-D-glucosamine residues in chitodextrins."], the subunit state as
[source: file:human/LYZ/LYZ-uniprot.txt "SUBUNIT: Monomer."] and the location as
[source: file:human/LYZ/LYZ-uniprot.txt "SUBCELLULAR LOCATION: Secreted."]. **There is no ER row and no
Golgi/ER statement on the UniProt record.**

Three identity traps in the literature, all relevant to rows in this set:

1. **Hen egg-white lysozyme** carries most of the mechanistic work. 57% identical to LYZ over 139
   aligned PANTHER columns.
2. **Mouse Lyz1 (lysozyme P) and Lyz2 (lysozyme M)** — mice split on two genes what humans carry on
   one; both are orthologs of LYZ across later duplications at about 75–76% identity. All three
   seeds of the Gram-negative IBA are rodent.
3. **Human g-type lysozymes (LYG1, LYG2/HLysG2)** are different genes. PMID:21093056, the reference
   behind two IDA rows here, is a *HLysG2* paper in which human c-type lysozyme appears as the
   comparator [source: PMID:21093056 "showed a higher salt tolerance than human c-type lysozyme (HLysC)"].

**Residue numbering.** Papers number the mature protein; UniProt numbers the precursor. Add 18.
Glu35 → Glu53; Asp53 → Asp71; Ile56Thr → Ile74Thr (`VAR_004280`); Asp67His → Asp85His
(`VAR_004281`). Checked against the UniProt feature table, which lists `VARIANT 74 I -> T` and
`VARIANT 85 D -> H`, both `ECO:0000269|PubMed:8464497`.

## 2. Action counts

| Action | Rows |
|---|---|
| ACCEPT | 23 |
| KEEP_AS_NON_CORE | 4 |
| MARK_AS_OVER_ANNOTATED | 4 |
| MODIFY | 1 |
| TOO_GENERAL | 1 |
| REMOVE / UNDECIDED / NEW | 0 |

## 3. Altitude of the defence-response terms

This is the reason the gene was assigned, so each row is classified by which of three cases it is.

| Row | Action | Case |
|---|---|---|
| `GO:0042742` defense response to bacterium, IDA, PMID:21093056 | TOO_GENERAL | **(c)** a more specific term asserted elsewhere already entails it |
| `GO:0050830` Gram-positive, IDA, PMID:21093056 | ACCEPT | right altitude already; neither MODIFY nor TOO_GENERAL |
| `GO:0050830` Gram-positive, IBA, GO_REF:0000033 | ACCEPT | **(b)** propagated row, already at a specific term |
| `GO:0050829` Gram-negative, IBA, GO_REF:0000033 | KEEP_AS_NON_CORE | **(b)** propagated row, already at a specific term |
| `GO:0019730` antimicrobial humoral response, TAS, Reactome:R-HSA-6803157 | MODIFY → `GO:0019731` | **(a)** the row's own evidence reaches a specific term |
| `GO:0031640` killing of cells of another organism, IDA, PMID:9727055 | ACCEPT | not a defence-response term; its own claim (see §5) |
| `GO:0006954` inflammatory response, TAS, PMID:366724 | KEEP_AS_NON_CORE | neither: evidence stops at presence in inflamed tissue, and nothing more specific is asserted |

Ontology relations behind these calls were checked against the live QuickGO service, not the offline
cache: `GO:0019731 is_a`-ancestors include both `GO:0019730` and `GO:0042742`; `GO:0050830` and
`GO:0050829` are under `GO:0042742` but **not** under `GO:0019730`; `GO:0061844` and `GO:0019731`
are siblings whose lowest common ancestor is `GO:0019730`. `GO:0005615` extracellular space is
obsolete (`isObsolete: true`, "obsolete extracellular space") and was not used anywhere.

Why `GO:0042742` is TOO_GENERAL and not MODIFY: the deeper term its own evidence reaches is
`GO:0050830`, and GOA already carries `GO:0050830` as its own IDA row from the identical reference
and evidence code. A MODIFY would ask the resource to create a row it already has; what is actually
wanted is the statement that the general row adds nothing. `TOO_GENERAL ANCESTOR_OF ACCEPT` is
documented in `src/ai_gene_review/schema/action_consistency.yaml` as "the intended use of
TOO_GENERAL". Post-ruling precedent in the same corpus: CAMP (reviewed 2026-12-12/13, after the
2026-11-14 ruling) marks three `GO:0042742` rows TOO_GENERAL, including an IMP row.

## 4. Does PGLYRP1's `GO:0061844` lateral correction transfer to lysozyme?

**Half of it, and the half that does not transfer is the mechanistic half. No row changes as a
result, because LYZ carries no `GO:0061844` row at all.**

PGLYRP1's review moved `GO:0061844` laterally to `GO:0019731` on three grounds: the protein is a
196-residue N-glycosylated disulfide-linked **homodimer**, not a peptide; it kills by inducing a
lethal envelope-stress response while remaining bound; and it does **not** permeabilise the
cytoplasmic membrane, which the cited paper and its companion contrast point by point with the
antimicrobial peptides.

For LYZ:

- **The structural ground weakens.** Mature LYZ is a 130-residue **monomer**
  [source: file:human/LYZ/LYZ-uniprot.txt "SUBUNIT: Monomer."] and the UniProt record carries no
  `CARBOHYD` feature, so the "glycosylated dimer" argument has nothing to bite on. What remains is
  size and the four-disulfide globular fold: 14.7 kDa is a protein, not a peptide.
- **The mechanistic ground reverses.** c-type lysozymes kill by a cationic route that does not need
  catalysis [source: PMID:28934357 "Conventional type (c-type) lysozymes are also highly cationic and can kill certain bacteria independently of PG hydrolytic activity."], which is the
  antimicrobial-peptide mechanism, the opposite of PGLYRP1. Reactome's own AMP module lists
  [source: Reactome:R-HSA-6803157 "anionic antimicrobial peptides/proteins"] and
  [source: Reactome:R-HSA-6803157 "cationic host defense peptides"] among its synonyms,
  so including a cationic antibacterial enzyme there is within its stated
  scope and is not recorded as a defect.
- **Conclusion.** `GO:0061844` is not proposed for LYZ — a folded, four-disulfide 14.7 kDa enzyme is
  a protein, the set contains no such row, and the refinement the evidence compels is the
  antibacterial one. The destination is the same as PGLYRP1's (`GO:0019731`) by a different route:
  for PGLYRP1 it was a lateral correction off a false mediation clause; for LYZ it is an ordinary
  refinement down from the microbe-general parent, because nothing on this gene supports the
  antifungal or antiviral arms.

Mechanistic contrast worth keeping in view: PGLYRP1 is **not** an amidase, so a bactericidal reading
of a Gram-type term had to be argued carefully there. LYZ genuinely is a hydrolase and lyses the
wall [source: Reactome:R-HSA-8862320 "The muramidase activity of LYZ is thought to be more effective against Gram-positive bacteria with their peptidoglycan layer exposed to the extracellular milieu."], so the
bactericidal reading is straightforward here.

## 5. Separating the non-enzymatic antimicrobial activity from the catalytic one

Two separate claims, on two separate rows, with separate evidence:

- **Catalysis** → `GO:0003796` lysozyme activity (4 rows, all ACCEPT). Anchored in the human protein
  by site-directed mutagenesis [source: PMID:9041653 "Although the replacement of Glu 35 by Ala completely abolished the lytic activity, HL-Asp 35 mutant retained a weak but a certain lytic activity, showing the possible involvement of the side-chain carboxylate group of Asp 35 in the catalytic action."].
- **Killing** → `GO:0031640` killing of cells of another organism (ACCEPT). A protein can enable
  lysozyme activity and not kill, and lysozyme can kill without exercising it: an active-site
  substitution that ablates muramidase activity leaves killing of both Gram types intact
  [source: PMID:16785549 "Muramidase-deficient recombinant lysozyme (LysM(D53S)) killed both Gram-positive and Gram-negative bacteria in vitro."], and Reactome records the mode directly
  [source: Reactome:R-HSA-8862300 "Nonenzymatic bactericidal activity of LYZ has been documented as well and is generally associated with the cationic properties of LYZ"].

So `GO:0031640` is **not** a restatement of the hydrolase row, and that is said on the row. The
two routes even have separate bacterial counter-defences: O-acetylation of N-acetylmuramic acid
defeats the muramidase, D-alanylation of teichoic acids defeats the cationic route.

Honest limit, recorded as a knowledge gap and a suggested experiment rather than smoothed over: the
catalysis-independent experiments used **mouse lysozyme M (D53S) and hen lysozyme (D52S)**. No
catalytically dead *human* lysozyme has been tested
[source: file:human/LYZ/LYZ-deep-research-claude-code.md "The two inactive-mutant experiments used hen and mouse proteins. I did not find an equivalent test of catalytically dead human LYZ."].

Measured-activity-is-not-function check: the record lists transglycosylation, slight esterase
activity and slow hydrolysis of chitin oligosaccharides
[source: file:human/LYZ/LYZ-uniprot.txt "Lysozyme C is capable of both hydrolysis and transglycosylation; it also shows a slight esterase activity. It acts rapidly on both peptide-substituted and unsubstituted peptidoglycan, and slowly on chitin oligosaccharides."]. **No GOA row asserts any of them**, so
there was nothing to put through the promiscuous-activity tiers; recorded as a knowledge gap and an
experiment instead. Had such a row existed, chitinase activity beside the dedicated human GH18
chitinases would be in-vitro activity of unclear relevance (`MARK_AS_OVER_ANNOTATED`).

## 6. ER, Golgi, vesicle and granule rows

**There is no ER row in this GOA set** — nothing to downgrade, and none was added. Per the
root-organelle/ER policy a topology-forced ER membrane row must never be added for a protein that
only passes through, and LYZ is the textbook signal-peptide secreted protein.

- **`GO:0005794` Golgi apparatus, IDA, GO_REF:0000052 (HPA immunofluorescence) → KEEP_AS_NON_CORE.**
  The organelle term is informative and must not be pulled up to a sub-compartment or marked too
  general; direct evidence from an assay that cannot resolve the sub-compartment is kept, and
  KEEP_AS_NON_CORE is the policy option where the location is peripheral to the function, which it
  is: lysozyme has no intracellular substrate, so the Golgi is a processing and sorting station.
  Not `MARK_AS_OVER_ANNOTATED`, because the rule that would do that targets synthesis rows resting
  only on transit or on an overexpressed or mutant protein, and this is antibody staining of
  endogenous protein; the Golgi pool of a regulated secretory protein is a genuine steady-state
  compartment. Caveat recorded on the row: the annotation does not state which cell line was
  stained, so whether that line normally expresses LYZ cannot be checked from the record. No
  sub-compartment row added — only one line of evidence bears on it, and the policy says stay at
  the root. The provider research reaches the same reading
  [source: file:human/LYZ/LYZ-deep-research-claude-code.md "Expected for a secreted protein | Transit, not a functional site"].
- **`GO:0070062` extracellular exosome, HDA ×3 → MARK_AS_OVER_ANNOTATED (all three).** Urinary
  exosomes, parotid-saliva exosomes, EPS-urine exosomes. Bulk vesicle-prep proteomes of fluids in
  which lysozyme is an abundant *soluble* protein, with no marker or protease-protection control
  separating cargo from carry-over, and nothing tying LYZ to exosome biogenesis. The urinary case is
  the clearest: kidney lysozyme is not made locally [source: PMID:366724 "the kidney, in which LZM is serum-derived"], it arrives by glomerular filtration, so it is in the lumen as soluble protein.
  The salivary paper's own analysis shows how much non-cargo material the fraction carries
  [source: PMID:19199708 "Gene Ontology (GO) and KEGG pathway analyses found that cytosolic proteins comprise the largest category of proteins in parotid exosomes (43%)"]. Same verdict PGLYRP1
  reached on two of the same datasets.
- **Granule rows take the subtype question seriously, and split three ways.** The primary human
  evidence is a 1974 fractionation of purified neutrophils [source: PMID:4371042 "In both centrifugation systems, azurophil and specific granules could be resolved almost completely."] which put about
  half the cellular lysozyme in each of the two classes it resolved. So:
  - `GO:0035578` azurophil granule lumen → **ACCEPT** (direct, quantitative human evidence; and this
    granule class discharges into the phagolysosome, which is a site of action, not just storage).
  - `GO:0035580` specific granule lumen → **ACCEPT** (the other half; also where lysozyme is
    co-stored with lactoferrin, which is what makes the Gram-negative synergy physiological).
  - `GO:1904724` tertiary granule lumen → **KEEP_AS_NON_CORE**. No density-fractionation study
    assigns lysozyme here; the 1974 study predates the definition of gelatinase granules and
    accounts for all the lysozyme between the other two; and Reactome's own text says tertiary
    granules are *low* in antimicrobial substances.
- **Variant trap.** Two of the 14 `GO:0005576` rows come from the amyloid-fibril pathway
  (Reactome:R-HSA-976734, R-HSA-977136). Those are accepted because amyloid deposits are indeed
  extracellular [source: Reactome:R-HSA-977225 "Amyloid is a term used to describe deposits of fibrillar proteins, typically extracellular."] and because rows on a shared term must not contradict each
  other — but the row's reason says plainly that LYZ enters that pathway only as the fibril
  precursor in hereditary amyloidosis, and that **no wild-type location in this review is derived
  from a variant-based observation.** The place where the variant trap actually bites is
  `GO:0042802` (§7), not here.

## 7. `GO:0042802` identical protein binding → MARK_AS_OVER_ANNOTATED

**There is no bare `GO:0005515` protein-binding row in this set**, so the protein-binding policy
(`src/ai_gene_review/validation/protein_binding_policy.py`, which is scoped to `GO:0005515` by name)
does not formally reach anything here. The nearest row is `GO:0042802`, IPI, PMID:23353684, from
IntAct.

The full text of PMID:23353684 **is cached** and was read. Its only lysozyme species is
[source: PMID:23353684 "a non-natural variant of human lysozyme (I59T) that possesses many attributes associated with the natural amyloidogenic variants linked to systemic amyloidosis"], used purely as
an aggregation substrate under denaturing conditions [source: PMID:23353684 "I59T lysozyme (6.8 μM, 0.1 M citrate buffer (pH 5.0), 25 μM ThT) was incubated with stirring at 60 °C in a Cary Eclipse spectrofluorimeter"]. UniProt curates the native protein as a monomer, and the cryo-EM structure of
a patient fibril shows that the contacts only exist after unfolding [source: PMID:39511224 "As the conformation of lysozyme in the fibril is otherwise fundamentally different from native lysozyme, our data provide a structural rationale for the need of protein unfolding in the development of systemic ALys amyloidosis."]. The provider research agrees
[source: file:human/LYZ/LYZ-deep-research-claude-code.md "Self-association in fibrils should not be read as a normal LYZ function."].

Not `REMOVE`: lysozyme molecules really do associate in the fibril, so the interaction is not false.
`MARK_AS_OVER_ANNOTATED`, with a `source_defects` entry against IntAct (`OTHER` /
`SCOPE_OVER_REACH` / `CHECK` / `PROBABLE`) rather than a deletion request, because IntAct records
three experiments for the P61626–P61626 pair and only one is cited here — the other two may bear on
a native interaction. That is also raised as a `suggested_questions` entry.

## 8. IBA rows and the phylogeny

`LYZ-phylo.yaml` (PANTHER 19.0, PTHR11407, 199 leaves, 148 alignment columns) was read in full
before any IBA verdict. `just paint-losses human LYZ` → **"No IRD or IKR loss on this gene's
lineage"**, so no row is kept under a PAINT loss and no `propagation_review.paint_losses` entry is
needed.

| IBA row | Node | Seeds | Target in seed clade? | Self-seed? | Verdict |
|---|---|---|---|---|---|
| `GO:0003796` | `PTN004256961` — **family root, Unikonts**, 199 leaves, 14 subfamilies | 4 (fly, mouse Lyz1, rat, chicken) | yes (Bilateria clade) | no | ACCEPT |
| `GO:0005576` | `PTN000150627` — Amniota | 3 (chicken LYZ, **bovine LALBA**, LYZ) | yes | **yes** | ACCEPT |
| `GO:0050830` | `PTN000150627` — Amniota | 4 (mouse Lyz1, mouse Lyz2, rat, **LYZ**) | yes (Euarchontoglires) | **yes** | ACCEPT |
| `GO:0050829` | `PTN000150627` — Amniota | 3 (mouse Lyz1, mouse Lyz2, rat) | **no** (seeds' MRCA is Murinae, 7 steps below the node) | no | KEEP_AS_NON_CORE |

**Depth versus node placement.** The coordinator's finding is that leakage risk tracks family depth,
and this family is deep — it reaches to Unikonts, far deeper than the chordate-restricted receptors
in this batch, so LYZ is among the more exposed genes. The DHX58 refinement is what settles it:
depth sets the exposure, node placement decides whether it is realised. Here the `GO:0003796`
IBD sits at the family **root**, the maximum possible depth, and that placement does leak — the same
node subtends `PTHR11407:SF32` ALPHA-LACTALBUMIN (18 leaves, catalytically dead) and
`PTHR11407:SF25` SPERM ACROSOME MEMBRANE-ASSOCIATED PROTEIN 3 (15 leaves), neither a muramidase.
But the leakage lands on *those* subfamilies, not on LYZ: LYZ is in SF28, inside the Bilateria clade
the four seeds span, with all four seeds orthologs by the tree and both catalytic residues retained.
Raised as a `suggested_questions` entry (request an IRD at the SF32/SF25 nodes, or move the IBD down
to `PTN000150624`), which is a family-level request, not a gene-level objection.

**Alpha-lactalbumin propagation actually found.** One: `UniProtKB:P00711` (bovine LALBA,
`PTHR11407:SF32`, PARALOG by the tree, 37% identity, tree distance 2.207) is a seed of the
`GO:0005576` extracellular-region IBA. Named explicitly on that row. The transfer is sound *for
that term* — alpha-lactalbumin is a secreted milk protein and secretion is exactly the property the
two branches share, which is why the node could be placed as high as Amniota. The same seed would
have been inadmissible for a catalytic term, and it is not used for one.

**Invertebrate-lysozyme propagation actually found.** One: `FB:FBgn0004427` (*Drosophila* LysD,
`PTHR11407:SF36`, 6 duplications away, 38% identity) is a seed of the `GO:0003796` lysozyme-activity
IBA. Harmless: fly lysozymes are genuine c-type muramidases, so the term transferred is the one they
have. No phage lysozyme appears anywhere in the tree extract.

**The Gram-negative row is where the tree cuts against the annotation**, and the adverse sentences
are quoted on the row and answered there: all three seeds are rodent, their common ancestor is
`PTN000150741` at Murinae seven steps below the PAINT node, LYZ is outside that clade, and LYZ is not
a seed for this term. Against that: the seeds are orthologs not paralogs, no duplication separates
LYZ from the lysozyme-C branch, PAINT has not withdrawn the assertion, and there is independent
*human* in-vitro evidence [source: PMID:1918365 "We have found that while each protein alone is bacteriostatic, together they can be bactericidal for strains of V. cholerae, S. typhimurium, and E. coli."] plus the physiological point the same authors make [source: PMID:1918365 "As lactoferrin and lysozyme are present together in high levels in mucosal secretions and neutrophil granules, it is probable that their interaction contributes to host defense."]. Hence kept, as non-core: the
contribution is conditional on a permeabilising partner and the in vivo genetics are rodent
[source: PMID:11067934 "Killing of Pseudomonas aeruginosa was also enhanced in the transgenic lines (5- and 30-fold)."].

LYZ appearing in its own `WITH/FROM` for `GO:0005576` and `GO:0050830` is expected and is **not**
circular — it marks experimental grounding on the target. No source is labelled
`CIRCULAR_OR_REDUNDANT` anywhere in this review.

## 9. `NEW`: none proposed, and why

Comparator checks were run before deciding, with the hit count confirmed non-zero first so that a
negative could be trusted. Queries verbatim:

- `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0009253&taxonId=9606&limit=1`
  → `numberOfHits: 13` (query returns positives, so it is not silently filtering to nothing).
- `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0009253&taxonId=9606&limit=200`
  → human genes carrying `GO:0009253` peptidoglycan catabolic process: LYG1, LYG2, PGLYRP1, PGLYRP2,
  PGLYRP3, PGLYRP4 — **all by IEA, and no c-type lysozyme.**
- `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0009253&limit=200&taxonId=9606,10090,10116,9031,7227`
  → across human, mouse, rat, chicken and fly: g-type lysozymes and PGRPs only; **no Lyz1, Lyz2 or
  LYZ anywhere.**
- `https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0016998&limit=200&taxonId=9606,10090,10116,9031,7227`
  → `GO:0016998` cell wall macromolecule catabolic process in those five taxa: **chicken LYZ only**
  (one IDA, one IEA).

So the absence of a catabolic-process term on c-type lysozymes is systematic across species and
MODs, which CLAUDE.md says to read as a convention not yet identified rather than a gap to fill. No
`NEW` row proposed; the asymmetry between the c-type and g-type lysozymes is raised as a
`suggested_questions` entry instead, since it looks like an InterPro2GO mapping accident.

Nothing was proposed in the `GO:0050829` neighbourhood either: **LYZ already carries `GO:0050829` by
IBA**, and it was one of the ten same-role granule effectors in PGLYRP1's own comparator cohort, so
there is nothing there to add. `GO:0061844` was considered and declined (§4). A lysosome or
phagocytic-vesicle row was considered and declined: the functional data are murine and no human
assay places the endogenous protein in the phagolysosome lumen; recorded as a knowledge gap with a
suggested experiment instead.

## 10. Source defects and reference problems

- **IntAct, `GO:0042802` row** — `OTHER` / `SCOPE_OVER_REACH` / `CHECK` / `PROBABLE`. A molecular
  function asserted for P61626 on the basis of amyloid assembly by a non-natural variant (§7).
- **PMID:21093056** (`UNVERIFIED`) — headline subject is a different gene (HLysG2); abstract names
  HLysC as comparator; abstract-only cache. Recorded as a `full_text_request`, **not** as a
  wrong-gene defect, per the rule that a title or abstract foregrounding a paralogue is a query at
  most. Neither of the two rows from it is removed.
- **PMID:9727055** (`MISCITED`) — a β-defensin 2 paper; lysozyme appears only as the synergy partner
  [source: PMID:9727055 "The fully processed peptide has broad antibacterial activity against many organisms, which is salt sensitive and synergistic with lysozyme and lactoferrin."]. The claim is
  right for the gene on independent grounds, so the row is accepted with the caveat recorded.
- **PMID:366724** (`MISCITED`) — supports distribution, not participation in inflammation (§3).
- **PMID:22664934** (`UNVERIFIED`) — full text *is* cached and the word "lysozyme" does not occur in
  it, because the identifications are in tables the cache does not carry. A `CHECK_FIGURES_TABLES`
  request is attached; no wrong-reference defect, per the same rule.
- **PMID:16502470, PMID:21805676** (`UNVERIFIED`) — abstract-only caches that do not name lysozyme;
  `CHECK_FIGURES_TABLES` requests attached, and the rows' support rests on independent references.
- **No `consistency_exception` was needed anywhere**, so the DHX58 stale-exception problem did not
  arise here.

### Disagreements with the provider research (`LYZ-deep-research-claude-code.md`)

Recorded in its `reference_review` and on the rows concerned; the file itself was not edited.

1. Its implications table rates
   [source: file:human/LYZ/LYZ-deep-research-claude-code.md "Azurophil, specific and tertiary granule lumens"] **High** as one
   line, while its own evidence table supports the tertiary row only with
   [source: file:human/LYZ/LYZ-deep-research-claude-code.md "A later review states that all granules contain lysozyme [26] | Consistent with the row above, but not quantified here"] whose source link it did
   not capture. The three subtypes do not deserve one rating; this review separates them (§6).
2. It treats "ER and Golgi" as a single row. Only the Golgi carries a GOA annotation, and the set
   has no ER row at all.
3. Several of its citations resolve to aggregator or repository pages rather than the papers
   (references 7, 11, 14, 15, 19, 20, 26, 29), which it partly acknowledges. Every claim this review
   leans on was re-sourced to a PubMed-verified primary reference and cached.

Where it is right it is useful and was followed: the residue-numbering conversions, the PANTHER
identities, the Lyz1/Lyz2 → lysozyme P/M mapping, and all three of its cautions about PMID:21093056,
PMID:9727055 and PMID:23353684 check out. Its "D67G" and "Asp87Gly" are **both** correct — the
cryo-EM paper's patient variant is D87G and it also lists D67G among other known variants.

## 11. Cell sources and sites of action (background for §6)

Lysozyme is a major macrophage secretory product and a myelomonocytic marker [source: PMID:3413092 "Lysozyme is a major secretory product of human and rodent macrophages and a useful marker for myelomonocytic cells."], with the same probe detecting transcripts in macrophages and Paneth cells
(that in-situ work was in mouse). The human distribution survey adds granulocytes, which synthesise
it in bone marrow, mononuclear phagocytes, which synthesise it continuously, exocrine glands,
cartilage, and serum-derived kidney lysozyme [PMID:366724]. Secretions: tears, saliva, milk, mucus
and airway fluid [source: Reactome:R-HSA-8862300 "Human lysozyme (LYZ), also known as 1,4-beta-N-acetylmuramidase C, is found in human secretions such as tears, milk, mucus and saliva"].

## 12. Checks run

- `just paint-losses human LYZ` → "No IRD or IKR loss on this gene's lineage."
- `uv run python -m ai_gene_review.validation.quote_check genes/human/LYZ/LYZ-ai-review.yaml` →
  **108 quotes verified; 0 not found, 0 missing source, 0 DR-GO-only, 0 unchecked.** (Note for
  future reviewers: bare `just validate-quotes` does **not** scan `*-ai-review.yaml`; its globs cover
  three other `genes/` patterns. Scan the file explicitly.)
- `just backfill-record-sections genes/human/LYZ` → added 30 `record_section` values, 0 mismatched.
- **Support pass (quotes re-read against the sentences they sit under; `quote_check` verifies that a
  quote is verbatim, never that it supports anything).** Three quotes repointed, all on `GO:0005576`
  rows sourced from the neutrophil-degranulation Reactome events:
  1. `Reactome:R-HSA-6798745` — the granule-ontogeny sentence ("part of a continuum of
     peroxidase-negative granules formed in myelocytes…") says nothing about release; repointed to
     "…and are more readily exocytosed", with the event name beside it.
  2. `Reactome:R-HSA-6798749` — the content sentence ("peroxidase-negative and rich in antimicrobial
     substances") does not assert release either; the curated event name "Exocytosis of specific
     granule lumen proteins" added as the assertion of the step.
  3. `Reactome:R-HSA-6798751` — the quote first used ("their primary role is believed to be killing
     and degradation of engulfed microbes in the phagolysosome") pointed **against** the row's own
     extracellular claim; repointed to "Azurophil granules undergo limited exocytosis in response to
     stimulation". The phagolysosome sentence is retained where it does support the claim, on the
     `GO:0035578` azurophil granule lumen row.

  Quotes deliberately kept although they do not carry the claim on their own, each flagged in its own
  row's `reason` with a `full_text_request` attached: the three proteomics rows whose cached text
  does not name lysozyme (PMID:16502470, PMID:22664934, PMID:21805676) and the HLysC comparator
  sentence on `GO:0042742` (PMID:21093056). In each case the claim is independently supported on the
  same row.
- `just validate human LYZ` → `✓ Valid`. Every GO id authored here (`GO:0019731` in the MODIFY,
  the `core_functions` ids, `CHEBI:8005`) was checked against the live QuickGO/OLS services, not the
  offline cache, which is known to show `GO:0005615` as live when it is obsolete.
- PMIDs fetched with `just fetch-pmid` because they were cited and not cached: 4371042, 16785549,
  21841315, 9041653, 1918365, 28934357, 39511224, 8464497, 11067934 (review) and 3413092 (these
  notes) — **10 in total**.

## 13. Project-page checks (`projects/INNATE_IMMUNITY.md`)

LYZ is on the candidate list under **Antimicrobial effectors**, alongside DEFB4A and CAMP, and the
project page's own prose groups it with the antimicrobial peptides. That grouping is the loose usage
the field applies to lysozyme generally; it is noted here because it bears on the `GO:0061844`
question in §4, and it did not change the answer — the term was declined on structural grounds (a
folded, four-disulfide 14.7 kDa enzyme is a protein), and the GOA set contains no such row to act on.

**Open question 7 of the project, "Effectors versus participants", has no row to adjudicate on this
gene.** The GOA set contains **no signalling-pathway term at all** — no `GO:0045087` innate immune
response, no NOD-like or NLRP3 pathway term — so there was nothing to put through the
substrate/output test. Nor was one proposed, even though lysozyme generates the muropeptide that
NOD2 and the NLRP3 inflammasome sense: making a ligand is not performing the signalling steps, and
on the participation test the sensors do that work, not lysozyme. The ligand-generating role is
recorded instead as a `suggested_questions` entry asking whether GO has, or should have, a term for
it.

**No cross-family propagation risk from the reviewed invertebrate lysozyme.** *C. elegans* `lys-7`,
which is reviewed in this corpus and is also an antimicrobial-effector candidate, sits in
`PTHR23208` (LYSOZYME PROTEIN, glycoside hydrolase family 25), **not** in LYZ's `PTHR11407`, so it
is not in this gene's tree and cannot contribute a seed. Worth recording alongside it: the `lys-7`
review marks `GO:0009253` and `GO:0016998` as over-annotated IEA mappings, so no lysozyme in this
corpus carries an accepted catabolic-process term — which is consistent with the comparator result
in §9 and with the decision not to propose one here.
