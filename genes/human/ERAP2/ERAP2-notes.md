# ERAP2 (Q6P179) — curation notes

Reviewer journal for `ERAP2-ai-review.yaml`. Reviewed together with its paralog
`human/ERAP1` (Q9NZ08), because six GOA rows (three on each gene) are the same term
from the same three references and had to reach the same verdict.

## 0. Provenance and limits of the evidence available here

**No provider deep-research file exists for this gene and none could be made:** there is
no provider API key in this container, and a run was attempted and timed out. This notes
file therefore carries the synthesis that a `-deep-research-<provider>.md` file would
normally carry. Nothing here is named `-deep-research-*`.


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

**Every cited publication for ERAP2 is abstract-only** (`full_text_available: false` in
all six `publications/PMID_*.md` entries: 12436109, 12436110, 12799365, 15691326,
15908954, 17088086). That constrains how confident any verdict may be, and in particular
rules out any confident wrong-gene claim — see §3b.

Sources read: `ERAP2-uniprot.txt` (Q6P179), `ERAP2-phylo.yaml` (PANTHER 19.0, PTHR11533
PROTEASE M1 ZINC METALLOPROTEASE, 4 IBA rows), the six cached PMIDs, and the two cached
Reactome entries `reactome/R-HSA-983158.md` and `reactome/R-HSA-983169.md`. GO term
definitions and `is_a` ancestry were checked against the ontology (QuickGO
`services/ontology/go/terms/.../complete` for definitions, and the local
`~/.data/oaklib/go.db` semsql snapshot for direct parents and entailed ancestors) — not
from memory. The `GENE-goa.tsv` was consulted only for `ASSIGNED BY` and date, which is
provenance tracing, and is never cited as support.

## 2. What ERAP2 is

A zinc-dependent M1-family (MEROPS M01.024) aminopeptidase of the oxytocinase subfamily,
made as a single-pass type II membrane protein of the ER with a 20-residue cytosolic
N-terminus, a TM helix at 21–40 and the whole catalytic region (41–960) facing the ER
lumen [source: file:human/ERAP2/ERAP2-uniprot.txt "SUBCELLULAR LOCATION: Endoplasmic reticulum membrane"] [source: file:human/ERAP2/ERAP2-uniprot.txt "Lumenal"] (FT TOPO_DOM 41..960 /note=). It was cloned as leukocyte-derived
arginine aminopeptidase (L-RAP) and described as "the third member of the oxytocinase
subfamily of aminopeptidases" [PMID:12799365 title].

Catalysis: "The predicted L-RAP contains the HEXXH(X)18E zinc-binding motif, which is
characteristic of the M1 family of zinc metallopeptidases" [PMID:12799365]; specificity
"Among various synthetic substrates tested, L-RAP revealed a preference for arginine,
establishing that the enzyme is a novel arginine aminopeptidase with restricted substrate
specificity" [PMID:12799365]. UniProt's curated FUNCTION agrees: "Aminopeptidase that
plays a central role in peptide trimming, a step required for the generation of most HLA
class I-binding peptides" and "Preferentially hydrolyzes the basic residues Arg and Lys"
[file:human/ERAP2/ERAP2-uniprot.txt]. Catalytic residues in Q6P179 numbering: ACT_SITE
371 (proton acceptor, `ECO:0000269|PubMed:22106953`), Zn ligands 370, 374, 393, substrate
contacts 200 and 334–338, transition-state stabiliser 455.

Location of activity: "Immunocytochemical analysis indicates that L-RAP is located in the
lumenal side of the endoplasmic reticulum" [PMID:12799365]. The membrane and lumen claims
are **not** in conflict and both belong in the review: a type II signal-anchored protein
is *in* the ER membrane while its catalytic ectodomain is *in* the ER lumen, which is
where the trimming happens. GO places `GO:0005788` and `GO:0005789` as siblings (neither
is an ancestor of the other; both are under `GO:0005783`), so keeping both says exactly
this and nothing contradictory.

Biological role: it trims N-terminally extended precursors of MHC class I peptides —
"L-RAP cleaved various N-terminal extended precursors to major histocompatibility complex
class I-presented antigenic peptides" [PMID:12799365] — alongside ERAP1, with which it has
complementary specificity: "We show here that one of these, ERAP1, was unable to remove
several N-terminal amino acids that were trimmed efficiently by the second enzyme, ERAP2"
and "This trimming of a longer peptide required the concerted action of both ERAP1 and
ERAP2, both for in vitro digestion and in vivo for cellular antigen presentation"
[PMID:15908954]. Like the rest of the pathway it is IFN-γ inducible: "Interferon
(IFN)-gamma up-regulates the expression of the L-RAP gene" [PMID:15691326].

