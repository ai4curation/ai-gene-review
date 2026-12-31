# RAB7A (human, P51149) — curation notes

## 2026-12-25 — re-review pass for PANTHER family PTHR47981

Second look at a review that was already marked COMPLETE, with 124 annotation rows.
Nothing in the review's biology was wrong; the changes below are all about whether
each row's **action** follows from that row's own evidence, under the rules that
have landed since the review was written.

### What the phylogeny says (new file: `RAB7A-phylo.yaml`)

`just phylo human RAB7A` was run for the first time on this gene. All five IBA rows
survive the tree check and none needed changing:

- `GO:0005764` lysosome, `GO:0005770` late endosome, `GO:0090385` phagosome-lysosome
  fusion sit at PTN000635769 (Unikonts); `GO:0045335` phagocytic vesicle at the same
  node in GOA but at PTN002514745 in the current PAINT slice; `GO:0008333` endosome to
  lysosome transport at PTN001178536 (Eumetazoa).
- RAB7A is **inside the seed clade for all five** and is **itself a seed for four**.
  `paint_losses_on_path: []` — PAINT has withdrawn nothing on the path to this gene.
- Seed counts were deliberately ignored as a measure of strength. Where the tree is
  worth criticising is node *placement*, and that criticism belongs in the family
  review, not here: the GO:0090385 IBD rests on one seed, human RAB7A itself, sitting
  19 steps below the node. That is recorded as TOO_DEEP in
  `interpro/panther/PTHR47981/PTHR47981-review.yaml` with a MOVE_IBD proposal. It does
  not touch RAB7A's own row, which is true of RAB7A whatever node it hangs from.

### Series organelles: what the organelle policy does and does not cover

RAB7A lives on the late endosome, the lysosome, the autophagosome and the phagosome.
`projects/ORGANELLES.md` covers five root organelle terms — mitochondrion, ER, Golgi,
peroxisome, lysosome — and explicitly does **not** yet cover the series organelles
(endosome, vacuole, autophagosome). So:

- `GO:0005764` lysosome is covered: the organelle term is informative, is never
  TOO_GENERAL, and is never MODIFYed to a sub-compartment. The lysosomal-membrane rows
  stand beside it, not in place of it. All lysosome rows kept as accepted.
- `GO:0005770` late endosome, `GO:0005768` endosome, `GO:0000421` autophagosome
  membrane, `GO:0045335` phagocytic vesicle are **not** covered by that policy, so
  ordinary rules apply. Under ordinary rules they are all specific, all directly
  evidenced, and all where RAB7A actually acts, so they are accepted anyway. Saying so
  explicitly because the two regimes give the same answer here for different reasons.
- `GO:0005739` mitochondrion **is** covered. Kept non-core: the only evidence is
  RIMOC1-dependent recruitment to *damaged* mitochondria during mitophagy
  [PMID:34432599], and UniProt's own "Mitochondrion membrane" line carries ECO:0000305,
  a curator inference, not an observation. Context-dependent recruitment to an organelle
  surface is not residence, and the policy's direct-evidence rule gives
  KEEP_AS_NON_CORE for a location peripheral to the function, which this is.

### Rows whose action changed, and why

**Six general terms moved to `TOO_GENERAL`.** The 2026-11-14 ruling sets the bar for
MODIFY at *this row's own evidence* for the deeper term. Every one of these rows is an
IEA whose WITH/FROM is a UniProt keyword or an ARBA rule, which by construction stops at
the general term:

| term | was | WITH/FROM | subsumed by |
|---|---|---|---|
| GO:0000166 nucleotide binding | MODIFY | `UniProtKB-KW:KW-0547` | GO:0005525, GO:0019003 |
| GO:0006629 lipid metabolic process | MODIFY | `UniProtKB-KW:KW-0443` | GO:0016042 |
| GO:0016787 hydrolase activity | MODIFY | `UniProtKB-KW:KW-0378` | GO:0003924 |
| GO:0015031 protein transport (IEA) | KEEP_AS_NON_CORE | `UniProtKB-KW:KW-0653` | GO:0006622 |
| GO:0015031 protein transport (TAS) | KEEP_AS_NON_CORE | PMID:19392663 | GO:0006622 |
| GO:0031410 cytoplasmic vesicle | ACCEPT | `ARBA:ARBA00027190` | GO:0045335 |
| GO:0098588 bounding membrane of organelle | ACCEPT | `ARBA:ARBA00027281` | GO:0005765, GO:0031902, GO:0010008, GO:0030670 |

Each is-a relation above was checked against the GO sqlite snapshot, not assumed. The
GO:0006629 case is the sharpest: its two proposed replacements, lipophagy and lysosome
to ER cholesterol transport, are **not** descendants of lipid metabolic process, so that
MODIFY was a lateral substitution dressed as a refinement.

The lipophagy half of that is the one worth double-checking, and it was — the PR reviewer
flagged honestly that it could not confirm the parentage offline (this checkout carries
only `cache/ontologies/go.tsv`, labels without parentage), and the claim is mildly
surprising given that the review's own `GO:0016042` row describes RAB7A's lipid-catabolism
annotation as acting *through* lipophagy. Re-checked against a live service on 2026-12-26:
QuickGO `terms/GO:0061724/ancestors?relations=is_a,part_of` returns 8 ancestors,
`GO:0006629` **not** among them and `GO:0016042` not among them, with `GO:0006914`
autophagy present. So lipophagy really does sit outside the lipid-metabolism branch, and
the TOO_GENERAL verdict rests on `GO:0016042`, which *is* a descendant and *is* accepted
here.

Four of these seven rows previously said "too general" or "accurate but general" in
`reason` while carrying ACCEPT or KEEP_AS_NON_CORE — the action/reason mismatch the
rules name explicitly.

**Four cytosol rows moved ACCEPT → KEEP_AS_NON_CORE.** The GDP-bound, GDI-sequestered
pool is genuinely cytosolic, so the rows are true and cytosol is specific (not
TOO_GENERAL, and nothing here is a `GO:0005737` cytoplasm row — RAB7A has none). But
ACCEPT asserts a core function, and RAB7A does no work in the cytosol: every effector
interaction happens after prenylated, GTP-loaded RAB7A reaches a membrane.
`core_functions.locations` already named only membranes, so this brings the rows into
line with the synthesis.

**The ORP1L cluster.** Re-read PMID:19564404 in full (cached, `full_text_available:
true`). Three rows rest on it and all three were overstated:

- `GO:0032935` sterol sensor activity (`contributes_to`) → MARK_AS_OVER_ANNOTATED. The
  abstract is unambiguous: "cholesterol levels in LEs are sensed by ORP1L", and the
  Rab7-RILP complex is what VAP acts on *in trans*. `contributes_to` says the subunit
  supplies part of the complex's activity; RAB7A supplies the platform and the RILP
  site, not the sterol-binding ORD domain. The row's own previous reason said as much
  while keeping it. The in-repo GO-CAM review for `gomodel:682fbcd000003781` reached the
  same reading of this paper independently — worth noting, because that was written by
  someone else working from the model rather than the GAF.
- `GO:0042632` cholesterol homeostasis and `GO:0090120` lysosome to ER cholesterol
  transport → KEEP_AS_NON_CORE, matching the mouse Rab7 review, which already read them
  as non-core. The paper's readout is motor-driven late endosome positioning; the only
  mentions of cholesterol *transfer* in the whole text are introductory background about
  MLN64, ORP1L, ABCA1 and NPC1. The contact-site role is real, so these are kept rather
  than marked over-annotated, but they are not core and the weak paper-to-term link is
  now recorded in `reference_review`.

