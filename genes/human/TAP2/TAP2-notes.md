# TAP2 (human, Q03519) — curation notes

Working journal for the review of `genes/human/TAP2/TAP2-ai-review.yaml` (79 existing
annotations). Provenance for every assertion below is given inline as
`[source: PMID:nnnnnnn "verbatim quote"]` or `[file:... "verbatim quote"]`.

## 0. Provider deep research was not available

No `TAP2-deep-research-*.md` file exists in this gene folder and none could be produced:
this container has no deep-research provider API key, so `just deep-research human TAP2`
cannot run. Per `CLAUDE.md` ("NEVER write your own content and name it
`-deep-research-{provider}.md`"), nothing was written under that name. The literature
synthesis for this gene therefore lives in this file. Material actually used:

- `TAP2-uniprot.txt` (Q03519, entry version 242) — the curated `CC FUNCTION`,
  `CC CATALYTIC ACTIVITY`, `CC SUBUNIT`, `CC SUBCELLULAR LOCATION`, `CC DOMAIN`,
  `CC ACTIVITY REGULATION`, `CC INTERACTION`, `FT BINDING`, `FT REGION`, `FT SITE` and
  `FT MUTAGEN` blocks.
- All 28 cited PMIDs, cached in `publications/`. Eight have full text
  (22638925, 25377891, 25656091, 26789246, 28514442, 33961781, 35948544, 38805290); the other
  twenty are abstract-only, which is recorded in the per-reference
  `reference_review.review_notes`.
- `TAP2-phylo.yaml` (PANTHER 19.0), read in full before touching any of the four IBA rows.
- The seven cached Reactome events behind the TAS rows.
- QuickGO REST (ontology ancestors; annotation comparator queries).

> **Correction (2026-12-31): provider deep research was not run, not unavailable.**
>
> The statement above is wrong on its central point and is corrected here rather than quietly
> rewritten, because it is a claim about how this review was produced. A working deep-research
> provider **does** exist in this repository and needs no additional API key:
> `just deep-research-claude-code <organism> <GENE>` (the `deep-research-claude-code` recipe in
> `project.justfile`, which runs `scripts/deep_research_wrapper.py` with the `claude-code` provider
> against the local Claude Code login). The provider is demonstrated by artifact rather than by
> assertion, and by merged artifacts rather than by an unmerged sibling pull request: `main` already
> carries 80 `*-deep-research-claude-code.md` files.
>
> **The accurate statement is that provider deep research was never run for this gene — not that it
> was unavailable.** The distinction matters: as written, the note tells a later curator that the
> tooling was broken, when in fact a documented step of the review workflow was skipped.
>
> **Why it was skipped.** The reviewing session confirmed that no `PERPLEXITY_API_KEY`,
> `FUTUREHOUSE_API_KEY` or `OPENAI_API_KEY` was set and concluded from those absences that no
> provider worked, without ever enumerating the available `just` recipes. That is a clean negative
> obtained from the wrong query — which reads like a finding and is not one, and is the specific
> failure this project's own guidance warns about.
>
> **What is unchanged.** No file was ever fabricated under a `-deep-research-*` provider name, which
> `CLAUDE.md` forbids and which remains correct here. The synthesis in this file is genuinely the
> reviewer's own, assembled from the sources it lists (cached publications, the UniProt flat file, the
> PANTHER extract and, where applicable, cached Reactome entries and live ontology queries), and no
> curation verdict in the review rests on the mistaken availability claim.
>
> **Current state.** The research gap is still open: a later attempt to run the provider for this gene
> was refused by the permission classifier of the session doing the curation, so it has not been
> filled. Backfilling it is a maintainer follow-up, and `CLAUDE.md` asks that missing research be
> generated rather than regenerated over existing output.

## 1. What the gene product is and does

TAP2 is the ABCB3 half of the heterodimeric ABC exporter TAP. UniProt's curated function
is unambiguous that neither half acts alone:

> [source: file:human/TAP2/TAP2-uniprot.txt "In complex with TAP1 mediates unidirectional translocation of peptide antigens from cytosol to endoplasmic reticulum (ER) for loading onto MHC class I (MHCI) molecules"]

> [source: file:human/TAP2/TAP2-uniprot.txt "Uses the chemical energy of ATP to export peptides against the concentration gradient"]

The reaction is curated with an EC number and a Rhea identifier, with `ECO:0000269`
evidence from three papers on the human protein:

> [source: file:human/TAP2/TAP2-uniprot.txt "Reaction=a peptide antigen(in) + ATP + H2O = a peptide antigen(out) + ADP + phosphate + H(+)"]

**Architecture.** 686 residues: an N-terminal four-helix extension (TMD0, roughly residues
1–127), a six-helix ABC type-1 transmembrane domain (`FT DOMAIN 152..435`) and a
C-terminal nucleotide-binding domain (`FT DOMAIN 468..686`) with a Walker A P-loop
[source: file:human/TAP2/TAP2-uniprot.txt "BINDING 503..510"]. Nine transmembrane helices
are annotated and the protein is a
[source: file:human/TAP2/TAP2-uniprot.txt "Multi-pass membrane protein"], with
[source: file:human/TAP2/TAP2-uniprot.txt "Note=The transmembrane segments seem to form a pore in the membrane."].

**The two functional sites are both composite.** This is the single most important fact for
grading the molecular-function rows:

> [source: file:human/TAP2/TAP2-uniprot.txt "The peptide-binding site is shared between the cytoplasmic loops of TAP1 and TAP2."]

> [source: file:human/TAP2/TAP2-uniprot.txt "Each NBS is formed by Walker A (GxxGxGKST) and Q-loop motifs from NBD of one subunit, while the NBD from the second subunit completes the active site by contributing the C loop motif (LSGGQ)."]

So the transport *activity* belongs to the dimer, while TAP2 makes real, identified
contributions to both sites. That is exactly the `contributes_to_molecular_function`
pattern, and it is how the core functions are written: `GO:0042605 peptide antigen binding`
as the subunit-level activity, `GO:0015433 ABC-type peptide antigen transporter activity`
as the complex-level activity it contributes to, `in_complex: GO:0042825 TAP complex`.

**TAP2 touches the peptide itself.** The cryo-EM series of peptide-bound human TAP settles
this, and it is the strongest single piece of evidence in the file:

> [source: PMID:38805290 "The terminal carboxyl group of all three peptides forms hydrogen bonds with TAP2 N269 and R273, as well as longer-range electrostatic interactions with TAP2 R210."]

> [source: PMID:38805290 "In comparison, binding of the C-terminal end of each peptide is dominated by interactions with TAP2"]

> [source: PMID:38805290 "Alanine mutagenesis of the N-terminal binding residues E242 and D246 in TAP1, and of the C-terminal binding residue R273 in TAP2, resulted in the greatest defects in transport (50 to 60% decrease in surface MHC-I levels relative to WT)."]

That is consistent with the older mutational mapping
[source: PMID:8955196 "we identify four regions, two on the TAP1 and two on the TAP2 subunit, that make major contributions to this binding site"] and with UniProt's two
[source: file:human/TAP2/TAP2-uniprot.txt "Part of the peptide-binding site"] regions on TAP2
(301–389, 414–433).

**Selectivity.** [source: PMID:7500034 "we show that the human transporter selects peptides according to a binding motif based on the strong effects on peptide affinity of the three NH2-terminal positions and the COOH-terminal residues"]. The 2024 structures reinterpret
this as length-based caliper behaviour rather than sequence reading, but both agree the
termini are what is read; UniProt records
[source: file:human/TAP2/TAP2-uniprot.txt "Binds peptides with free N- and C-termini, the first three and the C-terminal residues being critical."] and
[source: file:human/TAP2/TAP2-uniprot.txt "Typically transports intracellular peptide antigens of 8 to 13 amino acids that arise from cytosolic proteolysis via IFNG-induced immunoproteasome."]