Heterodimer: "ERAP1 and ERAP2 localized together in vivo and associated physically in
complexes that were most likely heterodimeric" [PMID:15908954]. Note the asymmetry
between the two UniProt records, which I used to grade `GO:1905368` differently on the two
genes: ERAP2 says "Heterodimer with ERAP1." flatly, on two references
[file:human/ERAP2/ERAP2-uniprot.txt], whereas ERAP1 says "Monomer. May also exist as a
heterodimer; with ERAP2." [file:human/ERAP1/ERAP1-uniprot.txt]. So complex membership is
asserted unhedged for ERAP2 and hedged for ERAP1.

## 2b. The common null haplotype

ERAP2 differs from ERAP1 in one way that bears on every process claim: a common haplotype
tagged by rs2248374 abolishes production of full-length ERAP2, so a substantial minority of
people express no ERAP2 protein at all.

**Provenance, resolved.** An earlier draft of this note recorded that this fact came from
the curation brief and could not be verified from anything on disk. That gap has now been
closed properly rather than left standing or quietly dropped. The primary source was located
by PubMed search and verified against the PubMed record — not recalled — and is now cited as
`PMID:20976248` (Andres et al., *PLoS Genetics*, 2010), whose full text is cached. It
supports all three parts of the claim directly:

- the null itself: [source: PMID:20976248 "This analysis revealed that AA-homozygote cells produce only full-length ERAP2 (120 kDa), while BB-homozygote cells produce no detectable ERAP2 protein"];
- why it is common rather than rare: [source: PMID:20976248 "Each haplotype has a frequency around 0.5 in all populations (Figure 2)"], which is what puts homozygous nulls at roughly a
  quarter of people;
- the mechanism and the rs id: [source: PMID:20976248 "rs2248374, which lies within the 5' canonical splice site (Figure 3A)"], the transcript then being degraded by nonsense-mediated decay.

A cautionary note worth keeping for whoever revisits this gene: the first PMID reached for
from memory as the source of this fact was wrong — it resolved to an unrelated shRNA screen —
which is precisely why `CLAUDE.md` forbids asserting identifiers from memory. The three
quotes above are also attached as `findings` on the reference entry, so they are machine-
checked rather than only stated here.

Also on disk, and consistent but much weaker, is UniProt's MISCELLANEOUS note, "Defects in
the expression of this gene may cause improper antigen processing, possibly leading to favor
tumor escape from the immune surveillance" [file:human/ERAP2/ERAP2-uniprot.txt]. Note that
UniProt's POLYMORPHISM section does *not* cover this null haplotype at all: it concerns
ERAP1-ERAP2-LNPEP haplotypes and EBV/HHV-7 DNA load, so it must not be cited for it.

Curatorially the consequence is unchanged: no ERAP2 process claim can be called essential,
and ERAP1 data must not be read onto ERAP2 — roughly a quarter of the population manages
MHC class I presentation without ERAP2 at all.

## 3. The main issue: `GO:0004175` endopeptidase activity (3 EXP rows)

Three rows, `enables GO:0004175 endopeptidase activity`, evidence `EXP`, from
PMID:12436109, PMID:12436110 and PMID:17088086. The identical three rows sit on ERAP1.
All six were **assigned by Reactome on the same date (20200515)**. Two separate problems,
kept separate below.

### 3a. Wrong kind of peptidase — this stands on its own

Verified ontology facts (QuickGO definitions + go.db ancestry, not memory):

| term | definition | direct parent(s) |
|---|---|---|
| `GO:0004175` endopeptidase activity | "Catalysis of the hydrolysis of internal, alpha-peptide bonds in a polypeptide chain." | `GO:0008233` peptidase activity |
| `GO:0008238` exopeptidase activity | "Catalysis of the hydrolysis of a peptide bond not more than three residues from the N- or C-terminus of a polypeptide chain, in a reaction that requires a free N-terminal amino group, C-terminal carboxyl group or both." | `GO:0008233` peptidase activity |
| `GO:0004177` aminopeptidase activity | "Catalysis of the hydrolysis of a single N-terminal amino acid residue from a polypeptide chain." | `GO:0008238` |
| `GO:0008235` metalloexopeptidase activity | metal-mechanism exopeptidase | `GO:0008237`, `GO:0008238` |
| `GO:0070006` metalloaminopeptidase activity | metal-mechanism single-N-terminal-residue hydrolysis | `GO:0004177`, `GO:0008235` |

