# PGLYRP2 (human, UniProtKB:Q96PD5) — review journal

Reviewer: AI annotation-reviewer. Branch `claude/innate-immunity-sensors`.

Inputs read in full: `PGLYRP2-uniprot.txt` (entry version 193, 4-NOV-2026),
`PGLYRP2-goa.tsv` (27 rows), `PGLYRP2-phylo.yaml` (PANTHER 19.0, 5 IBA rows),
`PGLYRP2-deep-research-claude-code.md`, the cached Reactome entries
`R-HSA-6799977` and `R-HSA-6799981`, and the sibling review
`genes/human/PGLYRP1/PGLYRP1-ai-review.yaml` plus its notes (read only, not
edited).

Publications. Already cached: `PMID_7663175.md`, `PMID_11461926.md`,
`PMID_14506276.md` (all three `full_text_available: false`, i.e. abstract only),
`PMID_23533145.md` and `PMID_39946201.md` (both `full_text_available: true`,
XML-extracted full text). **Fetched during this review** with
`just fetch-pmid`, eight in all:

| PMID | What it is | Cache state |
|---|---|---|
| 16054449 | Serum NAMLAA is liver PGLYRP2 | abstract only (no PMC record) |
| 15142531 | *Drosophila* PGRP-LC and the IMD pathway | abstract only (no PMC record) |
| 8605233 | Plasma amidase purification and substrate specificity | abstract only (no PMC record) |
| 22048773 | *Pglyrp2* protects against psoriasiform skin inflammation | abstract only (not in PMC) |
| 19218085 | PGLYRP-2 and Nod2 required for peptidoglycan arthritis | full text from PMC |
| 20709292 | PGRPs protect mice from DSS colitis | full text from PMC |
| 30837960 | PGLYRP2 in *S. pneumoniae* lung infection | full text from PMC |
| 40623106 | Host enzymes and *Borrelia* peptidoglycan inflammation | full text from PMC |

Every PMID named anywhere in the review YAML, including ones that appear only in
`reason` prose, now has a file under `publications/`.

---

## 1. What the protein is

PGLYRP2 / PGRP-L is the one catalytically active member of the four-gene human
peptidoglycan recognition protein family. UniProt names it
`N-acetylmuramoyl-L-alanine amidase; EC=3.5.1.28` and records the reaction as
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Hydrolyzes the link between N-acetylmuramoyl residues and L-amino acid residues in certain cell-wall glycopeptides."]. The enzymology paper states the activity directly:
[source: PMID:14506276 "We report that human PGRP-L is a Zn2+-dependent N-acetylmuramoyl-l-alanine amidase (EC 3.5.1.28), an enzyme that hydrolyzes the amide bond between MurNAc and l-Ala of bacterial PGN."] and, in the same
abstract, [source: PMID:14506276 "The minimum PGN fragment hydrolyzed by PGRP-L is MurNAc-tripeptide. PGRP-L has no direct bacteriolytic activity."] and
[source: PMID:14506276 "The other members of the human PGRP family, PGRP-Ialpha, PGRP-Ibeta, and PGRP-S, do not have the amidase activity."].

The independently purified plasma enzyme gives the substrate range:
[source: PMID:8605233 "It is shown that the disaccharide tetra peptide, disaccharide penta peptide and the anhydro disaccharide tetrapeptide are good substrates for the amidase and that muramyl dipeptide and disaccharide dipeptide are not a substrate for the amidase."] — so a stem of about three residues is the minimum,
by two routes.

Mechanistic consequence that drives most of this review: the protein *degrades*
peptidoglycan rather than killing bacteria. UniProt's curated FUNCTION
(ECO:0000269|PubMed:14506276) says [source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "May play a scavenger role by digesting biologically active peptidoglycan (PGN) into biologically inactive fragments. Has no direct bacteriolytic activity."].

Zinc dependence: `COFACTOR`
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Name=Zn(2+); Xref=ChEBI:CHEBI:29105;"],
`BINDING` at 410, 522 and 530, a `SITE` at 447
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Important for catalytic activity; essential for amidase activity and zinc hydrate coordination"], and mutagenesis
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "C->S: Abolishes amidase activity."].
The paper's own statement is [source: PMID:14506276 "The Zn2+ binding amino acids (conserved in PGRP-L and T7 amidase) and Cys-419 (not conserved in T7 amidase) are required for the amidase activity of PGRP-L"].