**Energetics.** Reconstituted TAP has a peptide-stimulated ATPase
[source: PMID:11274390 "A TAP-specific ATPase activity was identified that could be stimulated by peptides and blocked by the herpes simplex virus protein ICP47."] with
[source: PMID:11274390 "ATP hydrolysis follows Michaelis-Menten kinetics with a maximal velocity V(max) of 2 micromol/min per mg TAP, corresponding to a turnover number of approximately 5 ATP per second."] The pump is vectorial
[source: PMID:25377891 "TAP works as a molecular diode, translocating peptide substrates against the gradient in a strict unidirectional way"] and the residue that enforces this is the
D-loop Asp674 of TAP1, not a TAP2 residue: the matching TAP2 mutant is normal on its own
[source: PMID:25377891 "the corresponding D-to-A mutation in TAP2 (wt/D638A), affecting the degenerate ATP-binding site I, behaves like wt TAP."] and transport is lost only in the double mutant
[source: file:human/TAP2/TAP2-uniprot.txt "D->A: Inactive in peptide transport when associated with 'A-734' of TAP1."] (UniProt's 'A-734' is residue 674 in the paper and in the TAP1 entry).

**Scaffold role.** TAP2's TMD0 is an autonomous ER domain that recruits tapasin:
[source: PMID:22638925 "Both TMD0TAP1 and TMD0TAP2 co-localized to a large extent with the ER."],
[source: PMID:22638925 "In the absence of coreTAP, each TMD(0) recruits tapasin in a 1:1 stoichiometry."], [source: PMID:16828748 "We found that the N-terminal domains of human TAP1 and TAP2 can independently bind to tapasin, thus providing two separate loading platforms for PLC assembly."] The anchor residue is Asp16
[source: file:human/TAP2/TAP2-uniprot.txt "Inter-subunit salt bridge with TAPBP"],
[source: file:human/TAP2/TAP2-uniprot.txt "D->K: Complete loss of interaction with TAPBP, resulting in impaired PLC assembly and antigen presentation."] UniProt summarises the consequence as
[source: file:human/TAP2/TAP2-uniprot.txt "As a component of the peptide loading complex (PLC), acts as a molecular scaffold essential for peptide-MHCI assembly and antigen presentation"].

## 2. Direction of the heterodimer and tapasin rows (the TAP1 mirror image)

On **TAP1** the row `GO:0046978 TAP1 binding` would be self-referential. On **TAP2** it is
the correct direction, and it is well evidenced:
[source: PMID:1538751 "the protein products of these two genes assemble to form a complex"],
[source: PMID:15518576 "in vivo TAP1-TAP2 heterodimerization was confirmed, no homodimerizations were detected with TAP1 or TAP2"],
[source: PMID:26789246 "Co-expression of TAP1 and TAP2 in Pichia pastoris (Extended Data Fig 1) produced a heterodimer that dissociates readily in detergents."],
[source: file:human/TAP2/TAP2-uniprot.txt "Heterodimer of TAP1 and TAP2 (TAP1-TAP2)"], and IntAct
records fifteen experiments
[source: file:human/TAP2/TAP2-uniprot.txt "Q03519; Q03518: TAP1; NbExp=15;"]. All three
`GO:0046978` rows are ACCEPT, and no scepticism was carried over from TAP1's mirror rows.

Likewise `GO:0046980 tapasin binding`, an ISS from rat Tap2 (`UniProtKB:P36372`), is the
right direction: the donor is a one-to-one ortholog at 79% identity, and the human protein's
own data are stronger than the inference ([source: PMID:12213826 "We show tapasin binding to both TAP1 and TAP2"] plus the TMD0 papers above). ACCEPT.

## 3. The four IBA rows — read against `TAP2-phylo.yaml`

The gene sits at `PTHR24221:SF237` (antigen peptide transporter 2), leaf `PTN002516982`,
depth 25 in a 1769-leaf tree. `just paint-losses human TAP2` reports **no IRD or IKR on this
gene's lineage**, and each of the four rows has `paint_losses_on_path: []`. TAP2 is a seed of
all four nodes, which per `CLAUDE.md` is a marker of experimental grounding on the target, not
circularity, and is never `CIRCULAR_OR_REDUNDANT`.

| Row | Node | Verdict | Why |
|---|---|---|---|
| `GO:0042824` MHC class I peptide loading complex | PTN008609398 (Euteleostomi, 21 leaves) | **ACCEPT** | subfamily-confined node; other seed is a one-to-one ortholog (rat Tap2); 9 steps, 0 duplications; and the human protein's own PLC membership is shown directly |
| `GO:0015440` ABC-type peptide transporter activity | PTN002383780 (Craniata-Tunicata/Euteleostomi duplication, 54 leaves, 4 subfamilies) | **TOO_GENERAL** | sound placement, but one duplication above the TAP1/TAP2/ABCB9 split, so only the shared generic activity is assertable; entailed by the accepted `GO:0015433` |
| `GO:0016020` membrane (`is_active_in`) | PTN002517083 (Archaea-Eukaryota/Eukaryota duplication, 1556 leaves, 136 subfamilies) | **TOO_GENERAL** | 22 steps / 3 duplications above TAP2; the subfamilies below sit in different membranes, so only "membrane" is assertable; entailed by the accepted `GO:0005789` |
| `GO:0055085` transmembrane transport | PTN000657189 (family root, LUCA) | **TOO_GENERAL** | a root node can say nothing narrower; entailed by the accepted `GO:0046967` |

Three points of method, all required by `CLAUDE.md`:

1. **Self-seeding was not treated as weakness.** Each row's summary says
   [source: file:human/TAP2/TAP2-phylo.yaml "TAP2 is itself a seed: its own experimental annotation is among the evidence for the node."] — quoted in the review and read as support.
2. **A propagated row that stops at a general term by construction is never `MODIFY`.** That is
   why all three broad rows are `TOO_GENERAL` rather than refined to the specific child.
3. **`TOO_GENERAL` is a keeping action.** It is not an overrule, so no PAINT-placement argument
   is needed; nevertheless the node facts (including the sentences that cut against a narrower
   reading — self-seeding, seeds on TAP2's own branch, the gene inside the seed clade) are
   quoted on each row and answered in `reason`.

One oddity worth recording but not actioned: the `GO:0042824` node's two seeds
[source: file:human/TAP2/TAP2-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN000657511, a speciation node at Euarchontoglires, covering 6 leaves, 5 steps below the PAINT node; TAP2 is inside that clade."] — i.e. the IBD may be placed five steps
deeper than the seeds strictly require. TAP2 is inside the clade either way, and the claim is
independently proved for the human protein, so this changes nothing for this gene.

Separately: UniProt cross-references Q03519 to `PTHR43394` ("ATP-DEPENDENT PERMEASE MDL1,
MITOCHONDRIAL", SF14) while PAINT places it in `PTHR24221:SF237`. `just paint-losses` reports
"PTHR43394: Q03519 is not a leaf of this tree; losses not checked." This is the
PANTHER-files-vs-UniProt discrepancy `CLAUDE.md` warns about; it is raised as a
`suggested_questions` entry rather than "fixed".

## 4. The eighteen bare `GO:0005515` rows

Policy applied: never `MARK_AS_OVER_ANNOTATED`; `MODIFY` where the cited paper supports an
informative MF; otherwise `REMOVE` as uninformative (which does not deny the interaction).

- **TAP1 (`Q03518`, `Q03518-2`) — 10 rows → MODIFY to `GO:0046978` TAP1 binding.**
  PMIDs 12213826, 16828748, 17055437, 18802093 (×2: IntAct, AgBase), 19201886, 19297616, 26789246, 28514442,
  33961781. Two of these (28514442 BioPlex 2.0, 33961781 BioPlex 3.0) are proteome-scale
  AP-MS surveys that do not name TAP2 anywhere in their cached text; they are cited without a
  quote and the claim rests on the curated
  [source: file:human/TAP2/TAP2-uniprot.txt "Heterodimer of TAP1 and TAP2 (TAP1-TAP2)"] plus the
  IntAct experiment count.
- **Tapasin (`O15533`) — 2 rows → MODIFY to `GO:0046980` tapasin binding.**
  PMIDs 12213826, 19201886.
- **HLA-E (`P13747`) — 1 row → MODIFY to `GO:0023029` MHC class Ib protein binding.**
  [source: PMID:9427624 "HLA-E associates with the transporter associated with antigen processing (TAP) and calreticulin, and that HLA-E expression is TAP-dependent and tapasin-dependent"],
  [source: PMID:9427624 "HLA-E dissociates from TAP upon binding of MHC class I leader sequence peptides"].
- **Viral partners (`Q77CE4` ×4, `P0C739`) — 5 rows → REMOVE.**
  `Q77CE4` is recorded by IntAct and AgBase from each of two papers. The three AgBase rows
  (`TAP2-goa.tsv` lines 54-56) were missing until 2026-12-29 and follow their IntAct twins.
  `projects/ADAPTIVE_IMMUNITY.md` rule 6: "Viral immune evasion is annotated on the viral
  protein. The TAP and LAT inhibitors above get symbiont-mediated suppression terms; the host
  protein gets no term for being targeted." No host-side evasion term was proposed. The
  interactions themselves are not questioned —
  [source: file:human/TAP2/TAP2-uniprot.txt "Q03519; Q77CE4: gN; Xeno; NbExp=2;"],
  [source: file:human/TAP2/TAP2-uniprot.txt "(Microbial infection) Interacts with Epstein-Barr virus BLNF2a."],
  [source: PMID:18802093 "The presence of TAP1 and TAP2 was required for efficient interaction with UL49.5."],
  [source: PMID:19201886 "For interactions of BNLF2a with the HLA class I peptide-loading complex, the presence of TAP2 is essential, whereas tapasin is dispensible."]

## 5. `GO:0002489` — supported, or over-specific?

The term is *antigen processing and presentation of endogenous peptide antigen via MHC class
Ib via ER pathway, TAP-dependent* (IMP, PMID:1538751). Three checks were run.

**(a) Is it redundant with the `GO:0019885` rows?** No. QuickGO ancestors:
`GO:0002489` → `GO:0002488` → `GO:0002476` → `GO:0002428` → `GO:0002475` (class **Ib**
branch), whereas `GO:0019885` → `GO:0002474` (class **I** branch). The two meet only at
`GO:0002483` *antigen processing and presentation of endogenous peptide antigen*. They are
parallel claims, not parent and child, so keeping both is not duplication.

**(b) Is the class Ib claim true of TAP2?** Yes, and on evidence already cited in this file.
The term definition names the HLA-E family explicitly ("Class Ib here refers to non-classical
class I molecules, such as those of the HLA-E gene family"). HLA-E surface expression is
TAP-dependent and HLA-E co-precipitates with TAP [PMID:9427624, quoted above]; HLA-F does the
same [source: PMID:10605026 "HLA-F associates with at least two components of the conventional class I assembly pathway, calreticulin and TAP."]; and UniProt records
[source: file:human/TAP2/TAP2-uniprot.txt "Interacts with non-classical MHCI molecules including HLA-E-B2M and HLA-F-B2M as well as PLC component CALR before the peptide loading"]. TAP2
*performs* the translocation step of this pathway rather than merely being required for it, so
the participation test is satisfied.

**(c) Does the cited reference support it?** Probably not, and this is recorded as a
`source_defects` entry (`WRONG_REFERENCE`, `CHECK`, `SUSPECTED`). PMID:1538751 (1992) assays
assembly of classical class I with β2-microglobulin and presentation of intracellular antigen
[source: PMID:1538751 "Defects in either protein result in the formation of unstable class I molecules and loss of presentation of intracellular antigens."]; TAP-dependence of HLA-E was not shown
until 1998. The full text was not read, so per `CLAUDE.md` this is a `CHECK`-level query with
PMID:9427624 named as a *candidate* replacement, not a confirmed mis-citation — and
emphatically not grounds to remove a row whose claim is independently supported.

**Verdict: ACCEPT**, with `additional_reference_ids` PMID:9427624 and PMID:10605026. No
`decomposed_into` is recorded because this is not a MODIFY and the label is not of the
precomposed "X involved in Y" form (its qualifiers are "via MHC class Ib", "via ER pathway",
"TAP-dependent", all part of one process class).

A comparator observation, raised as a question rather than acted on: QuickGO shows
`GO:0002489` annotated in human to **TAP2 alone** (n=1, IMP). TAP1, which performs the same
step, does not carry it. The asymmetry looks like annotation incompleteness on TAP1 rather
than an error on TAP2 — that gene is being reviewed concurrently and was not touched here.

## 6. Entailment map used for the fourteen `TOO_GENERAL` calls

All relationships below were read from QuickGO `ancestors?relations=is_a,part_of`, not from
memory.

| Broad term (TOO_GENERAL) | Specific term asserted in this review |
|---|---|
| `GO:0015440` ABC-type peptide transporter activity (×2) | `GO:0015433` (ACCEPT ×6) |
| `GO:0140359` ABC-type transporter activity | `GO:0015433` |
| `GO:1904680` peptide transmembrane transporter activity (×2) | `GO:0015433` |
| `GO:0015833` peptide transport (×2) | `GO:0046968` peptide antigen transport (ACCEPT ×2) |
| `GO:0055085` transmembrane transport (×2) | `GO:0046967` cytosol to ER transport (ACCEPT) |
| `GO:0016020` membrane (×4) | `GO:0005789` ER membrane (ACCEPT ×9) |
| `GO:0042287` MHC protein binding | `GO:0023029` MHC class Ib protein binding (KEEP_AS_NON_CORE) |

`GO:0016887` ATP hydrolysis activity was deliberately **not** called too general: it is under
`GO:0016787` hydrolase activity and is *not* among `GO:0015433`'s ancestors, so it is a
separate, informative statement about the chemistry, backed by
[source: file:human/TAP2/TAP2-uniprot.txt "The nucleotide-binding domain (NBD) mediates ATP hydrolysis coupled to peptide translocation."] and the measured ATPase. ACCEPT.

`GO:0002250` adaptive immune response and `GO:0006952` defense response were **not** called too
general either: neither is an ancestor of any term kept here (the antigen-presentation terms
rise to `GO:0002376` immune system process, not to those two), so the `TOO_GENERAL` precondition
— "a more specific term asserted elsewhere already entails it" — fails. Both are
`KEEP_AS_NON_CORE`.

## 7. Locations

- `GO:0005783` **endoplasmic reticulum** (IDA, `GO_REF:0000052`, HPA immunofluorescence):
  **ACCEPT**. Root-organelle policy — the organelle term is informative, never `TOO_GENERAL`,
  never modified to a sub-compartment; and whole-organelle immunofluorescence is exactly an
  assay that cannot resolve further. The ER membrane rows beside it are correct and are
  accepted separately, which is the "add it, don't substitute" pattern the policy asks for.
- `GO:0005789` **ER membrane** (9 rows: EXP, IDA ×2, IEA, TAS ×5): **ACCEPT** throughout.
  Primary evidence is [source: PMID:1589036 "Here we report additional evidence by showing that the transporter complex is located in the endoplasmic reticulum membrane and is probably oriented with its ATP-binding domains in the cytosol."], corroborated by
  [source: PMID:22638925 "Both TMD0TAP1 and TMD0TAP2 co-localized to a large extent with the ER."] and
  [source: PMID:7673167 "By confocal immunofluorescence microscopy, TAP1 when expressed alone or with TAP2 is largely, if not exclusively, localized to the endoplasmic reticulum."] This is not a
  "transit is not residence" case: the ER membrane is where the transport reaction happens.
- `GO:0033116` **ERGIC membrane** (TAS ×3) and `GO:0030670` **phagocytic vesicle membrane**
  (TAS ×1): **KEEP_AS_NON_CORE**. Real but peripheral, and Reactome author statements about a
  dendritic-cell route: [source: Reactome:R-HSA-8863914 "TAP exits the ER in COPII vesicles in association with MHC class I, and that peptide translocation by TAP and binding to class I can occur in post-ER compartments (Ghanem et al. 2010)."] and
  [source: Reactome:R-HSA-8863858 "The SNARE SEC22B localizes to the ER-Golgi intermediate compartment (ERGIC) and interacts with SNARE syntaxin 4 (STX4) on phagosomes (Phgs), mediating the recruitment of subset of ER components including transporter associated with antigen processing (TAP), to phagosomes (Cebrian et al. 2011)."] The 1992 paper's title also places the
  transporters in the cis-Golgi, so the post-ER rows are not implausible. `GO:0033116` is not a
  descendant of `GO:0005789`, so it is a distinct claim and not a `TOO_GENERAL` candidate.

## 8. Comparator check run before declining a `NEW` row

The one `NEW` row that suggested itself was `GO:0002479` *antigen processing and presentation
of exogenous peptide antigen via MHC class I, TAP-dependent* — TAP does perform the
translocation step of cross-presentation, and TAP activity has been measured in cross-presenting
dendritic cells [source: PMID:25656091 "this ultrasensitive method for the first time permits quantification of TAP activity under close to physiological conditions in scarce primary cell subsets such as antigen cross-presenting dendritic cells"].

Per `CLAUDE.md`, the negative result is the fragile one, so the query was first shown able to
return a positive: QuickGO `goId=GO:0019885&taxonId=9606` returns 88 annotations including
TAP1, TAP2, TAPBP, B2M, HLA-A/B/C/E/F/G, ERAP1/2. The same query shape for
`goId=GO:0002479&taxonId=9606` returns **3** annotations, to PSMB10 and IKBKB only, both TAS.
TAP1, TAP2, TAPBP and B2M — every member of the machinery that would do the work — are all
absent. A systematic absence across the whole cohort is a convention, not a twenty-year
oversight, so **no `NEW` row was proposed**; the point is recorded as a `suggested_questions`
entry for the curators instead. No `proposed_new_terms` were needed: every claim this gene
supports has a fitting existing term.

## 9. Polymorphism — not read as function

TAP2 is highly polymorphic
([source: file:human/TAP2/TAP2-uniprot.txt "POLYMORPHISM: 4 common alleles are officially recognized"], plus `TAP2*Bky2` and a dozen rarer alleles, and ten `FT VARIANT` entries). No
allele-specific or disease-association result was read as the gene's own function, and no
association row (Sjögren syndrome, rheumatoid arthritis) was converted into an annotation. The
available functional evidence in fact argues *against* strong allelic effects on specificity:
[source: PMID:8496691 "We find that TAPs consisting either of human subunits, or mouse TAP1 and human TAP2, facilitate the presentation of numerous defined viral peptides to mouse class I-restricted T cells."] — subunits differing in a quarter of their residues are
interchangeable. A proteoliposome comparison of the common alleles is listed under
`suggested_experiments`.

Similarly, complex-level results were not read as TAP2's own activity: that is precisely why
`GO:0015433` appears in `core_functions` as `contributes_to_molecular_function` rather than as
`molecular_function`, and why the `contributes_to` IGI row (PMID:7673167, with TAP1) was graded
on the weaker claim it makes and accepted on that basis
[source: PMID:7673167 "Virus-encoded TAP is rapidly and efficiently assembled (t1/2 of 5 min or less) by cells and does not spontaneously assemble in detergent extracts."],
[source: PMID:12213826 "Two subunits, TAP1 and TAP2, are necessary and sufficient for peptide binding and peptide translocation across the endoplasmic reticulum membrane."]

## 10. Source defects recorded (both `CHECK` / `SUSPECTED`)

1. **`GO:0002489` cites PMID:1538751** → candidate PMID:9427624. See §5(c).
2. **`GO:0005524` ATP binding (IMP) cites PMID:15793001** → candidate PMID:11157746. The cited
   paper reports [source: PMID:15793001 "Inactivation of TAP by UL49.5 involves two events: inhibition of peptide transport through a conformational arrest of the transporter and degradation of TAP by proteasomes."] — conformational arrest and degradation, with no ATP-binding assay in
   the abstract. UniProt attributes the specific block of ATP binding to a different inhibitor:
   [source: file:human/TAP2/TAP2-uniprot.txt "Inhibited by human cytomegalovirus US6 glycoprotein, which binds to the lumenal side of TAP1-TAP2 complex and inhibits peptide translocation by specifically blocking ATP-binding"]. The row is nevertheless **ACCEPT**: ATP binding is
   plainly correct for TAP2 (Walker A at 503–510; 8-azido-ATP photolabelling of both subunits
   [source: PMID:7673167 "The two subunits of the assembled complex present in detergent extracts photolabeled equally with 8-azido-[alpha-32P]ATP."]; and the human mutant BM36.1 maps to this
   domain [source: PMID:1538751 "The molecular defect in a new mutant, BM36.1, is shown to be in the ATP-binding domain of the RING11/PSF2 protein."]). The defect concerns the citation, not the
   claim.

No `WRONG_GENE_PRODUCT`, `WRONG_TERM` or `DELETE_ROW` claim is made anywhere in this review:
every candidate rested on an abstract alone, which `CLAUDE.md` says can support a `CHECK` query
but not a confirmed accusation.

## 11. Local fix

`references[].title` for PMID:8496691 was the stub placeholder `TODO: Fetch title`; it was
filled in verbatim from the cached record (`publications/PMID_8496691.md`, Yewdell et al.,
*J Exp Med* 1993).

## 12. Action histogram

| Action | Rows |
|---|---:|
| ACCEPT | 40 |
| TOO_GENERAL | 14 |
| MODIFY | 13 |
| KEEP_AS_NON_CORE | 7 |
| REMOVE | 5 |
| **Total** | **79** |

Consistency was checked against `src/ai_gene_review/schema/action_consistency.yaml`: every
`TOO_GENERAL` row is an ancestor of an `ACCEPT` or `KEEP_AS_NON_CORE` row (the sanctioned
pattern), the five `REMOVE` rows are all bare `GO:0005515` (the named exception), and no term
carries contradictory actions across its rows. `just validate human TAP2` and
`just validate-quotes` both pass with no blocking error for this gene.
