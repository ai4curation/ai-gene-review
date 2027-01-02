# TICAM2 (TRAM, Q86XR7) — reviewer notes

Journal for the GO annotation review of human TICAM2. 78 GOA rows (79 GOA lines; the
two `GO:0060090` IDA lines from PMID:28630139 collapse to one row). Provenance is given
inline as `[source: PMID:xxxxx "<verbatim text>"]`; every quote below was checked against the
cached `publications/PMID_*.md` entry (allowing for the hard line wraps in the cached
abstract blocks).

## 1. What the protein is

TRAM is the fourth TIR-domain adaptor of the Toll-like receptor system and the only one
that is a dedicated *sorting* adaptor for TLR4. Its own TIR domain (residues 73-229)
binds the TLR4 TIR dimer and, after TRAM self-association, presents the surface that
recruits TICAM1/TRIF, which is the signalling adaptor proper. TICAM1 cannot engage TLR4
directly, which is precisely why TRAM exists:
[source: PMID:14519765 "TICAM-1/TRIF was identified as an adapter that facilitates activation of IRF-3 followed by expression of interferon (IFN)-beta genes in TLR3 signaling, but TICAM-1 does not directly bind TLR4."] and
[source: PMID:14519765 "we report the identification of a novel adapter, TICAM-2, that physically bridges TLR4 and TICAM-1 and functionally transmits LPS-TLR4 signaling to TICAM-1, which in turn activates IRF-3."]

TRAM itself has essentially no signalling output on its own, which is the signature of an
adaptor rather than an effector:
[source: PMID:14519765 "However, TICAM-2 per se exhibited minimal ability to activate NF-kappaB and the IFN-beta promoter."]

**TRAM binds no ligand.** It is a cytosolic-face, N-myristoylated peripheral membrane
protein with a single TIR domain and no extracellular region, no LRR ectodomain and no
lipid-binding pocket. LPS recognition is done by LBP/CD14/LY96(MD-2)/TLR4. Nothing in the
GOA set gives TICAM2 a ligand-binding or receptor activity (see §4).

## 2. TLR4 versus TLR3 — the specificity question

This is the point on which TRAM differs from its paralog TICAM1/TRIF, and the project
asked for it explicitly. The evidence is unambiguous and primary:

- [source: PMID:16603631 "TRAM functions exclusively in the TLR4 pathway."]
- [source: PMID:14517278 "Dominant negative and siRNA studies performed here demonstrate that TRIF functions downstream of both the TLR3 (dsRNA) and TLR4 (LPS) signaling pathways, whereas the function of TRAM is restricted to the TLR4 pathway."]
- The direct loss-of-function contrast, from the same paper's Results:
  [source: PMID:14517278 "In striking contrast to LPS, when the TLR3-mediated response to dsRNA was analyzed, the TRAM siRNA duplexes had no inhibitory effect on the dsRNA response, whereas TRIF siRNA duplexes inhibited dsRNA-dependent RANTES induction, in agreement with published reports (13)."]
- And the binding contrast:
  [source: PMID:14517278 "These experiments indicated that TRAM interacts with TLR4 but not with TLR3 (Fig. 6 c), one more indication of the specificity of TRAM for the TLR4 pathway."]

Consequence for curation: `GO:0035666 TRIF-dependent toll-like receptor signaling pathway`
is the branch-level parent that covers both the TLR3 arm (TRIF alone) and the TLR4 arm
(TRAM then TRIF). It is *true* of TRAM but it is imprecise in exactly the dimension that
matters here — which TLR. Its TLR4 child `GO:0035667 TRIF-dependent toll-like receptor 4
signaling pathway` is the supported term, and TICAM2 already carries it (NAS row). So both
`GO:0035666` rows (IBA and InterPro IEA) are **MODIFY → GO:0035667**, not ACCEPT, and not
REMOVE: the claim is not false, only loose.

