# Notes: rmtF

UniProt accession: I1YZZ5 (unreviewed, TrEMBL; **PE 1, evidence at protein level**).
Source organism: *Klebsiella pneumoniae*. CARD/ARO: `ARO:3002666` rmtF; mechanism `ARO:0001001`
**antibiotic target alteration**.

## Identity and phenotype

This is the best-grounded of the three rmt entries. The naming paper attributes the resistance
phenotype to the gene directly
[source: PMID:22547620 "Resistance was due to the presence, on the 40-kb non-self-transferable plasmid pIP849, of the rmtF gene which was cotranscribed with the upstream aac(6')-Ib gene."], in a clinical
isolate [source: PMID:22547620 "highly resistant to 4,6-disubstituted 2-deoxystreptamines and to fortimicin"], and assigns
RmtF to the N7 G1405 family on 25–46 % identity to its members.

Worth noting for the project: *rmtF* is **cotranscribed with aac(6')-Ib**, so one transcript supplies
two unrelated aminoglycoside-resistance mechanisms — target modification and drug acetylation. The
`aac6-Ib` review in this same project is of that partner gene.

## The Reactome rows

As for rmtD, GOA carries three Reactome TAS rows and the cached event summary states the G1405
regiochemistry explicitly
[source: Reactome:R-HSA-9911509 "The enzymes methylate the 16S rRNA part of the prokaryotic small (30S) ribosomal subunit at the 1405-guanosine position, using up one S-adenosylmethionine (SAM) molecule, thereby preventing the binding of 4,6-disubstituted aminoglycosides like gentamicin."], which lets
the `GO:0008649` TAS row be refined on its own evidence. Reactome's filing of this bacterial enzyme
under *Homo sapiens* is its infectious-disease convention, not a species error, so no source defect
is raised.

## Curation decisions (2026-12-24)

### `GO:0008649` → `GO:0070043`: name the base and the position

The GOA molecular function is the position-free `GO:0008649` rRNA methyltransferase activity, from
InterPro:IPR010769 plus UniRule UR000859775 — the aminoglycoside-resistance 16S rRNA
methyltransferase rule, which is also what puts the curated N7-G1405 FUNCTION statement on the
entry. `GO:0070043` **rRNA (guanine-N7-)-methyltransferase activity** names both the base and the
position of methylation; checked against QuickGO on 2026-12-24, `GO:0008649` **is** among its `is_a`
ancestors, so this is a genuine refinement available today.

Per the project's per-gene test, `GO:0070043` is **genuinely true** of this protein — it does
transfer a methyl group to the N7 of a guanine in rRNA — so it goes in
`core_functions.molecular_function`, and the specific term is raised in `proposed_new_terms` rather
than via `proposed_molecular_function`. The latter is reserved for the case where no existing term
fits at all.

### What the UniProt evidence actually is

The FUNCTION, CATALYTIC ACTIVITY and SIMILARITY comments each carry **two** evidence tags:
`ECO:0000256|ARBA:...` and `ECO:0000256|PIRNR:PIRNR015852`. The ARBA tag alone would make them
unvetted predictions and uncitable. The **PIRNR** tag is a curated UniRule system, which CLAUDE.md
accepts as good support, and it is why these statements are quoted here. The protein name and the
`DR GO` lines are not quoted anywhere.

### GO term gap

RHEA:42772 and EC 2.1.1.179 sit on eleven CARD-cross-referenced entries and **no GO term carries
either**, so neither rhea2go nor ec2go can reach them. Re-checked against QuickGO on 2026-12-24: the
guanine-N7 branch offers only `GO:0070043`, whose definition is the position-free
"S-adenosyl-L-methionine + rRNA = S-adenosyl-L-homocysteine + rRNA containing N7-methylguanine", and
which carries no EC or Rhea cross-reference. `proposed_new_terms` therefore requests **16S rRNA
(guanine(1405)-N(7))-methyltransferase activity**, matching
`projects/ANTIMICROBIAL_RESISTANCE/go_term_requests/rrna-guanine1405-n7-methyltransferase.md`.

The position is the whole point of the family: G1405 sits inside the aminoglycoside binding pocket
of the 30S subunit, and it is methylation *there* — not methylation in general — that blocks the
4,6-disubstituted 2-deoxystreptamines. A G1405 term would also separate this family cleanly from the
A1408 methyltransferases (KamB, NpmA), whose own term is a sibling request on the same project page.

### Evidence that was dropped

The earlier draft cited `projects/ANTIMICROBIAL_RESISTANCE/data/candidate_new_annotations.tsv` as
`supporting_text`. A candidate table states what a mapping proposes, not why it is true — the same
anti-pattern as citing a GOA file — and the quote did not verify against the file. Replaced with the
curated UniProt statements, the primary literature and (where present) the Reactome author statement.

## Comparator check for `GO:0046677` response to antibiotic (2026-12-24)

Run **by GO term id** against the QuickGO annotation search, with the positive control verified
first: `goId=GO:0046677` alone returns 128,458 annotations and the first hit is `ampC`
(a β-lactamase) `involved_in`, so the query shape returns positives.

The result that matters for this batch: **target modification is not excluded by convention.**

| accession | enzyme | what it modifies | `GO:0046677` |
|---|---|---|---|
| B0F9V0 | RmtD | 16S rRNA G1405 — the drug *target* | 2 (IEA, **TAS**) |
| I1YZZ5 | RmtF | 16S rRNA G1405 — the drug *target* | 2 (IEA, **TAS**) |
| A0A0M5JP06 | RmtE | 16S rRNA G1405 — the drug *target* | 1 (IEA) |
| P09891 | ErmA / Erm(R) | 23S rRNA A2058 — the drug *target* | **0** |
| P10337 | ErmF | 23S rRNA A2058 — the drug *target* | **0** |
| Q04720 | ErmJ / Erm(D) | 23S rRNA A2058 — the drug *target* | **0** |
| P13956 | ErmC' | 23S rRNA A2058 — the drug *target* | **0** |

None of these enzymes ever touches the antibiotic. The Rmt rows — including **TAS**, an author
statement, not just electronic inference — show that GO does annotate this role. So the absence on
the *erm* entries is a gap rather than a convention, and the `NEW` rows on them are proposed on that
basis. (The reverse case is the lipid A modifiers — EptA, EptB, ArnT, all four MCR entries — where
the term is absent across the whole cohort; see the mcr notes files for why that one is read
differently.)

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.

## Follow-up (not in PR #9588): GO:0070476 is the exact process term for this reaction

`GO:0070476` **rRNA (guanine-N7)-methylation** — "The addition of a methyl group to the N7 atom in the
base portion of a guanine nucleotide residue in an rRNA molecule" (term definition, QuickGO, retrieved
2026-12-31) — is precisely the m7G1405 reaction
this enzyme catalyses. This review carries **no rRNA-methylation process row at all**: its only
biological-process row is `GO:0046677` response to antibiotic. So the term would be a `NEW` row, not a
repoint of an existing one.