Identity of the gene with the long-known serum enzyme, which is what licenses
the 1995 and 1996 enzyme papers to be read as evidence about this gene:
[source: PMID:16054449 "These results indicate that serum NAMLAA and liver PGLYRP2 are the same protein encoded by the pglyrp2 gene."], on peptide mapping that
[source: PMID:16054449 "matched 100% and covered 81% of the deduced amino acid sequence of mature PGLYRP2"] together with [source: PMID:16054449 "Liver PGLYRP2 and serum NAMLAA had the same mass determined by mass spectrometry and polyacrylamide gel electrophoresis"].

Secretion: `SIGNAL 1..21`, `CHAIN 22..576`, N-terminal sequencing of the mature
protein (UniProt's RP line for PMID:7663175 reads
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "PROTEIN SEQUENCE OF 22-36."]),
[source: PMID:7663175 "Human serum N-acetylmuramyl-L-alanine amidase was purified to homogeneity by a relatively short procedure including affinity chromatography."],
[source: PMID:8605233 "The enzyme was purified from human plasma using a three-step column chromatography procedure."], and the curated tissue specificity
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Strongly expressed in liver and fetal liver, and secreted into serum."]. Reactome agrees:
[source: Reactome:R-HSA-6799977 "PGLYRP2 (also known as PGRP-L) is constitutively produced in the liver and secreted into the blood"].

## 2. Cross-check against the sibling PGLYRP1 review (landed c2066fb9)

Read before finalising. Three points of contact, all consistent, none requiring
disagreement.

1. **The amidase contrast is the same experiment read from the two sides.**
   PGLYRP1's review removes `GO:0008745` and `GO:0009253` and marks `GO:0008270`
   over-annotated, citing [source: PMID:14506276 "The other members of the human PGRP family, PGRP-Ialpha, PGRP-Ibeta, and PGRP-S, do not have the amidase activity."]. That is the same abstract, and the same sentence, that this
   review cites as the *positive* evidence for PGLYRP2: Wang et al. assayed all
   four human PGRPs and found the activity in exactly one of them. I quote that
   sentence on the `GO:0008745` IBA row here so the contrast is explicit in both
   files, and the point also carries the InterPro caveat on `GO:0009253`: the
   same three signatures that justify the mapping for PGLYRP2 land on PGLYRP1,
   PGLYRP3 and PGLYRP4 too, where they are wrong. That defect belongs to those
   entries and is recorded in the PGLYRP1 review; I did not file it again here,
   and I did not edit `genes/human/PGLYRP1/`.
2. **The zinc-triad anchor — checked independently rather than taken on trust.**
   PGLYRP1's `residue_claims` use Q96PD5 as the anchor (His410, His522, Cys530,
   sequence version 1). I read the residues off the `SQ` block of
   `PGLYRP2-uniprot.txt` myself rather than relying on the phylo extract or on
   PGLYRP1: position 410 is **H**, 522 is **H**, 530 is **C**, and the other
   catalytically relevant positions check out too (419 C, 425 C for the
   disulfide, 447 Y, 442 W, and 411 H / 436 H, the two whose alanine mutants
   UniProt records as having no effect). Length 576, matching the entry. The
   anchor is therefore sound, and the triad in PGLYRP2 is **intact**, which the
   family alignment states independently:
   [source: file:human/PGLYRP2/PGLYRP2-phylo.yaml "in the PANTHER 19.0 family alignment PGLYRP2 has H410 at anchor UniProtKB:Q96PD5 H410 (retained), H522 at H522 (retained) and C530 at C530 (retained)."]. No `residue_claims` block is needed
   on this gene, because no row here argues from residue loss — the argument runs
   the other way, and is stated in the `GO:0008745` and `GO:0008270` reasons.
3. **The `GO:0061844` → `GO:0019731` move does not transfer, because the row
   does not exist here.** PGLYRP2's 27 GOA rows contain no antimicrobial-peptide
   or antibacterial-humoral-response term at all (no `GO:0061844`, no
   `GO:0019731`, no `GO:0019730`). The nearest bactericidal-sounding rows are the
   three `GO:0050830` rows, and for them the glycosylated-dimer argument is not
   the right one: PGLYRP1's point was that a glycosylated dimer is not a
   *peptide*, an altitude/term-shape correction to a protein that does kill
   bacteria. PGLYRP2 does not kill them at all
   ([source: PMID:14506276 "PGRP-L has no direct bacteriolytic activity."]), so for this
   gene a bactericidal reading would be the wrong *claim*. That is handled in §4
   by keeping the defense rows non-core on mechanism grounds, not by moving them
   to a peptide term.

## 3. The EC reasoning on the catalytic rows