Ontology check (QuickGO, live, 2026-12-29): `GO:0035669` TRAM-dependent TLR4 signaling
pathway is **not** a descendant of `GO:0035667`; its ancestors are `GO:0035668`
TRAM-dependent toll-like receptor signaling pathway and `GO:0034142` toll-like receptor 4
signaling pathway. `GO:0035667` and `GO:0035669` are therefore parallel assertions about
the same step, not parent and child, and keeping both is not redundancy.

## 3. The fly Toll-pathway leakage check (the project's known failure mode)

The project has documented `GO:0008063 Toll signaling pathway` — defined by the
*Drosophila* receptor Toll, not by vertebrate TLRs — leaking onto human MYD88 and IRAK4
by phylogenetic inference (`genes/human/MYD88`, `genes/human/IRAK4`, both resolved as
MODIFY to `GO:0002755`). TICAM2 is a TIR adaptor in the same system, so every propagated
row was screened.

Result: **TICAM2 carries no fly Toll-pathway row.** Enumerated explicitly:

- The five IBA rows are `GO:0005768` endosome, `GO:0032481` positive regulation of type I
  interferon production, `GO:0035591` signaling adaptor activity, `GO:0035666`
  TRIF-dependent toll-like receptor signaling pathway and `GO:0043123` positive regulation
  of canonical NF-kappaB signal transduction. None is Toll-specific, and none has a
  *Drosophila* (`FB:`) seed — the seed set across all five rows is mouse Ticam2
  (`MGI:MGI:3040056`), mouse Ticam1 (`MGI:MGI:2147032`), human TICAM1
  (`UniProtKB:Q8IUC6`), zebrafish ticam1 (`ZFIN:ZDB-GENE-040219-2`) and TICAM2 itself.
- The reason is structural, and the phylo extract states it: the PAINT family is
  PTHR47230, whose root node sits at Euteleostomi, not at Bilateria —
  [source: file:human/TICAM2/TICAM2-phylo.yaml "GO:0035666 (TRIF-dependent toll-like receptor signaling pathway): PAINT node PTN002932982 is the family root, a speciation node at Euteleostomi, with 33 leaves in 20 species and 2 subfamilies."] A family that begins in
  bony vertebrates has no fly member to seed a Toll term from. TICAM1/TICAM2 are a
  vertebrate innovation; MYD88 and IRAK4 are not, which is why they were exposed and
  TICAM2 is not.
- The 14 IEA rows were screened the same way. The InterPro mappings are IPR000157
  (TIR_dom) → `GO:0007165` signal transduction and IPR046946 (TCAM1/2) → `GO:0035666`;
  neither maps to a Toll term. The UniProt-SubCell rows are all locations, and the ARBA
  rows are `GO:0005769`, `GO:0006909`, `GO:0051707`, `GO:0071651`, `GO:2000494` — none
  Toll-specific.

## 4. Ligand-specificity leakage check

The project also found LPS and lipopeptide *receptor* terms spread onto TLR partners that
bind no such ligand. Screened every row for a ligand-binding or receptor activity, and for
a process term presupposing direct ligand recognition:

- No `GO:0001530` lipopolysaccharide binding, no `GO:0004888`/`GO:0038023` receptor
  activity, no lipopeptide or lipoteichoic-acid term anywhere in the 78 rows. The only
  molecular-function rows are `GO:0005515` (9×), `GO:0035591` and `GO:0060090` — all
  binding/adaptor terms, which is correct for an adaptor.
- Two rows name LPS: `GO:0031663 lipopolysaccharide-mediated signaling pathway` (NAS) and
  `GO:0071222 cellular response to lipopolysaccharide` (IMP). Both were checked against
  their definitions (QuickGO, live): `GO:0031663` is "The series of molecular signals
  initiated by the binding of a lipopolysaccharide (LPS) to a receptor on the surface of a
  target cell, and ending with the regulation of a downstream cellular process, e.g.
  transcription." — the *pathway*, not the recognition event. Neither term asserts that
  TICAM2 touches LPS; both are downstream-participation terms, and TRAM does participate.
  Kept.
