# NOD1 (human, UniProt Q9Y239, HGNC:16390, synonym CARD4) — curation notes

Working journal for the GO annotation review in `NOD1-ai-review.yaml`. Appended to as the
review proceeded; assertions carry provenance.

## 1. What the gene is

NOD1 is a cytosolic NLR: CARD (15–105) — NACHT (196–531, Walker A ATP site 202–209) — nine
LRRs (≈632–946) [file:human/NOD1/NOD1-uniprot.txt, FT DOMAIN/REPEAT/BINDING features].
It reads γ-D-glutamyl-*meso*-diaminopimelic acid (iE-DAP) through the LRR solenoid
[source: file:human/NOD1/NOD1-uniprot.txt "The LRR repeats recognize and bind gamma-D-glutamyl-meso-diaminopimelic acid (iE-DAP)."], oligomerises, and recruits RIPK2 by a homotypic CARD–CARD contact
[source: PMID:17054981 "The results show that the interaction is critically dependent on three acidic residues on NOD1 CARD and three basic residues on RICK CARD"].

Two ligand facts govern much of this review:

- **Not MDP.** NOD1 senses the DAP-containing GlcNAc-MurNAc tripeptide; NOD2 senses the
  GlcNAc-MurNAc dipeptide [source: PMID:12871942 "Whereas Nod2 detects GlcNAc-MurNAc dipeptide (GM-Di), Nod1 senses a unique diaminopimelate-containing GlcNAc-MurNAc tripeptide muropeptide (GM-TriDAP) found mostly in Gram-negative bacterial PGs"]. Direct binding
  measurements found no significant MDP binding to NOD1
  [file:human/NOD1/NOD1-deep-research-claude-code.md].
- **Not LPS.** The 2001 claim that NOD1 confers LPS responsiveness [PMID:11058605] was
  superseded; Reactome states the cause plainly [source: Reactome:R-HSA-168400 "Early studies suggested that NOD1 and NOD2 responded to lipopolysaccharides (LPS), but this was later shown to be due to contamination of LPS with bacterial peptidoglycans (PGNs), the true elicitor for NODs"].

A third fact mattered for one row: DAP-type peptidoglycan is **not** exclusively
Gram-negative — Reactome notes that the iE-DAP motif
[source: Reactome:R-HSA-168400 "is unique to PGN structures from all Gram-negative bacteria and certain Gram-positive bacteria, including the genus Listeria and Bacillus"].
That is why `GO:0042742 defense response to bacterium`
is kept as a genuine claim beside its accepted child `GO:0050829`, rather than being marked
redundant.

## 2. Inputs read

- 110 seeded rows; evidence codes IDA 32, IPI 25, TAS 23, IEA 18, IBA 6, IMP 3, EXP 2, ISS 1.
- All 26 cited PMIDs cached; 8 with full text (15107016, 19043560, 19337385, 23935490,
  25093298, 29997244, 33942347, 37398436). One PMID added and fetched: 22062585.
- `NOD1-phylo.yaml` read before any IBA verdict. All six IBA rows sit at PTN002789231
  (speciation, Euteleostomi, 14 leaves, all in PTHR24106:SF18), NOD1 nine steps below across
  0 duplications, 0 transfers, 0 PAINT losses on the path, and NOD1 itself among the seeds.