- `GO:0008745` N-acetylmuramoyl-L-alanine amidase activity carries the EC
  cross-reference **EC:3.5.1.28** (checked live against QuickGO,
  `ontology/go/terms/GO:0008745/complete`, 2026-12-26). UniProt's `DE` line
  carries the same `EC=3.5.1.28`, and so does the WITH/FROM of the
  `GO_REF:0000120` row. Same class (3, hydrolases), same sub-subclass, same
  reaction. **No EC-class conflict exists on any kept, MODIFYed or TOO_GENERAL
  term in this review, and `just validate` did not emit `ec_class_conflict`.**
  The third-party abstract states the EC number itself, which is a useful double
  check: [source: PMID:8605233 "N-Acetylmuramyl-L-alanine amidase (EC 3.5.1.28) cleaves the amide bond between N-acetyl muramic acid and L-alanine in the peptide side chain of different peptidoglycan products."]
- The one EC-shaped error in the record is `GO:0001519` **peptide amidation**
  (NAS, PMID:7663175). GO defines it as "The posttranslational conversion of
  C-terminal glycine-extended peptides to C-terminal alpha-amidated peptides …
  catalyzed by a peptidyl-glycine alpha-hydroxylating monooxygenase and a
  peptidyl-alpha-hydroxyglycine alpha-amidating lyase" (QuickGO, 2026-12-26) —
  i.e. PAM, EC 1.14.17.3 (an oxidoreductase) plus EC 4.3.2.5 (a lyase).
  PGLYRP2 is EC 3.5.1.28, a hydrolase acting on C–N bonds in linear amides. By
  CLAUDE.md's rule a term in another EC class names a *different reaction, not a
  broader one*: amidation **makes** an amide, the amidase **hydrolyses** one.
  The cited reference is a purification paper on the serum *amidase*, so the term
  cannot be what the reference supports; the mechanism is the
  "amidase"→"amidation" label confusion. `REMOVE` plus a `WRONG_TERM` source
  defect against UniProt at `CONFIRMED` confidence — the unread full text of a
  1995 purification paper cannot have demonstrated peptide hormone amidation, so
  this is the "it could not overturn the claim" case. The provider research
  reached the same verdict independently:
  [source: file:human/PGLYRP2/PGLYRP2-deep-research-claude-code.md "GO:0001519 (peptide amidation) looks wrong.** The enzyme hydrolyses an amide bond and does not add an amide group to a peptide."]
- Secondary / in-vitro-only activity, per "measured activity is not
  automatically function": `GO:0140693` molecular condensate scaffold activity
  (IDA, PMID:39946201) was measured on **purified DsRed-tagged truncation
  fragments** — [source: PMID:39946201 "Purified DsRed-tagged PGLYRP2IDR/209–377 triggers the formation of membraneless condensates that colocalize with HBV DNA FAM–Enh II."] — and the control fragment behaves differently
  [source: PMID:39946201 "Meanwhile, condensates induced by DsRed-tagged PGLYRP2IDR do not include HBV DNA FAM–Enh II"]. Real in vitro activity of unknown
  physiological relevance → `MARK_AS_OVER_ANNOTATED`, not `REMOVE` (the
  observation is not disputed) and not `KEEP_AS_NON_CORE` (nothing shows the
  protein evolved to do this).

## 4. Direction of effect