**Deliberately not added to PR #9588.** A `NEW` process row is a different judgement from the repoint
that PR was making, it needs the participation and comparator work CLAUDE.md requires in its own right,
and that PR had been through six review rounds and was awaiting an approval. Recorded here so the
evidence is not lost.

### The comparator evidence, measured 2026-12-31

- `GO:0070476` carries **36,928 annotations** with `goUsage=exact`, so the term is heavily populated and
  the absence here is not a convention of omission.
- Restricted to experimental evidence (`ECO:0000269`, exact usage) it carries **4**: `O43709` BUD23
  (human, IMP, PMID:25851604), `P25627` BUD23 (yeast, IMP, PMID:18332120), `P53738` TRM112 (yeast, IMP,
  PMID:22493060) and `Q9UI30` TRMT112 (human, IMP, PMID:25851604). A 100-annotation sample of the
  unrestricted set was **100% IEA**.
- All four experimental annotations are **eukaryotic**, on BUD23/TRM112 acting at **18S** rRNA m7G1575.
- Two of the four sit on **TRM112/TRMT112**, which is the activating subunit rather than the catalytic
  protein. So if this count is later used to argue what kind of gene product the term is applied to,
  it is two catalytic subunits and two partners, not four methyltransferases.

So an annotation here would not be the first experimental annotation to the term, but it would be the
**first bacterial one and the first on an antibiotic-resistance determinant** — a 16S m7G1405
methyltransferase rather than an 18S m7G1575 one. That is the argument for doing it, and for doing it as
its own considered pass rather than as a late commit.

(Figure provenance: the coordinating session reported the experimental count as zero; re-derived here it
is four. Recorded with the corrected number because this note is where the follow-up will be read from.)

## Cross-reference: the process aspect is stated for the 23S enzymes in this slice

`AERER/ermA`, `BACFG/ermF` and `BACAN/ermJ` now carry the rRNA-methylation process aspect at
`GO:0070475` rRNA base methylation, repointed from `GO:0031167` after a "no deeper term exists" claim
turned out to be false. This review carries no such row, and the `GO:0070476` follow-up above is why.
The asymmetry is deliberate: a repoint of an existing row and a `NEW` row are different judgements, and
only the first was in scope for PR #9588.