- `just paint-losses human NOD1`: one IRD at PTN002789231 on `GO:0140678` (20260507),
  blocking the IBD at PTN009081784, not re-annotated below. **No review row sits on
  `GO:0140678`** (confirmed; the tool's "Review rows" column is empty), so it constrains
  nothing — the same outcome as NOD2. No row was invented for it.
- Production GO-CAM `641ce4dc00000214` ("NOD1 signaling in response to iE-DAP leading to
  NF-kappa-B and MAP kinase activation"): NOD1's single activity is `GO:0038187` with process
  `GO:0070427` at `GO:0005886` plasma membrane [gocams/index.tsv]. This is the shape the
  review's `core_functions` follow.
- Landed siblings read for consistency: `genes/human/NOD2/` (220 rows), `genes/human/RIPK2/`.

## 3. Fly Toll-pathway leakage check

None. Every IBA and IEA row was inspected for a *Drosophila*-specific Toll-pathway term;
there is no such term among the 110 rows. The IBA rows carry `GO:0002221`, `GO:0005829`,
`GO:0035556`, `GO:0038187`, `GO:0042742` and `GO:0043123` — all vertebrate-general. The
structural reason matches NOD2's: the PAINT node is at Euteleostomi with a single subfamily
below it and no duplication on the path, so there is no route for an insect-clade term to
reach this gene. The IEA rows are ARBA rules and Ensembl Compara transfers from mouse
(Q8BHB0) and rat (D4ADT7), not family-wide propagation.

## 4. The protein-binding block

22 bare `GO:0005515` rows (the gene's largest block; counting the related specific terms —
`GO:0042802` ×2 and `GO:0042803` — gives the 25 "protein-binding-family" rows). Policy
applied exactly: no `MARK_AS_OVER_ANNOTATED` anywhere; every `REMOVE` states that removal
does not dispute the interaction.

**Upgraded (3):**

| Partner | Reference | New term | Why it qualifies |
|---|---|---|---|
| RIPK2 (O43353) | PMID:17054981 | `GO:0050700` CARD domain binding | The paper solves the NOD1 CARD and maps the interface residue-by-residue on *both* CARDs |
| RIPK2 (O43353) | PMID:19337385 | `GO:0050700` CARD domain binding | Domain-level Y2H design; NOD1 construct is residues 1–110 (CARD alone); authors call it [source: PMID:19337385 "the CARD-CARD-mediated interaction of NOD1 to RIPK2"] |
| NLRC4 (Q9NPP4) | PMID:15107016 | `GO:0032089` NACHT domain binding | Co-IP of the isolated CLAN NACHT with the Nod1 NACHT; both partners supply a NACHT |

**Declined upgrades (and why) — 19 REMOVEs:**

- RIPK2 via PMID:29997244 (LuTHy) and PMID:37398436 (AI-PPI pipeline): method/screening
  papers that map no interface. Their cached full texts mention neither NOD1 nor RIPK2 —
  expected for data curated into IntAct from supplementary tables. Explicitly **not** a
  wrong-gene claim; no source defect filed.
- COP9 subunits GPS1/CSN1 (Q13098) and COPS6/CSN6 (Q7L5N1) via PMID:17337451: the contact is
  through NOD1's CARD, but the CSN subunits have no CARD, so `GO:0050700` would assert the
  wrong direction — the same reasoning that made NOD2 decline its ERBIN rows. The
  complex-level claim is already carried by the `GO:0044877` row from the same paper.
- SGT1/SUGT1 (Q9Y2Z0) via PMID:17420470 and PMID:23935490: functional dissection and
  trimeric-complex co-IP, no interface. `GO:0051087` declined — SGT1 is a co-chaperone
  adaptor, and the chaperone whose loss destabilises NOD1 is HSP90, not SGT1.
- SspH2 (A0A0H3NF38, P0CE12) via PMID:23935490: `GO:0031625` declined — the paper shows NOD1
  is the E3's *substrate*, and being acted on is not a molecular function.
- ARHGEF2/GEF-H1 (Q92974) via PMID:19043560: co-IP in HEK293, no interface; and GO has no
  guanyl-nucleotide-exchange-factor **binding** term (QuickGO search returns activity,
  complex and adaptor terms only).
- TRIP6 (Q15654) via PMID:15657077: the LIM-domain mapping in that paper is for the **RIP2**
  contact, not NOD1, so `GO:0030274` would be built on the wrong contact.
- OLFM4 (Q6UX06) via PMID:20534456: direct association reported, no interface.
- Eight interactome rows via PMID:32814053 (CRYAA, LMNA, GFAP, HTT, PAK1, GLE1, SPRED1,
  KLK6): systematic Y2H, no interface, no functional follow-up.

**A correction to the landed NOD2 review.** NOD2's two NLRC4 rows from PMID:15107016 were
removed on the stated ground that "GO has no term" for NACHT-domain binding. `GO:0032089
NACHT domain binding` exists, is not obsolete, carries 92 annotations, and in human is used
exactly this way (TRIM16 → NLRP1 NACHT, IPI PMID:16575408; CARD8 → NLRP3 and NLRP2 NACHTs,
IPI PMID:15030775) — all checked live against QuickGO. NOD1's row is therefore MODIFYed, not
removed. NOD2 is outside this review's scope and was not edited.

## 5. The ligand rows

- **No `GO:0071222` cellular response to lipopolysaccharide row exists on NOD1**, so the
  defect NOD2 carried has no counterpart here. The LPS question instead sits on three rows
  citing PMID:11058605 (`GO:0038187`, `GO:0042742`, `GO:0070427`). None of those terms names
  a ligand, and what the experiment shows — cytosolic, TLR4/MyD88-independent NF-κB
  responsiveness requiring the LRRs — supports them whichever envelope molecule was the
  agonist. They are ACCEPTed with the caveat recorded on each row, and the reference is
  marked `DISPUTED`.
- **`GO:0071225 cellular response to muramyl dipeptide` (IMP, PMID:25093298) is the MDP
  analogue, and it is wrong.** The full text is cached and was read: MDP appears only in the
  NOD2 figures, while Fig. 2 is captioned "NOD1 NACHT SNPs were assayed for NF-κB activity in
  the absence (A) or presence (B) of the NOD1 ligand ie-DAP". The only line naming both
  reagents is the shared Methods sentence covering the two receptors. MODIFY →
  `GO:0071224 cellular response to peptidoglycan` (the immediate parent, and the term NOD2's
  review accepted), with a `WRONG_TERM` / `REPOINT` / `CONFIRMED` source defect against
  UniProt. This is the mirror image of NOD2's LPS case: there the paper contained no
  perturbation at all, so `MARK_AS_OVER_ANNOTATED`; here the perturbation is real and
  correct, so the fix is the term.
- **`GO:1901224` from the same paper is also wrong.** No mention of non-canonical signalling,
  NIK, p100, p52 or RelB anywhere in the full text; the readout is an NF-κB luciferase
  reporter. MODIFY → `GO:0043123`, matching NOD2's identical correction (re-verified here
  against the cached text rather than inherited), with a second `WRONG_TERM` defect.

## 6. Agreement and deliberate divergence from NOD2

Agreeing: `GO:0002221`/`GO:0035556`/`GO:0007165` TOO_GENERAL beside accepted `GO:0070427`;
`GO:0006952` and `GO:0009595` TOO_GENERAL; `GO:0016045` ACCEPT from the same reference
(PMID:15653568); all cytoplasm rows TOO_GENERAL and cytoplasm absent from
`core_functions.locations`; plasma membrane and basolateral ACCEPT; `GO:0038187`,
`GO:0042834`, `GO:0042742`, `GO:0043123`, the receptor-named pathway term and `GO:0050700`
ACCEPT as core; `GO:0043130` and the cytokine terms KEEP_AS_NON_CORE; `GO:0042981`
TOO_GENERAL on the InterPro mapping; `GO:1901224` MODIFY → `GO:0043123`.

Diverging, deliberately:

1. `GO:0032089` NACHT domain binding (§4) — NOD2 said the term did not exist.
2. `GO:0045335 phagocytic vesicle` is KEEP_AS_NON_CORE here, not ACCEPT: NOD2's row is an
   IDA, NOD1's is an Ensembl Compara transfer from mouse with no direct human assay, and the
   human literature describes the compartment as a bacteria-containing/early endosome rather
   than a phagocytic vesicle.
3. A `GO:0005524 ATP binding` NEW row is proposed. NOD2's review declined the equivalent
   because its deep-research report cited the nucleotide-binding study by PMC link only and
   the PMID could not be resolved. For NOD1 the PMID was resolved by PubMed title search
   (PMID:22062585, Askari *et al.*, *J Biotechnol* 2012) and fetched with `just fetch-pmid`.
4. `GO:0044877` is KEEP_AS_NON_CORE here, where NOD2's identical row is UNDECIDED under a
   wrong-gene query — because on NOD1 the gene is right: the abstract states that *Nod1*
   interacts with COP9 subunits. That reading supports NOD2's CHECK-level query without
   settling it (the unread full text could assay both paralogues). No change was made to
   NOD2.

## 7. The one NEW row, and its comparator check

`GO:0005524 ATP binding`, IDA, PMID:22062585, `enables`.

Query shape, run by term id so a negative could not come from a malformed filter:

```
https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO:0005524&geneProductId=UniProtKB:<ACC>&taxonId=9606
```

Positive control first: `UniProtKB:O43353` (RIPK2) → 1 annotation, so the query returns hits.
Same-role comparators (other human NLR nucleotide-binding switch proteins): `Q96P20` NLRP3 →
2, both IDA (PMID:17483456, PMID:36442502); `Q9NPP4` NLRC4 → 1, IDA (PMID:15882992);
`Q13075` NAIP → 1, IMP (PMID:21371431). `Q9Y239` NOD1 → 0; `Q9HC29` NOD2 → 0. The convention
among same-role comparators is to carry the term, so the absence on NOD1 is a gap rather than
a convention I had failed to identify. ATP **hydrolysis** is deliberately not proposed: there
is no direct measurement for human NOD1, only mutant inference.

## 8. Ontology gap recorded

GO has `GO:0032500 muramyl dipeptide binding` for NOD2's ligand and no counterpart for
NOD1's. QuickGO searches for "diaminopimelic" and "muropeptide" return only lysine-biosynthesis
enzyme activities and peptidoglycan-peptide transport terms. Recorded as a
`proposed_new_terms` entry ("gamma-D-glutamyl-meso-diaminopimelic acid binding"), with the
proposed parent offered tentatively — `GO:0042277 peptide binding` fits iE-DAP itself, but GO
places the sibling `GO:0032500` under carbohydrate-derivative and monocarboxylic-acid binding,
so the placement is an editor's call. This is an ontology gap, so it is **not** filed as a
`knowledge_gaps` entry.

## 9. Verification performed

- Every GO id authored here (`GO:0032089`, `GO:0050700`, `GO:0071224`, `GO:0043123`,
  `GO:0005524`, `GO:0042277`, `GO:0042803`, `GO:0005829`, `GO:0005886`, `GO:0038187`,
  `GO:0070427`, `GO:0016045`, `GO:0050829`, `GO:0042742`, `GO:0140678`) checked against the
  **live** QuickGO ontology service, not the offline `cache/go/terms.csv`. None obsolete.
- Every entailment claimed in a `TOO_GENERAL` reason checked against live QuickGO ancestors:
  `GO:0070427` → `GO:0002221`, `GO:0035556`, `GO:0007165`; `GO:0032757`/`GO:0032731`/
  `GO:0032760` → `GO:0001819`; `GO:0043065` → `GO:0042981`; `GO:0016045` → `GO:0009595`;
  `GO:0050829` → `GO:0042742` and `GO:0006952`; `GO:0042803` → `GO:0042802`.
- All 14 Reactome cytosol TAS rows: NOD1 (UniProtKB:Q9Y239) confirmed as a participant of
  every one of the 14 events through the Reactome ContentService `participants` endpoint.
  Six cached entries name NOD1 in their summary; the other eight do not, which is why the
  participant list was checked rather than the row doubted. None removed, no CHECK defect
  filed.
- `uv run python -m ai_gene_review.validation.quote_check genes/human/NOD1/NOD1-ai-review.yaml`
  → 128 quotes verified, 0 failures. (`just validate-quotes` with no arguments does not scan
  gene reviews, so the file was named explicitly.)
- Policy modules run individually, all clean: `cytoplasm_policy` (0 findings; 4 cytoplasm rows,
  all TOO_GENERAL), `protein_binding_policy`, `action_consistency`, `obsolete_authored_terms`,
  `quote_truncation` (0 truncated), `folded_scalar`, `paint_loss_check`, `decomposition`,
  `goa_support`.
- `just backfill-record-sections genes/human/NOD1` run after editing: 28 `record_section`
  values added in total, 0 mismatched.
- Only one PMID had to be fetched for this review (`just fetch-pmid 22062585`); the six
  comparator-check PMIDs cited in prose (15030775, 15882992, 16575408, 17483456, 21371431,
  36442502) were already cached from other genes in this batch, and each was opened to confirm
  its title matches the claim attributed to it.
- `cache/go/terms.csv` was touched by validation and has been left alone, as the batch
  instructions require. `reports/cytoplasm-policy.tsv` is a gitignored build artefact of
  running the policy module.

## 10. Open items for a human curator

- The caspase question (see `suggested_questions`): caspase-9 [PMID:10329646] vs RIP2/CARD8
  [Reactome:R-HSA-622420] vs caspase-8 [PMID:17337451], against a systematic Y2H that found no
  direct NOD1 CARD–caspase CARD association [PMID:19337385]. `GO:0008656` is kept non-core on
  the precomposed term rather than decomposed, which is what the project's
  "X involved in Y" rule prescribes for a non-core claim.
- Apical/basolateral rows rest on UniProt's curated `ECO:0000269|PubMed:19043560` statement
  rather than on a sentence in the cached full text, which reports the assignment only in the
  confocal figures. Stated on each row; not a reason to overrule the curator.
- Two `WRONG_TERM` source defects are ready for export to UniProt
  (`just export-source-defects`).