PGLYRP2 destroys the MurNAc–L-Ala bond that NOD2's muramyl-dipeptide motif is
built on, so the textbook direction is **down** on peptidoglycan-driven
inflammation. The curated secondary sources say so with hedges:
[source: Reactome:R-HSA-6799977 "Due to its amidase activity, human PGLYRP2 is thought to reduce inflammatory properties of bacterial peptidoglycan by cleaving it into biologically inactive fragments"] and [source: Reactome:R-HSA-6799981 "The amidase activity of mammalian PGLYRP2 is though to eliminate the pro-inflammatory peptidoglycan and, therefore, prevent over-activation of the immune system and excessive inflammation"] (the typo "is though to" is Reactome's). The 2025 human
work puts a measurement behind it: [source: PMID:40623106 "Humans can also produce an N-acetylmuramyl-l-alanine amidase, known as PGLYRP2 [50], which can abrogate PGBb-derived inflammatory activity by cleaving between MurNAc and l-Ala to release non-immunogenic peptides."] and [source: PMID:40623106 "Serum samples had significant N-acetylmuramyl-l-alanine amidase activity that cleaved saccharide-peptides into individual saccharides and peptides, whereas joint fluid samples exhibited little, if any, such activity"].

**Finding: there is no regulation term, of either sign, among the 27 GOA rows.**
So there was no sign to correct — the direction-of-effect call here is a decision
*not* to assert one, and it is now backed by cached primary abstracts rather than
by the provider's dagger-marked excerpts. The mouse genetics point both ways, in
the same gene, largely from the same laboratory:

- **Pro-inflammatory.** [source: PMID:19218085 "Only PGLYRP-2 among the four mammalian PGRPs displays this proinflammatory function, and PGLYRP-1 is anti-inflammatory."], with the mechanism stated as [source: PMID:19218085 "The sequence of events in peptidoglycan-induced arthritis is activation of Nod2, local expression of PGLYRP-2, chemokine production, and recruitment of neutrophils into the limbs, which induces acute arthritis."]
- **Protective, gut.** [source: PMID:20709292 "Pglyrp1(-/-), Pglyrp2(-/-), Pglyrp3(-/-), and Pglyrp4(-/-) mice are all more sensitive than wild-type mice to DSS-induced colitis"] — and by a microflora-mediated route, which is a further
  reason not to read it as a regulatory activity of the protein.
- **Protective, skin.** [source: PMID:22048773 "We demonstrate that Pglyrp2(-/-) mice (but not Pglyrp3(-/-) and Pglyrp4(-/-) mice) are more sensitive to the development of 12-O-tetradecanoylphorbol 13-acetate-induced psoriasis-like inflammation, whereas Pglyrp1(-/-) mice are less sensitive."]
- **Host defence, lung.** [source: PMID:30837960 "These data suggest a substantial role of PGLYRP2 in the early defense against S. pneumoniae infection"], with
  [source: PMID:30837960 "The higher bacterial load in the PGLYRP2-KO mice was accomplished with lower amounts of proinflammatory cytokines in the lungs."]

Conclusion recorded in the review: `GO:0050728` negative regulation of
inflammatory response, or any sign-specific NOD2-pathway regulation term, is
**not** proposed. The direction is genuinely context-dependent, and in any case
every one of these results is a knockout phenotype, which establishes that the
gene is required and not what the protein does. Recorded instead as a knowledge
gap (catalysis-dependence) plus a matching suggested experiment (a catalytically
dead knock-in).

## 5. Altitude of the defense / immune rows — one case each

GO places `GO:0050830` under `GO:0042742` under `GO:0006952` defense response,
while `GO:0045087` sits under `GO:0006955` immune response in a different
branch; `GO:0050830` is **not** a descendant of `GO:0045087` or `GO:0006955`
(QuickGO `ancestors?relations=is_a,part_of`, 2026-12-26). That settles which
rows can be `TOO_GENERAL` and which cannot.

- **`GO:0050830` defense response to Gram-positive bacterium — the
  not-MODIFY case (×3, KEEP_AS_NON_CORE).** The IDA's own evidence is a binding
  assay: [source: PMID:11461926 "All four human PGRPs bind peptidoglycan and Gram-positive bacteria. Thus, these PGRPs may play a role in recognition of bacteria in these organs."] — it reaches no deeper defense term, so MODIFY is
  not available. The IBA and ARBA IEA rows are propagated and stop at this term
  by construction. `TOO_GENERAL` is also unavailable: no more specific defense
  term is asserted anywhere in this review, so nothing entails it. Not REMOVE —
  the tree is clean and the in vivo claim is independently supported by the
  pneumococcal infection result above, *S. pneumoniae* being Gram-positive.
  Non-core because the *mechanism* is peptidoglycan catabolism, not killing
  ([source: PMID:14506276 "PGRP-L has no direct bacteriolytic activity."]), and because
  the "Gram-positive" restriction reflects which bacteria the 2001 paper tested
  rather than any substrate specificity: the MurNAc–L-Ala bond PGLYRP2 cuts is
  present in Gram-negative peptidoglycan too. I considered generalizing to
  `GO:0042742` on that last point and rejected it — the IDA really did test
  Gram-positive bacteria, and the fly seeds behind the IBA node (PGRP-SA/SC
  type) have genuine Lys-type/Gram-positive specificity.
- **`GO:0006955` immune response — the TOO_GENERAL case (×1).** `GO:0045087`
  innate immune response is asserted on this gene (NAS row, kept) and is a
  strict descendant of `GO:0006955`, so the broader row is true but says
  nothing on its own ("which immune response?"). This is term-level, not a
  judgement on the IBA's evidence, and the action-consistency table sanctions
  exactly this pairing (`TOO_GENERAL ANCESTOR_OF KEEP_AS_NON_CORE` → OK).
- **`GO:0045087` innate immune response — kept at its own altitude
  (KEEP_AS_NON_CORE).** True, and nothing in the review entails it, so it is not
  `TOO_GENERAL`; a NAS author statement reaches no deeper term, so it is not
  `MODIFY`. Peripheral to the catalytic core function.
- **`GO:0016045` detection of bacterium (×2, MARK_AS_OVER_ANNOTATED) — the
  wrong claim, not the wrong altitude.** GO defines detection as "The series of
  events in which a stimulus from a bacterium is received and converted into a
  molecular signal" (QuickGO, 2026-12-26). The conversion step is the whole
  content of the term and nothing shows PGLYRP2 performing it: it is a secreted
  enzyme with no transmembrane segment and no demonstrated signalling output.
  Comparator query (QuickGO annotation search,
  `annotation/search?goId=GO:0016045&evidenceCode=ECO:0000314,ECO:0000315,ECO:0000316,ECO:0000270&taxonId=9606,10090,7227&limit=60`,
  2026-12-26) returns 21 rows: TLR1, TLR2, TLR6, NOD1, NOD2, NLRC4, Naip2/5/6,
  Cd209b, Ssc5d, HLA-A/B/DRB1, Parg — sensors with signalling outputs — plus the
  four human PGRP IDAs from PMID:11461926. A non-zero, varied result, so the
  query shape returns positives and the comparison is real.

## 6. `GO:0016019` peptidoglycan immune receptor activity → `GO:0042834`

Definition (QuickGO, 2026-12-26): "Combining with a peptidoglycan and
transmitting the signal to initiate an innate immune response." Its ancestors
are `GO:0038187` pattern recognition receptor activity → `GO:0038023` signaling
receptor activity → `GO:0060089` molecular transducer activity, so the
signal-transmission half is not decoration — it is where the term lives in the
graph. `GO:0042834` peptidoglycan binding sits under `GO:0005488` binding, a
different branch, so this is a **lateral** MODIFY, which CLAUDE.md lists as a
long-standing use of the action.

Why the binding half is right and the receptor half is not:

- PGLYRP2 has a cleaved signal peptide and **no transmembrane feature** in the
  UniProt feature table; the mature protein was purified as a soluble serum
  glycoprotein. A secreted hydrolase is not positioned to transduce a signal.
- The cited paper's own conclusion is hedged to recognition, not signalling
  (quote in §5), and `GO:0042834` peptidoglycan binding is annotated IDA from
  **the same paper** for this gene, so the replacement asserts nothing new.
- **Comparator / annotation-practice query** (QuickGO annotation search,
  2026-12-26). Query 1, confirming the query shape can return positives:
  `annotation/search?goId=GO:0016019&limit=100` → **511 annotations**, so the
  term is in live use. Query 2, experimental evidence only:
  `annotation/search?goId=GO:0016019&evidenceCode=ECO:0000314,ECO:0000315,ECO:0000353,ECO:0000316,ECO:0000270,ECO:0000269&limit=50`
  → **5 hits**: PGLYRP1, PGLYRP2, PGLYRP3 and PGLYRP4, all human, all `IDA`,
  all from PMID:11461926, all assigned by UniProt; plus *Drosophila* PGRP-LC,
  `IMP`, PMID:15142531, FlyBase. The other 506 rows are IEA or IBA.
  Reading: per CLAUDE.md, the same row made across a whole family from one paper
  is a deliberate curation practice, not a slip — the curator applied the
  family-level "pattern recognition molecule" framing of the 2001 title to all
  four paralogs. The only independent, mutant-based support is PGRP-LC, which is
  the receptor whose loss abolishes IMD-pathway activation by peptidoglycan:
  [source: PMID:15142531 "Recognition of peptidoglycan required the stem-peptide sequence specific to gram-negative peptidoglycan and the receptor PGRP-LC."]
  That is the role the term is for, and it is not PGLYRP2's. So the problem is
  the term's meaning for this gene, not its depth.

Recorded as a `WRONG_TERM` source defect against UniProt at `PROBABLE`
confidence with `requested_change: CHECK`, not `CONFIRMED`: the 2001 full text
is not in the cache and could in principle contain a signalling assay the
abstract does not mention. Same treatment, same reason, for the `GO:0016045`
IDA. Note that the cached abstract does not say PGRP-LC is *transmembrane* — it
says it is the required receptor — so the review's prose was corrected during the
support pass (§10) to claim only what the quote carries.

## 7. Membrane rows: predicted, and contradicted

`GO:0016020` membrane appears twice — NAS on PMID:11461926 and IEA via
`UniProtKB-SubCell:SL-0162`, which propagates the record's own
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "SUBCELLULAR LOCATION: Secreted. Membrane."]. The whole chain traces to one 2001 sequence prediction:
[source: PMID:11461926 "PGRP-L, PGRP-Ialpha, and PGRP-Ibeta have 576, 341, and 373 amino acids coded by five, seven, and eight exons on chromosomes 19 and 1, and they all have two predicted transmembrane domains."] — the authors' own word is
*predicted*. Against it: UniProt's current feature table contains `SIGNAL 1..21`,
`CHAIN 22..576`, a `DOMAIN` and a disordered `REGION` and **no `TRANSMEM`
feature at all**; the mature N-terminus was sequenced from serum starting at
residue 22; and the enzyme behaves as a soluble glycoprotein in serum and
plasma. The provider research reads it the same way:
[source: file:human/PGLYRP2/PGLYRP2-deep-research-claude-code.md "The 2001 paper inferred two transmembrane domains from sequence prediction [1]. A cleaved N-terminal signal peptide and a soluble serum form argue against an integral membrane protein."]. Both rows `REMOVE`, with a `WRONG_STATEMENT` source defect
(`PROBABLE`, `CHECK`) asking UniProt to drop "Membrane" from the
subcellular-location line and the Membrane keyword with it.