`GO:0004175` and `GO:0008238` are **direct sibling children of `GO:0008233`**: neither is
an ancestor of the other, `GO:0070006` is not a descendant of `GO:0004175`, and
`GO:0004175` is not a descendant of `GO:0070006` (all four directions checked in go.db's
`entailed_edge`). Their lowest common ancestor is `GO:0008233` peptidase activity, and
their definitions describe mutually exclusive reactions (an internal bond vs. a single
N-terminal residue). So `GO:0004175` is not a broader or deeper way of saying what these
proteins do; it names a different reaction.

The three cited papers assay the exo reaction and in one place argue directly against the
endo one:

- [source: PMID:12436109 "Here, we purified from liver microsomes a lumenal, soluble aminopeptidase that removes NH2-terminal residues from many antigenic precursors."]
- [source: PMID:12436109 "ERAP1 is inhibited by agents that block precursor trimming in ER vesicles and although it trimmed NH2-extended precursors, it spared presented peptides of 8 amino acid and less."] — an endopeptidase cleaves internal bonds and so would not spare an
  8-mer. This is the decisive sentence, and it is in the abstract.
- [source: PMID:12436110 "We found that purified ERAP1 trimmed peptides that were ten residues or longer, but spared eight-residue peptides."]
- [source: PMID:17088086 "These peptides are generated by proteolysis of intracellular polypeptides by the proteasome in the cytoplasm and then in the endoplasmic reticulum (ER) by the ER aminopeptidase associated with antigen processing (ERAAP)."]

And the UniProt records of both genes open their FUNCTION with "Aminopeptidase that plays
a central role in peptide trimming" [file:human/ERAP2/ERAP2-uniprot.txt].

EC corroboration, which is what CLAUDE.md's `ec_class_consistency` check would see: the GO
term `GO:0004175` carries the cross-reference `EC:3.4.99.-`, while `GO:0004177` carries
`EC:3.4.11.-` (plus 3.4.11.1/5/6/9/21/22); UniProt gives `EC=3.4.11.-` for Q6P179 and for
Q9NZ08. The asserted term therefore sits in a different EC class from the one on the
protein, and the proposed correction sits in exactly the right one. (Read from the go.db
`oio:hasDbXref` statements; this is a database fact, not a quote, so it is argued in
`reason` rather than cited in `supported_by`.)

**Mechanism of the defect, which the same xref table makes visible:** `GO:0004175`'s xref
list contains `Reactome:R-HSA-983158` — which is "Trimming of peptides in ER", the very
event cited as the TAS reference for the ER-lumen rows on both genes. So Reactome maps the
catalyst activity of its ER peptide-trimming event to endopeptidase activity, and the six
GAF rows are that mapping's emission onto the event's catalyst members. That identifies
both the responsible resource (REACTOME, the `ASSIGNED BY` group) and the single place a
fix would land.

**Verdict: `REMOVE` on all three rows, on both genes**, with a `WRONG_TERM` source defect,
`resource: REACTOME`, `requested_change: REPOINT`, `corrected_value: GO:0004177`
(aminopeptidase activity — the minimal correct term, matching both the papers' wording and
the recorded EC class; `GO:0070006` metalloaminopeptidase activity is the more specific
option and both genes already carry it by IBA). Confidence `CONFIRMED`: the claim does not
depend on the unread full text, because what settles it is the asserted term's own
definition and placement against the reaction these abstracts describe, plus the UniProt
record — exactly the "it could not be overturned by the unread part" case in CLAUDE.md.
`GO:0004175` is an ancestor of nothing this review keeps, so the REMOVE raises no
action-consistency conflict.

### 3b. Is this even ERAP2's paper? — at most a `SUSPECTED` `CHECK`

All three titles foreground ERAP1/ERAAP, and ERAP2 appears in none of the three abstracts.
That is *not* licence for a wrong-gene claim: CLAUDE.md is explicit that a title
foregrounding one paralog does not establish mis-attribution, because the full text may
also assay the other, and all three are abstract-only here. Two further considerations cut
against a wrong-gene reading:

- Reactome's own cached summary names the catalyst generically — "These longer peptides are
  further trimmed at their N-termini by the ER-associated aminopeptidase (ERAP)"
  [Reactome:R-HSA-983158] — consistent with a catalyst *set* covering both paralogs. ERAP2
  is a legitimate member of that set: it does trim N-terminally extended MHC-I precursors
  [PMID:12799365].
- The same three rows were emitted to both paralogs on one date. Per CLAUDE.md, a row made
  the same day across a family is deliberate practice, not a slip.

So for ERAP2 this is recorded as a second, separate source defect: `WRONG_REFERENCE`,
`confidence: SUSPECTED`, `requested_change: CHECK`, no `corrected_value` asserted (the
ERAP2-specific references for N-terminal trimming are PMID:12799365 and PMID:15908954, but
whether the three ERAP1 papers also assay ERAP2 cannot be settled from abstracts). It is
*not* a reason to remove anything — 3a already is.

## 4. The paralog-seeded IBA rows

`ERAP2-phylo.yaml` reports four IBA rows. None is overruled, so no `summary` quote is
required (and none is given: the rule attaches to `REMOVE`/`MARK_AS_OVER_ANNOTATED`).
Reading of each:

- **`GO:0006508` proteolysis**, IBD node PTN000164251, a speciation node at
  Archaea-Eukaryota with 552 leaves / 101 species / 28 subfamilies. ERAP2 is 17 steps
  below it across 3 duplications; all 9 seeds sit in one branch (PTN008972452) and
  `target_in_seed_clade: true`. By the tree every seed is a paralog of ERAP2 and the
  nearest is ERAP1 itself (Q9NZ08, 54% identity). The claim is true and the placement is
  sound; a paralog-only seed set is not fatal, because the claim is about where in the
  family the function arose, not about pairwise similarity. **KEEP_AS_NON_CORE**, not
  `TOO_GENERAL`: the `TOO_GENERAL` test requires a more specific term asserted elsewhere
  in *this* review that entails it, and nothing on ERAP2 is a descendant of `GO:0006508`
  (checked: `GO:0043171` peptide catabolic process is *not* under proteolysis — it is under
  `GO:0006518` peptide metabolic process and `GO:0009056` catabolic process). ERAP1 differs
  here only because ERAP1 carries `GO:0006509` (a true descendant), and even there I kept
  the parent rather than calling it uninformative, so both genes read the same.
  Also not `MODIFY`: a propagated row stops at a general term by construction, and the gene
  already carries `GO:0043171` on its own row, so a repoint would duplicate it. (Note: the
  paralog `human/LNPEP` review does MODIFY this same row to `GO:0043171`; the difference is
  that LNPEP has no `GO:0043171` row of its own.)
- **`GO:0070006` metalloaminopeptidase activity**, IBD node PTN000164250, speciation at
  LUCA, 569 leaves; ERAP2 19 steps below across 3 duplications **and 1 horizontal-transfer
  node**; all 5 seeds are paralogs, the nearest being Q07075 (ENPEP) at 37% identity, and
  ERAP2 is inside the clade the seeds span. A LUCA placement with paralog-only seeds is the
  shape that most invites suspicion, and it survives it here: this is the one assertion of
  the family that is independently and directly established on ERAP2 itself (arginine
  aminopeptidase activity, HEXXH zinc motif, zinc ligands in the crystal structure), so the
  ancestral placement is corroborated rather than merely inherited. **ACCEPT**, and it is
  the most specific MF term on the gene — nothing in the row set is a descendant of it —
  so it is the `core_functions.molecular_function`.
- **`GO:0043171` peptide catabolic process**, same LUCA node, same 5 paralog seeds.
  **ACCEPT**: it describes the chemistry ERAP2 performs on its substrates, is not entailed
  by anything else kept, and nothing on the gene is more specific.
- **`GO:0005788` endoplasmic reticulum lumen**, `is_active_in`, IBD node PTN002609769, a
  speciation node at Euteleostomi with 12 leaves in 11 species and 1 subfamily; ERAP2 is 6
  steps below, 0 duplications, and is **itself the sole seed**. Per CLAUDE.md and the
  skill, self-seeding is expected and is a *marker that experimental grounding exists on
  the target*, never `CIRCULAR_OR_REDUNDANT`; and a short donor list is not weak support,
  because the IBD is a judgement about node placement made with the whole tree in view.
  Here the grounding is PMID:12799365's immunocytochemistry, and the IBA adds the claim
  that the lumenal site of action is inherited across Euteleostomi rather than
  human-specific. **ACCEPT**.