- `GO:0035662 Toll-like receptor 4 binding` is proposed as a MODIFY target on three bare
  protein-binding rows. That is receptor *binding by* TRAM from the cytosolic side, which
  is exactly what the data show, and is not a ligand-specificity claim.

## 5. Phylogeny (read before touching any IBA row)

`just phylo` output read in full; `just paint-losses human TICAM2` run on 2026-12-29 and
reports "No IRD or IKR loss on this gene's lineage", so there is no
`propagation_review.paint_losses` to record on any row and no kept row sits under a PAINT
loss.

Family PTHR47230 holds two subfamilies: SF1 = TICAM1 (20 leaves) and SF2 = TICAM2
(13 leaves). TICAM2 is `PTHR47230:SF2`, leaf PTN002504098, 9 steps below the root node
PTN002932982 across one duplication. Row by row:

- `GO:0005768` endosome — [source: file:human/TICAM2/TICAM2-phylo.yaml "TICAM2 is itself a seed: its own experimental annotation is among the evidence for the node."] with
  `self_seed: true`, `target_in_seed_clade: true`, and mouse Ticam2 as a one-to-one
  ortholog at 80% identity. As strong as an IBA gets. Note that TICAM2's appearing among
  its own seeds is the expected marker of experimental grounding on the target, never
  circularity, so no source is marked `CIRCULAR_OR_REDUNDANT` anywhere in this review.
- `GO:0032481` positive regulation of type I interferon production — also `self_seed: true`
  and `target_in_seed_clade: true`, seeds bracketing the node in both branches. ACCEPT.
- `GO:0043123` positive regulation of canonical NF-kappaB — not self-seeded, but
  `target_in_seed_clade: true`. ACCEPT.
- `GO:0035591` signaling adaptor activity — the seed set is a single mouse Ticam1
  (`MGI:MGI:2147032`), a paralog, and
  [source: file:human/TICAM2/TICAM2-phylo.yaml "The single seed leaf PTN002932990 is 9 steps below the PAINT node. By the tree the seed is a paralog of TICAM2."] A one-seed list is **not**
  weak support (CLAUDE.md), and the claim is the one thing both subfamilies unarguably
  share: being a non-catalytic TIR adaptor. ACCEPT, with the reasoning recorded.
- `GO:0035666` — the seeds are mouse and human TICAM1 only, i.e. both in the paralog
  subfamily, and [source: file:human/TICAM2/TICAM2-phylo.yaml "They all sit in one branch below the node: their common ancestor is PTN002932985, a speciation node at Euarchontoglires, covering 6 leaves, 7 steps below the PAINT node; TICAM2 is outside that clade."] The
  duplication that separates SF1 from SF2 is where the TLR3-versus-TLR4 division of labour
  arose, so this is the one row where the node's scope is looser than the gene's biology.
  Hence MODIFY, not ACCEPT. I am not removing it: the gene does act in a TRIF-dependent TLR
  pathway, so the node placement is right; only its breadth is wrong for SF2.

## 6. Localisation

- **Plasma membrane** is genuine and mechanistic, not incidental:
  [source: PMID:16603631 "Here we show by confocal microscopy that TRAM is localized in the plasma membrane and the Golgi apparatus, where it colocalizes with TLR4."] and
  [source: PMID:16603631 "Membrane localization of TRAM is the result of myristoylation because mutation of a predicted myristoylation site in TRAM (TRAM-G2A) brought about dissociation of TRAM from the membrane and its relocation to the cytosol."] The G2A mutant is also
  non-functional, tying the location to the activity.
- **Early endosome / endosome membrane** is where the TRIF-dependent signal actually fires:
  [source: PMID:19412184 "Toll-like receptor 4 (TLR4) signals the induction of transcription factor IRF3-dependent genes from the early endosome via the adaptor TRAM."] and
  [source: PMID:28630139 "Endosomal localization of TICAM-2 is essential for TLR4-mediated type I interferon-inducing signal from the endosome."]
- **Late endosome membrane** is real but regulatory — it is where the inhibitory TAG isoform
  meets isoform 1: [source: PMID:19412184 "After stimulation with lipopolysaccharide, TRAM and TAG localized to late endosomes positive for the GTPase Rab7a."] Non-core.