Note on the CLAUDE.md ER / transit policy: it does not bite here, because there
is **no** ER, Golgi or vesicle row in this gene's GOA. I did not add one. A
signal-peptide protein that is secreted passes through the ER by definition and
that transit is not residence, so no topology-forced `GO:0005789` row was
created.

## 8. Extracellular rows, and a trap avoided

Four rows carry `GO:0005576` extracellular region (IBA, IEA from
`UniProtKB-SubCell:SL-0243`, and two Reactome TAS rows). All ACCEPT: this is
where the enzyme works, and it is supported by purification of the native
protein from serum and from plasma, by the curated tissue-specificity statement,
by the 2025 serum-activity measurement, and by Reactome.

I started to propose a `NEW` `GO:0005615` extracellular space row as the
deeper, blood-plasma-shaped term — and checked it against a live service first,
as CLAUDE.md demands. **`GO:0005615` is obsolete**: QuickGO returns
`"isObsolete": true`, name "obsolete extracellular space", comment "This term
was obsoleted because it represents the same concept as extracellular region;
GO:0005576", obsoleted 2026-03-06 with `replaced_by GO:0005576` (checked
2026-12-26). The repo's `cache/go/terms.csv` still carries the live label
"extracellular space" (retrieved 2026-05-08), so the offline `obsolete ` prefix
signal would **not** have caught it — exactly the failure mode CLAUDE.md warns
about ("a clean result proves nothing"). Consequence: `GO:0005576` is now the
deepest available term for a secreted plasma protein, so there is nothing to
refine to, no NEW row, and no `TOO_GENERAL` call on the four rows. (I did not
edit `cache/go/terms.csv`; refreshing it is a dedicated cache PR.)