## 5. Row-by-row decisions (summary)

| term | rows | action |
|---|---|---|
| `GO:0002474` antigen processing/presentation via MHC-I | IDA, TAS | ACCEPT (core process) |
| `GO:0004175` endopeptidase activity | 3 × EXP | **REMOVE** (§3) |
| `GO:0004177` aminopeptidase activity | IDA, IEA | ACCEPT |
| `GO:0005515` protein binding (partner Q9NZ08) | IPI | MODIFY → `GO:1905368` |
| `GO:0005737` cytoplasm | IEA (ARBA) | TOO_GENERAL (§6) |
| `GO:0005783` endoplasmic reticulum | IDA | ACCEPT (root-organelle policy) |
| `GO:0005788` ER lumen | IBA, IDA, 2 × TAS | ACCEPT |
| `GO:0005789` ER membrane | IEA (SubCell) | ACCEPT |
| `GO:0006508` proteolysis | IBA, IEA | KEEP_AS_NON_CORE |
| `GO:0008217` regulation of blood pressure | IEA (ARBA), TAS | KEEP_AS_NON_CORE (§7) |
| `GO:0008237` metallopeptidase activity | IDA, IEA | ACCEPT |
| `GO:0008270` zinc ion binding | IEA, TAS | ACCEPT |
| `GO:0019885` endogenous peptide antigen via MHC-I | IEA (ARBA), TAS | ACCEPT |
| `GO:0043171` peptide catabolic process | IBA | ACCEPT |
| `GO:0070006` metalloaminopeptidase activity | IBA | ACCEPT (core MF) |
| `GO:1905368` peptidase complex | IDA, IEA (ARBA) | ACCEPT |

Total 29. Histogram: ACCEPT 20, KEEP_AS_NON_CORE 4, REMOVE 3, MODIFY 1, TOO_GENERAL 1.

## 6. Cytoplasm

`GO:0005737` is an IEA row whose only supporting entity is `ARBA:ARBA00026971`. Under the
eukaryote cytoplasm policy it can never be ACCEPTed and, being propagated, is never
`MODIFY` (it stops at cytoplasm by construction). It *is* `TOO_GENERAL`, because this
review asserts `located_in GO:0005783` endoplasmic reticulum, which GO places under
cytoplasm (checked in `entailed_edge`), with the same `located_in` qualifier — so the
cytoplasm row adds nothing. Cytoplasm is not named in `core_functions.locations`. The ARBA
text itself is not quoted: quoting an ARBA statement to support an ARBA row is circular,
so the row is supported from the primary localisation evidence instead.

## 7. Blood pressure

Two rows: IEA (ARBA) and TAS on PMID:12799365. Unlike CLAUDE.md's worked AGT case, ERAP2
is the **protease**, not the substrate, so the participation test is satisfied: it performs
the chemistry on a vasoactive peptide — "In addition to natural hormones such as
angiotensin III and kallidin, L-RAP cleaved various N-terminal extended precursors to
major histocompatibility complex class I-presented antigenic peptides" [PMID:12799365].
That earns `KEEP_AS_NON_CORE`, not ACCEPT and not removal: the only evidence is in vitro
cleavage of angiotensin III and kallidin, the cited abstract does not itself state a
blood-pressure conclusion for L-RAP (so the TAS rests on an author statement elsewhere in
the paper, which is legitimate for TAS but unverifiable here), there is no in vivo or
tissue evidence as there is for ERAP1's kidney cortex, and the common null haplotype (§2b)
means the role cannot be essential. ERAP1's three rows get the same action for the same
reason, so the pair reads consistently.

## 8. Not proposed

No `NEW` rows. The only candidate the organelle policy would push for — a sub-compartment
term beside the ER root — is already present twice over (`GO:0005788` lumen with IBA + IDA
+ 2 TAS, and `GO:0005789` membrane by SubCell mapping), so there is nothing to add and the
"add it, don't substitute" instruction is already satisfied. No process term passed the
participation test that is not already annotated. No `proposed_new_terms`: GO has terms
for everything asserted here. No `knowledge_gaps` entries: the open questions below are
answerable by experiment and are recorded as `suggested_questions` /
`suggested_experiments`, and nothing here is a BIOLOGY-grade void of the kind that slot is
for.