**`GO:0032991` protein-containing complex (`part_of`, IDA) → KEEP_AS_NON_CORE.** Checked
the ontology for a term covering the Rab7-RILP-p150Glued assembly this row records:
there is none (no RILP- or Rab7-containing complex term exists; GO:0005869 dynactin
complex is a different, stable complex RAB7A is not a subunit of). So it is not MODIFY.
Nor is it TOO_GENERAL on a strict reading — no descendant of GO:0032991 is asserted
`part_of` anywhere in the review, because the retromer rows carry `colocalizes_with`,
which does not entail membership. It is as precise as GO allows, and peripheral, which
is exactly KEEP_AS_NON_CORE. It was ACCEPT, which made a contentless term stand for a
core function.

**`GO:0009617` response to bacterium (IMP) → KEEP_AS_NON_CORE, support re-pointed.**
The cited paper, PMID:22042847, is cached abstract-only and its abstract is about GtgE
cleaving Rab29 — it never mentions Rab7. That is a lead, not a finding. Following
CLAUDE.md's instruction to look at how the resource annotated the paper as a whole, a
QuickGO reference-level query returned 10 annotations from ParkinsonsUK-UCL across four
gene products with distinct terms and evidence codes (gtgE peptidase activity and
proteolysis IDA; RAB29 response to bacterium IDA and GO:1990748 IMP, vacuole, Golgi;
RAB40B GO:1990748 IMP plus two locations; and this RAB7A row, IMP). A deliberate
four-gene annotation with differentiated codes is the signature of someone reading a
full text, not of a mis-keyed accession — and the RAB7A row is an IMP where RAB29's is
an IDA, so it is not a duplicate of the row on the obviously intended gene. Per the
2026-11-16 ruling this is a CHECK query at most and never grounds to REMOVE an
experimental annotation whose full text has not been read. The claim itself is
independently true of RAB7A (PMID:21255211 assays phagosomes containing *S. aureus* and
*M. tuberculosis*), so the row is kept, the support re-pointed there, and the
unverifiable citation recorded as UNVERIFIED in `reference_review`.

### Rows deliberately left alone

- `GO:0034045` phagophore assembly site membrane stays MODIFY → GO:0061908 phagophore.
  This looks like it should be caught by the TOO_GENERAL sweep above but is not: the
  replacement is not a descendant, so it is a *lateral* correction, which the ruling
  explicitly preserves as a long-standing use of MODIFY. The row's own evidence (traced
  through the Ensembl projection to the mouse IDA's paper, PMID:19956673) does support
  the replacement. The mouse review makes the same call on its own IDA row.
- All 26 bare `GO:0005515` rows stay REMOVE. Compliant with the protein-binding policy.
- `GO:1905394` retromer complex binding stays a core MF. It is a binding term, but it
  names the partner, which is what the "avoid protein binding" guideline asks for.

### Removed: one junk quote

Row 0 carried `supporting_text: 'model: Edison Scientific Literature'` against the
Falcon deep-research file — a verbatim substring of that file's front matter, so it
passed validation while asserting nothing. Dropped, and a substantive quote from the
same file (ORP1L and PLEKHM1 as RAB7A effectors coordinating contact sites) added to
the sterol-sensor row where it actually bears on the argument.

### GO-CAMs

`gocams/index.tsv` lists no activity enabled by RAB7A in any cached model, and a grep of
the model sources finds P51149 in exactly one: `gocams/682fbcd000003781` (OSBPL1A sterol
sensing), where it appears as a `ProteinComplexHasPartAssociation` member of the
"protein-containing complex" that model gives sterol sensor activity to, alongside
Q14203 (DCTN1/p150Glued). That model already has a thorough review which flags this
precise point, so it was not edited; its conclusion is cited in the sterol-sensor row
above instead. **RAB7A has no GO-CAM activity of its own anywhere in the cache**, which
is a curation gap worth noting for a gene with this many effectors — recorded here and
not as a `knowledge_gaps` entry, since no wet-lab experiment would close it.