`GO:0070062` extracellular exosome (HDA, PMID:23533145) is a different matter.
PGLYRP2 does not appear in the cached full text — the identification is in
Supplemental Table 2 — and the study is shotgun MS of exosomes pelleted from
expressed prostatic secretions in urine: [source: PMID:23533145 "In pooled EPS-urine exosome samples, ~900 proteins were detected."]. The authors themselves flag
the co-purification problem: [source: PMID:23533145 "Certainly the presence of high abundant contaminating proteins, in exosome preparations from cancer-related biofluids such as EPS-urine, must be taken into account and further verified before generalizing their presence to a clinical association with the cancerous condition."]. An abundant soluble plasma/secreted protein in a body-fluid vesicle
pellet is the textbook case of that caveat, so `MARK_AS_OVER_ANNOTATED` — the
protein is extracellular (accepted on four rows), just not shown to be a vesicle
component.

## 9. IBA rows — the tree

`PGLYRP2-phylo.yaml` covers all five IBA rows. Every one hangs off the same
PAINT node, PTN002475783, a speciation node at Bilateria with 120 leaves in 27
species, 14 steps above PGLYRP2 across 1 duplication. For each row the seeds
[source: file:human/PGLYRP2/PGLYRP2-phylo.yaml "sit in 2 of the 2 branches below the node, so the node is their common ancestor"],
the target is inside the clade the seeds span
(`target_in_seed_clade: true`), 3 seeds share PGLYRP2's own branch
(PTN008314965), and [source: file:human/PGLYRP2/PGLYRP2-phylo.yaml "paint_losses_on_path: []"]. `just paint-losses human PGLYRP2` reports "No IRD
or IKR loss on this gene's lineage.", so no row is kept under a withdrawn IBD
and no `propagation_review.paint_losses` entry is needed.