- **Golgi apparatus** rests on the same confocal work as the plasma-membrane claim
  (PMID:16603631, quoted above) — a root organelle term with a primary-literature basis, so
  the row is kept, but peripheral to the signalling step. Non-core.
- **Endoplasmic reticulum** does not survive scrutiny. TRAM has no signal peptide and no
  transmembrane segment (UniProt features: one disordered region, one TIR domain, an
  N-myristoyl glycine), so it is synthesised on free ribosomes and never enters the ER
  lumen — there is not even transit to mistake for residence. UniProt's `CC SUBCELLULAR
  LOCATION` lists "Endoplasmic reticulum" for isoform 1 with **no** `ECO:0000269` evidence
  tag, unlike Cytoplasm, Cell membrane and phagocytic cup on the same line, and the deep
  research reached the same conclusion
  [source: file:human/TICAM2/TICAM2-deep-research-claude-code.md "Listed in UniProt; no functional evidence found"]. The likely source is isoform 2 (TAG), whose `VSP_047437` N-terminus is a
  TMED7-derived GOLD domain beginning
  `MPRPGSAQRWAAVAGRWGCRLLALLLLVPGPGGAS` — a textbook signal peptide — and which UniProt
  does list as ER-localised. Under the repo's ER policy ("transit is not residence"; a
  synthesis row with no direct evidence on the gene is `MARK_AS_OVER_ANNOTATED`) the row is
  marked over-annotated. No ER membrane row is proposed.
- **Cytoplasm** is never a core location in a eukaryote (repo policy). Both `GO:0005737`
  rows are `located_in`, and the review asserts `located_in` cytosol plus `is_active_in`
  endosome/endosome membrane, which entail them, so both are `TOO_GENERAL`.
- **Cytosol** exists as a regulated pool, not a site of action: PTPN4
  [source: PMID:25825441 "inhibits tyrosine phosphorylation and subsequent cytoplasm translocation of TRAM"], and
  phospho-Ser16 depletes TRAM from the membrane. The deep research puts it well
  [source: file:human/TICAM2/TICAM2-deep-research-claude-code.md "reported mainly for G2A mutants or after phosphorylation. It is better seen as a regulated or non-functional pool than as the main site of action."] Kept non-core; not in `core_functions.locations`.

## 7. Secondary roles, and how far they were trusted

- **TLR2 → IRF7 (type I IFN).** Solid and, importantly, demonstrated in human cells
  (HEK293-TLR2 with TRAM siRNA) as well as in TRAM-deficient mouse macrophages:
  [source: PMID:25385819 "This demonstrated a role for Mal in both NF-κB and IRF7 activation by TLR2 (Fig. 4A, B), while TRAM was required for TLR2-stimulated IRF7 but not NF-κB activation."], [source: PMID:25385819 "TRAM interacted with both TLR2 and MyD88, consistent with the notion that it acts as a bridging adaptor to link TLR2 and MyD88, as well as a sorting adaptor to facilitate TLR2 and MyD88 locating at the endosome."] and
  [source: PMID:25385819 "Thus TRAM acts as a sorting adaptor not only for TLR4, but also for TLR2, to facilitate signaling to IRF7 at the endosome, which explains how TLR2 is capable of causing type I IFN induction in response to both viral and bacterial pathogens."] This is
  curated into UniProt's FUNCTION with `ECO:0000269`. GOA has no TLR2 term, so this is the
  one `NEW` row proposed (see §8).
- **IL-18 signalling.** One study, human knockdown plus mouse Th1 cells:
  [source: PMID:22685567 "These findings suggest that TRAM serves as the sorting adaptor for MyD88 in IL-18 signaling, which then facilitates the signal transduction."] Kept non-core on
  both `GO:2000494` rows; the deep research rates it
  [source: file:human/TICAM2/TICAM2-deep-research-claude-code.md "Low to moderate ... Essentially one study."]
- **Phagocytosis of Gram-negative bacteria.** Human primary macrophages and THP-1, largely
  one group: [source: PMID:30883606 "We observed that silencing of TRAM in fact reduced the uptake of both heat-killed S. aureus and E. coli in primary human macrophages, and both heat-killed and live bacteria in THP-1 cells."] and the cup localisation
  [source: PMID:30883606 "These data suggest that TRAM and FIP2 are rapidly recruited to F-actin foci positive phagocytic cups containing E. coli."] Both process rows and both
  phagocytic-cup rows kept non-core.
- **IL-1 receptor signalling** (the original "TIRP" claim, PMID:12721283) is *not* treated
  as established: it rests on overexpression and a dominant negative, and TRAM-deficient
  mice have no IL-1 defect. No row asserts it, and none was added.
- **CCL5/RANTES output** is well grounded through the PKCε axis
  [source: PMID:16757566 "Activation of IFN regulatory factor 3 and induction of the chemokine RANTES, which are both TRAM-dependent, were attenuated in PKCepsilon-deficient cells."]
  and through TAG knockdown in human PBMCs [source: PMID:19412184 "Knockdown of TAG with small interfering RNA enhanced induction of the chemokine CCL5 (RANTES), but not of interleukin 8, by lipopolysaccharide in human peripheral blood mononuclear cells."] Kept, non-core:
  one cytokine output among several downstream of the same IRF3 step that `GO:0032481`
  already carries as core.

## 8. The single NEW row, and its two tests

Proposed: `GO:0034134 toll-like receptor 2 signaling pathway`, IMP, PMID:25385819.

**Participation.** The step TRAM performs is the sorting step itself: it binds TLR2, binds
MyD88, and is required for MyD88 to reach the endosome, without which IRF7 is not activated.
That is TRAM doing the work, not TRAM being needed by work someone else does — the
distinction CLAUDE.md insists on. The quotes in §7 establish each half.

**Comparator check.** Query run against QuickGO, 2026-12-29:

```
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0034134&goUsage=exact&taxonId=9606&limit=100
```

It returned `numberOfHits: 19` — so the query shape returns positives and a negative from it
would be interpretable, which is the precaution the GZMB failure taught. Among the hits:
IRAK1 (IMP PMID:10383454, IBA, IEA), RIPK2 (IDA PMID:11894098), LGALS9 (IDA PMID:16116184),
TLR2 (IDA PMID:17128265), PIK3AP1 (ISS, IEA), TNIP2 (ISS, IBA, IEA). So receptor-specific
TLR2-pathway terms are not reserved for the receptor; downstream adaptors and scaffolds
carry them.

Same-role comparators, read from their own GOA files in this repo: TIRAP/Mal — the other
TLR sorting adaptor — carries `GO:0034137` positive regulation of toll-like receptor 2
signaling pathway (IMP), `GO:0038123` toll-like receptor TLR1:TLR2 signaling pathway (IDA)
and `GO:0035663` Toll-like receptor 2 binding (IPI, IBA); MYD88 — the signalling adaptor
TRAM sorts here — carries receptor-specific pathway terms for TLR4, TLR5, TLR8, TLR9 and
TLR6:TLR2. The convention for TIR adaptors is therefore to annotate the receptor-specific
pathway, and TRAM's absence from it is a gap rather than a convention I had failed to see.

Not proposed, deliberately: `GO:0035663` Toll-like receptor 2 binding (the TLR2 interaction
is real but adding both it and the pathway term over-annotates a single result);
`GO:0005789`/`GO:0098554` ER membrane (see §6); any myddosome-maturation term from the 2026
Nature report, which the deep research itself calls
[source: file:human/TICAM2/TICAM2-deep-research-claude-code.md "too new to treat as settled"] and which
I could not read.

## 9. Protein-binding rows (9 × `GO:0005515`)

Policy applied exactly: MODIFY where the cited paper supports an informative term, REMOVE as
uninformative otherwise (removal never disputes the interaction), UNDECIDED if unadjudicable.

| Partner | Reference | Action |
|---|---|---|
| TLR4 (O00206) | PMID:17258210 MAPPIT | MODIFY → `GO:0035662` |
| TLR4 (O00206) | PMID:21829704 | MODIFY → `GO:0035662` |
| TLR4 (O00206) | PMID:21903422 | MODIFY → `GO:0035662` |
| TICAM1 (Q8IUC6) | PMID:25736436 | MODIFY → `GO:0035591` |
| RAB11FIP2 (Q7L804) | PMID:30883606 | MODIFY → `GO:0035591` |
| SARM1 (Q6SZW1) | PMID:17258210 | REMOVE |
| SARM1 (Q6SZW1) | PMID:26592460 | REMOVE |
| MEOX2 (P50222) | PMID:25416956 | REMOVE |
| NTAQ1 (Q96HA8) | PMID:32296183 | REMOVE |

PMID:21829704 is the strongest of the three TLR4 rows because its full text assays TRAM
directly: [source: PMID:21829704 "tags of TLR4 and RAGE followed by Western blot analysis showed that RAGE was co-precipitated with TIRAP, MyD88 and IRAK-4, while TLR4 was co-precipitated with TRAM in addition to the three proteins only when the receptors were activated by the ligands (Figure 4A and S5B)."] The two SARM1 rows and the two large-scale-interactome rows
are removed as uninformative, not as false; note the cached PMID:26592460 entry is
abstract-only, so its reason says only that no specific function can be derived, and makes
no claim about the gene the curator read.

## 10. Source defect recorded

`PMID:28630139` (Funami et al. 2017, *Biochem Soc Trans*) carries four GOA rows with the
experimental code **IDA** — `GO:0005768`, `GO:0010008`, `GO:0034142` and `GO:0060090` — but
the cached record is `publication_type: REVIEW` / `pubmed_publication_types: [Journal
Article, Review]`. A review article normally supports TAS, not IDA. The abstract does
contain first-person statements about the authors' own mapping work ("Additionally, we have
identified two acidic amino acids, D91/E92, as a functional motif..."), and the full text is
not cached, so this is recorded as a `WRONG_EVIDENCE_CODE` defect at `PROBABLE` confidence
with `requested_change: CHECK`, not as a reason to disturb the claims — each of the four
claims is independently true and is kept. The deep research flagged the same thing
[source: file:human/TICAM2/TICAM2-deep-research-claude-code.md "Experimental claims citing it may be better traced to the primary papers."]

## 11. Support pass (second reading of every quote)

Quote-checking tooling only asks whether the text appears in the source, so after the rows
were written I re-read every `supporting_text` against the sentence it sits under and asked
whether it *establishes* that sentence. `just validate human TICAM2` and
`uv run python -m ai_gene_review.validation.quote_check genes/human/TICAM2/TICAM2-ai-review.yaml`
both pass (176 quotes verified, 0 not found), which is exactly why the re-reading was done
separately.

Repointed while writing the rows:

- The plasma-membrane rows initially leaned on UniProt's "Localized to the plasma membrane
  as a result of myristoylation." — a curated restatement of the location. Repointed to the
  primary confocal result, PMID:16603631, which shows the localisation and its G2A dependence.
- The `GO:0071651` CCL5 row initially cited UniProt's `FT MUTAGEN` note on Pro-116
  [source: file:human/TICAM2/TICAM2-uniprot.txt "Significant loss of RANTES-inducing activity"], which establishes that a dimerisation
  mutant loses the output but not the *sign* of TRAM's contribution in wild-type cells.
  Repointed to PMID:16757566 and PMID:19412184, which establish the positive sign directly.
- The `GO:0035667` NAS row's first candidate quote was the PMID:25385819 title, which names
  TLR2 only. Repointed to that paper's TLR4 sentence, which is the author statement the NAS
  actually rests on.
- The `GO:0031902` late-endosome-membrane row initially cited UniProt's untagged
  "Late endosome membrane." fragment, too short to carry a claim. Repointed to PMID:19412184
  (Rab7a-positive late endosomes after LPS).
- The `GO:0006909` phagocytosis rows initially cited the abstract's framing ("is instrumental
  for phagocytosis of Escherichia coli"); repointed to the silencing result in the Discussion,
  which is the loss-of-function evidence the IMP code refers to.

Found and fixed in the deliberate second reading, after the rows were complete:

- `GO:0005737` cytoplasm (EXP) carried
  [source: PMID:25825441 "PTPN4 specifically inhibits TRIF-dependent IRF3 activation and IFN-β production in TLR4 pathway."] — a **process** claim under a localisation row, the commonest
  shape of this defect. Dropped; the row now cites the translocation statement, which does
  speak to the compartment, plus the endosomal-membrane evidence that entails the term.
- `GO:0005737` cytoplasm (IEA) cited the UniProt fragment
  [source: file:human/TICAM2/TICAM2-uniprot.txt "Endoplasmic reticulum. Early endosome membrane. Late endosome membrane."]
  — a real `CC SUBCELLULAR LOCATION` quote that
  names three other compartments and not cytoplasm. Repointed to the fragment that does
  contain it,
  [source: file:human/TICAM2/TICAM2-uniprot.txt "Cytoplasm. Golgi apparatus. Cell membrane. Endoplasmic reticulum."], plus the
  endosome quote.
- `GO:0005829` cytosol had two quotes, one establishing that TRAM is a co-adaptor and one
  (from the deep research) arguing the pool is regulated rather than functional — neither
  establishing that a cytosolic pool exists at all. Added
  [source: PMID:16603631 "brought about dissociation of TRAM from the membrane and its relocation to the cytosol"].
- `GO:0005886` plasma membrane (EXP): the summary asserted that Tyr167 phosphorylation drives
  translocation to the endosome, which none of the row's quotes showed. Reworded to what the
  quotes establish, with the Tyr167 point attributed to the cited study rather than asserted
  from the quotes.
- `GO:0031901` early endosome membrane: both quotes said "early endosome"/"early endosomes",
  not *membrane*. Added [source: PMID:28630139 "N-terminal myristoylation allows TICAM-2 to anchor to the endosomal membrane."], which carries the membrane half.
- `GO:0030667` secretory granule membrane was written as `KEEP_AS_NON_CORE`, but its only
  possible quote is the Reactome pathway summary, which describes neutrophil granule biology
  in general and never mentions TICAM2; the participant record that would support the location
  is not in the cached entry, and nothing independent places TRAM at a granule membrane.
  Changed to **UNDECIDED** rather than leaving a kept row whose support does not support it.

Quotes kept although imperfect, with the limitation stated in the row's own `reason`: the two
`GO:0001891` phagocytic-cup rows, which rest on colocalisation imaging that the authors
identify as phagocytic cups from F-actin morphology rather than from a cup-specific marker;
the `GO:0043123` HMP row, whose screen quote reports the study's totals without naming
TICAM2, so the mutagenesis evidence is cited beside it; and the `GO:0005886` TAS row keyed to
the degranulation event, where the Reactome prose does not mention TICAM2 but the
plasma-membrane claim is independently established by imaging.

## 12. Things a curator should look at next

- Whether the 2026 myddosome-maturation role (TRAM releasing MyD88 from TLR-TIRAP) holds in
  human cells; if it does, TRAM's relationship to the MyD88-*dependent* arm needs rethinking
  and the "MyD88-independent adaptor" framing in several resources becomes misleading.
- Whether `GO:0035668 TRAM-dependent toll-like receptor signaling pathway` should gain a
  TLR2 child, now that TRAM's sorting role at TLR2 is established; at present the TLR2 arm
  can only be expressed with the receptor-level `GO:0034134`.
- Isoform 2 (TAG) is a negative regulator of the same pathway isoform 1 drives. No GOA row
  is isoform-qualified, and `GO:0071650`/`GO:0034144` (the negative counterparts) appear on
  the UniProt record but not in GOA. Any future isoform-aware curation should keep the two
  sign-opposed sets apart.