PGLYRP2 is **itself a seed** on three of the five rows (`GO:0008745`,
`GO:0016019`, `GO:0050830`): [source: file:human/PGLYRP2/PGLYRP2-phylo.yaml "PGLYRP2 is itself a seed: its own experimental annotation is among the evidence for the node."]. Per CLAUDE.md that is expected and is a marker of experimental
grounding on the target, never circularity; nothing here is marked
`CIRCULAR_OR_REDUNDANT`.

The nearest seed on the amidase row is a zebrafish co-orthologue, not a distant
paralogue: [source: file:human/PGLYRP2/PGLYRP2-phylo.yaml "The nearest, ZFIN:ZDB-GENE-071227-1 (DANRE), joins PGLYRP2 at PTN002592632, a speciation node at Euteleostomi, at tree distance 1.446; 49% identity over 229 aligned columns, which span 40% of PGLYRP2 and 50% of the seed."]

The only IBA row I argue with is `GO:0016019`, and the argument is about what
the term *means* for a secreted enzyme rather than about where the node sits;
the adverse facts (self-seed, inside the seed clade, seeds on its own branch)
are quoted on that row and answered in its `reason`. A `propagation_review`
accompanies it (`TERM_SCOPING_PROBLEM`; `ROLE_CONFLATION` +
`FUNCTIONAL_DIVERGENCE`) with the node and the PGRP-LC seed as
`source_entities`, both `SUPPORTS_SOURCE_BUT_NOT_TARGET`.

## 10. Support pass: does each quote establish the sentence above it?

Run after the review validated, per the batch lesson that a verbatim quote which
does not support its claim is the defect `just validate-quotes` cannot see. All
27 rows re-read against their `supported_by`. Nine changes:

1. `GO:0005576` IBA — `reason` claimed the tree supports the placement with no
   tree quote on the row. **Added** the row's phylo `summary`.
2. `GO:0005576` TAS (R-HSA-6799977) — `reason` claimed Reactome states the
   scavenger direction. **Added** that Reactome sentence.
3. `GO:0005576` TAS (R-HSA-6799981) — the quote had to be cut short of the dimer
   clause, because the cached entry spells "non-disulfide‑linked" with a
   non-breaking hyphen (U+2011) that a verbatim quote cannot reproduce. The
   `summary` was reworded and the `reason` now **says so explicitly**, with the
   dimer claim carried by the 1995 gel data instead. This is the one place where
   the available quote is imperfect.
4. `GO:0008745` IBA — `reason` cited seed counts and the nearest-seed identity
   that the truncated phylo quote did not contain. **Extended** the quote and
   **added** the nearest-seed sentence.
5. `GO:0008745` IDA — `reason` listed "the plasma enzyme was shown by mass
   spectrometry … to be this gene's product" as one of four strands, unquoted on
   that row. **Added** the PMID:16054449 mass-spectrometry sentence.
6. `GO:0016019` IBA — `reason` and the `propagation_review` comments called
   PGRP-LC a *transmembrane* receptor, which the cached abstract does not say.
   **Reworded** to "the receptor whose loss abolishes Imd-pathway activation by
   peptidoglycan", which is what PMID:15142531 establishes. (The claim that
   *PGLYRP2* has no transmembrane feature stands: that is read off the UniProt
   feature table, and the `SIGNAL 1..21` quote is on the row.)
7. `GO:0042834` IEA — the second quote was the amidase-reaction sentence, which
   supports binding only by implication. **Repointed** to [source: PMID:7663175 "The enzyme is unable to hydrolyze this muramylpeptide when it is attached as a ligand to the gel, whereas a high affinity is conserved."], which is direct
   binding evidence and in fact separates affinity from turnover.
8. `GO:0050830` IBA — same truncation problem as (4). **Extended** the phylo
   quote and **added** the `paint_losses_on_path: []` line, which the `reason`
   relies on.
9. `GO:0050830` IDA — `reason` said the null mice "die earlier", which the quoted
   sentence does not carry. **Dropped** the clause rather than adding a quote,
   since the bacterial-load quote already carries the point.

Everything else passed: each remaining quote states the thing its sentence
claims, and the three absences-of-evidence the review relies on (no `TRANSMEM`
feature, no signalling assay, PGLYRP2 not named in the exosome paper's cached
text) are stated as record inspections rather than dressed up as quotations.

Tooling note worth recording: **`just validate-quotes` with no arguments does
not scan gene reviews** — its default globs cover modules, families, GO-CAMs,
rules and projects. This file's quotes are checked by the Reference-validation
step of `just validate human PGLYRP2`, and directly by
`uv run python -m ai_gene_review.validation.quote_check
genes/human/PGLYRP2/PGLYRP2-ai-review.yaml`, which reports **88 quotes verified;
0 not found, 0 with a missing source, 0 citing only UniProt DR GO lines, 0
blocking, 0 baselined, 0 unchecked**.

## 11. `NEW`: none proposed

Candidates considered and rejected:

- `GO:0042742` defense response to bacterium — a strict **ancestor** of
  `GO:0050830`, which the gene already carries on three rows. CLAUDE.md:
  "Reject a term that is an ancestor or descendant of another you are proposing,
  or of one the gene already carries."
- `GO:0005615` extracellular space — obsolete (§8).
- `GO:0050728` negative regulation of inflammatory response, and sign-specific
  NOD2-pathway regulation terms — direction not settled (§4).
- A deeper peptidoglycan-catabolism term — `GO:0009253` peptidoglycan catabolic
  process is already on the gene and is the right depth. On the participation
  test it passes cleanly, which is unusual for a substrate-adjacent gene: GO
  places `GO:0009253` under `GO:0009056` catabolic process and `GO:0000270`
  peptidoglycan metabolic process (QuickGO, 2026-12-26), and the cleaving is
  done **by PGLYRP2 itself**, so the gene is the catalyst, not the substrate.
  (Compare the AGT case: there the term named the cleaving and the gene was what
  got cleaved. Here the roles are the other way round — which is why no NEW is
  needed, the row already exists and is accepted.)
- Context on `GO:0009253`: a QuickGO query for the term in human
  (`annotation/search?goId=GO:0009253&taxonId=9606&limit=50`, 2026-12-26)
  returns 13 rows — PGLYRP2, PGLYRP1, PGLYRP3, PGLYRP4, LYG1 and LYG2 — every
  one `IEA GO_REF:0000002` from InterPro. For PGLYRP2 the mapping is right for an
  independent reason (it is the one family member with the measured activity);
  that the same mapping also lands on PGLYRP1/3/4, which the same paper shows
  lack the activity, is a problem for those entries and not for this one. I did
  not touch them.

## 12. Disagreements with the provider deep research

Recorded in `reference_review` on
`file:human/PGLYRP2/PGLYRP2-deep-research-claude-code.md`. Relevance HIGH,
correctness VERIFIED on the claims this review relies on. Two caveats, neither
an error in its text:

1. Most of its in vivo table is marked †
   [source: file:human/PGLYRP2/PGLYRP2-deep-research-claude-code.md "seen only as search excerpts"]. I
   fetched and read those papers before using any of them, and they are now
   cached (§ header table). Used only for the direction-of-effect judgement.
2. Its numbered "## Citations" URL list is offset from its "## References" list
   (URL 9 is the ScienceDaily link belonging to reference 8), so a citation
   number in the prose must be resolved against the References list. No claim
   changes.

I adopt its two explicit curation calls (`GO:0001519` wrong, `GO:0016020`
prediction-only) and go further than it did on `GO:0016019`, which it left as
"deserves scrutiny … The full text should be read before any change" — I MODIFY
it on the term-definition and annotation-practice grounds in §6, and flag the
full-text question as a source defect at `CHECK` rather than asserting a
correction.

## 13. Action tally (27 rows)

| Action | n | Terms |
|---|---|---|
| ACCEPT | 11 | GO:0005576 ×4, GO:0008745 ×4, GO:0009253, GO:0042834 ×2 |
| KEEP_AS_NON_CORE | 5 | GO:0008270, GO:0045087, GO:0050830 ×3 |
| MARK_AS_OVER_ANNOTATED | 4 | GO:0016045 ×2, GO:0070062, GO:0140693 |
| MODIFY | 3 | GO:0016019 ×3 → GO:0042834 |
| REMOVE | 3 | GO:0001519, GO:0016020 ×2 |
| TOO_GENERAL | 1 | GO:0006955 |
| NEW | 0 | — |

No PENDING, no UNDECIDED: every row had either cached primary text, a curated
UniProt or Reactome statement, or a tree extract sufficient to decide it.

Source defects filed, four in all: `GO:0001519` WRONG_TERM against UniProt
(CONFIRMED, DELETE_ROW); `GO:0016019` WRONG_TERM against UniProt (PROBABLE,
CHECK, corrected value `GO:0042834`); `GO:0016045` WRONG_TERM against UniProt
(PROBABLE, CHECK, no corrected value); and `CC:SUBCELLULAR LOCATION`
WRONG_STATEMENT against UniProt (PROBABLE, CHECK) on the Membrane half of
[source: file:human/PGLYRP2/PGLYRP2-uniprot.txt "Secreted. Membrane."].
