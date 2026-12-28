# CYP4B1 (human, UniProt P13584) — review notes

## Why this gene is unusual

CYP4B1 is the one mammalian cytochrome P450 whose **human ortholog has never been
shown to catalyse anything**. Every catalytic GO annotation on P13584 is an electronic
or curator-judged transfer from the rabbit (P15128), rat (P15129) or mouse (Q64462)
ortholog, all three of which carry genuine IDA rows for the same terms. The human
protein carries a serine where every other known CYP4B1 — and every other human P450 —
has a proline, at meander position 427, and three independent groups have assayed the
native human enzyme and found no activity. So this review is an over-propagation case
with unusually direct experimental refutation **on the target species**, not a
sequence-based argument.

## Key papers

### The human/rabbit species difference and P427S

- **PMID:9737862** (Zheng, Fisher, Yokotani, Fujii-Kuriyama, Rettie, *Biochemistry* 1998;
  abstract only in cache). The founding paper. An invariant meander proline two residues
  N-terminal to the distal Arg of the ERR triad "occurs as a serine in the sequences derived
  from human CYP4B1 gDNA and both human lung and placental CYP4B1 cDNAs". Reversion
  Ser427→Pro "conferred the ability to incorporate heme on the human placental enzyme";
  the reciprocal rabbit Pro422→Ser "abolished heme incorporation". Only the Pro variants
  "supported lauric acid hydroxylation preferentially at the omega-position", at
  17–21 min⁻¹, with C8–C10 ω-hydroxylation and no testosterone hydroxylation. Conclusion:
  "Native human CYP4B1, expressed in vivo, is likely to be functionally impaired if Pro427
  is required for holoenzyme expression in mammalian cells."
- **PMID:25247810** (Wiek et al., *Biochem J* 2015; full text). "native human CYP4B1 with a
  serine residue at position 427 is unable to bioactivate 4-IPO and does not cause
  cytotoxicity in HepG2 cells and primary human T-cells that overexpress these enzymes".
  Results: "the native human CYP4B1 S427 protein did not cause cytotoxicity, even at the
  highest concentration of 4-IPO used (290 µM)". Protein half-life: "The human native
  protein (h-S427) has the shortest half-life of only ~9 hours" versus >75 h for rabbit
  P422. Codon optimisation did not rescue activity, excluding mRNA stability. Rescue needs
  S427P **plus** 12 further substitutions (R124K/E130D/L135F/V154I/T158A/E159D/E170K/N190D/
  R199K/T202S/D217E/L226I, the "P+12" enzyme) to match rabbit. "In the human native S427
  CYP4B1 protein, none of the six sections from the rabbit protein restored any functional
  activity of the human protein towards 4-IPO."
- **PMID:40577420** (Hüsken et al., *PLoS Genet* 2025; full text). 14 primate orthologs
  assayed. "the CYP4B1 orthologs of Homo sapiens and Denisovan, both carrying the
  inactivating p.P427S alteration, were not able to activate 4-IPO or PK in neither HuH-7
  (Fig 3B) nor HepG2 cells". Recombinant enzymes from *E. coli*: "Only the CYP4B1 orthologs
  from OWMs and prosimians as well as the rabbit enzyme were capable of hydroxylating LA and
  metabolizing 4-IPO, whereas the CYP4B1 orthologs from apes and humans were completely
  inactive". "As the CYP4B1 orthologs of apes and humans did not display any peaks at 450 nm
  in the CO-difference spectra, we used SDS-PAGE and western blotting to verify their soluble
  expression". Loss happened independently across hominoids: p.P427S (humans/apes-wide at the
  human clade), p.V71G (Denisovan), p.R106C (apes), p.R244H (bonobo, orangutan, gibbon) and a
  gorilla-specific exon deletion; a chimeric full-length gorilla enzyme was still inactive.
  **Localisation:** "revealed that the CYP4B1 fusion proteins of the rabbit, the mouse lemur,
  the bonobo, and the Homo sapiens (p.P427S) were all correctly located in the endoplasmic
  reticulum (ER) of the cells" — the only direct localisation evidence on the human protein.
  (Caveat: EGFP fusions overexpressed in HuH-7, scored on fluorescence pattern with nuclear
  and F-actin counterstains, not an ER marker.)
- **PMID:36768362** (Röder et al., *Int J Mol Sci* 2023; review, full text). The field's own
  summary: "In contrast to other species studied to date, no catalytic activity has been
  demonstrated for the native human enzyme (hCYP4B1) so far", and "the physiological function
  of CYP4B1 in humans is still unclear and consequently it is classified as an “orphan P450”".
  Also: "this conversion of 4-IPO 25 cannot be catalyzed (<1%) by native hCYP4B1 compared with
  rCYP4B1". Importantly for the pseudoenzyme call, the lesion is **not** an active-site lesion:
  "Sequence conservation between rCYP4B1 and hCYP4B1 is high (86.2% identity), and most
  importantly, the amino acids in the active center are identical"; S427 is >15 Å from the heme
  and sits on the surface, so the defect is in meander/backbone stability and holoenzyme
  assembly.

### The dissenting report

- **PMID:11396967** (Imaoka et al., *BBRC* 2001; abstract only). Human CYP4B1 expressed in
  transgenic mouse liver: "Hepatic microsomes of transgenic mice catalyzed omega-hydroxylation
  of lauric acid and also activated 2-aminofluorene (2-AF) … to mutagenic compounds detected by
  an umu gene expression assay", inhibited by CYP4B1 antibody; a CYP4B1–NADPH-P450-reductase
  fusion in yeast did the same. "This is the first report to indicate catalytic activities of
  human CYP4B1." PMID:25247810 explicitly calls this "conflicting data". The construct's
  residue 427 identity is not stated in the abstract, which is the obvious thing to check.
  **This is why the generic P450-class terms are MARK_AS_OVER_ANNOTATED rather than REMOVE in
  this review, while the terms naming the specific reactions that three groups assayed and did
  not detect are REMOVEd.**

### Heme — the one molecular function with direct human evidence

- **PMID:2574990** (Nhamburo et al., *Biochemistry* 1989; abstract only). The cDNA cloning
  paper and the source of the `GO:0019825` oxygen-binding TAS. Expressed from a vaccinia vector
  in human cell lines, "The expressed enzyme had an absorption spectrum with a lambda max at
  450 nm when reduced and complexed with carbon monoxide, typical of other cytochrome P450s."
  A reduced-CO Soret band at 450 nm requires heme with cysteine-thiolate ligation, so the human
  protein **does** assemble a P450 chromophore in a mammalian cell. The same paper reports that
  "human IVB1 was unable to activate the promutagen 2-aminofluorene" and that "Human lung
  microsomal P450s were also unable to metabolize this compound despite the presence of IVB1
  mRNA in three out of four human lungs analyzed" — i.e. the inactivity was visible in 1989,
  in human lung microsomes as well as in the recombinant enzyme.
- Tension to record honestly: 1989 saw the chromophore in human cells, while PMID:9737862 saw
  no heme incorporation in insect cells and PMID:40577420 saw no 450 nm peak from *E. coli*.
  The mammalian-cell result is the most physiologically relevant, and the UniProt feature table
  places the full set of heme contacts plus the axial Cys453 in the human sequence. Reading:
  heme binding is real but holoenzyme yield/stability is poor; the terms "iron ion binding"
  and "oxygen binding" follow from the same heme and add nothing beyond it.

### Isoforms

- **PMID:26355749** (Schmidt et al., *PLoS One* 2015; full text). A CAG insertion at the
  intron 5/exon 6 boundary creates an in-frame extra splice acceptor in hominoids:
  "We further demonstrated that the CYP4B1 enzyme with insSer207 is the dominant isoform (76%)
  in humans." The insertion is functionally neutral for 4-IPO metabolism and stability:
  "Therefore, the Ser207 insertion does not rescue the P450 functional activity of human CYP4B1
  that has been lost during evolution." Note that UniProt's **isoform 2** (P13584-2, VSP_038419,
  H206→HS) is this dominant form and is the MANE-Select transcript (ENST00000371923.9 /
  NP_001093242.1), while the displayed sequence is isoform 1. No GOA row carries an `isoform:`
  qualifier, and none is warranted: the two isoforms behave identically.

### Population genetics

- **PMID:12142726** (Lo-Guidice et al., *Pharmacogenetics* 2002; abstract only). CYP4B1*2 carries
  AT881-882del, a frameshift with a premature stop. "Forty-two subjects were found homozygous for
  the AT881-882 deletion, which suggests that about 2% of individuals should be unable to develop
  metabolic reactions mediated by CYP4B1." So on top of the species-level inactivity, ~2% of this
  cohort make no full-length protein at all.

### The orthologs that the propagation comes from (all genuinely active)

QuickGO on the three WITH/FROM donors confirms their experimental grounding, so the propagation
failure is in the *target*, not the source:

| Donor | Taxon | Experimental rows relevant here |
|---|---|---|
| UniProtKB:P15128 | 9986 *Oryctolagus cuniculus* | GO:0140981 IDA PMID:9675139; GO:0019395 IDA PMID:9675139; GO:0016712 IDA PMID:28167536, PMID:31801692, PMID:9675139; GO:0120252 IDA PMID:9675139 |
| UniProtKB:P15129 | 10116 *Rattus norvegicus* | GO:0120503 / GO:0140981 IDA PMID:2229008; GO:0018879 IDA PMID:9310344; GO:1901363 **IPI** PMID:8248926 |
| UniProtKB:Q64462 | 10090 *Mus musculus* (pairs with ensembl:ENSMUSP00000099768) | GO:0120503 / GO:0140981 / GO:0006805 / GO:0019395 IDA PMID:7639529 |

- **PMID:9310344** (Imaoka et al. 1997, cached) is the IDA behind rat `GO:0018879 biphenyl metabolic
  process`: "Ten forms of purified rat P450s including rat CYP4B1 were used in the umu test for 2-NA,
  DMAB, and DCB. CYP4B1 had the highest activity toward DMAB and DCB." DMAB (3,2'-dimethyl-4-aminobiphenyl)
  and DCB (3,3'-dichlorobenzidine) are substituted biphenyls, so the rat row is sound; it is the transfer
  to human that fails.
- The rat `GO:1901363 heterocyclic compound binding` row is an **IPI on PMID:8248926**, a rat lung
  4-ipomeanol toxicology paper. IPI is for physical interaction with another gene product, so an IPI
  supporting binding of a small heterocycle is itself an odd evidence code; whatever it was meant to
  record, Ensembl Compara projected a term that names no ligand onto human. Flagged as a query, not
  a claim — the full text was not read. (The row is **assigned by RGD**, not UniProt, and its
  With/From is `CHEBI:173764` 4-ipomeanol; see Independent review fixes, point 2.)

## Verdicts, by group

1. **Generic P450-class MF terms** — `GO:0004497` monooxygenase (IEA + Reactome TAS), `GO:0016705`,
   `GO:0016712` (IEA + ISS). **MARK_AS_OVER_ANNOTATED.** The protein genuinely has the P450 fold,
   the conserved active-site residues and the axial cysteine, and the 1989 CO spectrum shows it can
   hold heme; but no monooxygenation by the native human enzyme has ever been demonstrated, so these
   rows record a signature and an EC/RHEA mapping rather than an observed activity. Not REMOVEd
   because an as-yet-unidentified substrate cannot be excluded for an orphan P450 whose active site
   is intact, and because PMID:11396967 reports activity.
2. **Substrate-naming MF terms** — `GO:0120502`, `GO:0120503` (×3), `GO:0140981` (×4).
   **REMOVE.** These name exactly the reactions that were assayed on the native human protein and
   not detected: lauric-acid (C12) ω- and ω-1-hydroxylation and medium-chain fatty-acid
   ω-hydroxylation, negative in insect-cell membranes (1998), in HepG2/HuH-7 cells (2015) and for
   recombinant enzyme with rabbit as positive control in the same assay (2025).
3. **Catalysis-dependent BP terms** — `GO:0006805` xenobiotic metabolic process (IEA + ISS),
   `GO:0018879` biphenyl metabolic process, `GO:0019395` fatty acid oxidation (IEA + 2 ISS).
   **REMOVE.** Each depends on an activity the human protein does not have; 2-aminofluorene
   activation specifically was negative for the recombinant human enzyme and for human lung
   microsomes in 1989.
4. **Reactome TAS BP** — `GO:0006631` fatty acid metabolic process. **SUPERSEDED (now REMOVE; see
   Independent review fixes, point 1).** As first written: **MARK_AS_OVER_ANNOTATED**
   rather than REMOVE: reactome.org is unreachable here, so what R-HSA-211935 actually asserts about
   CYP4B1 could not be read. Its placement can only rest on the same inferred ω-hydroxylase activity.
5. **Cofactor/ligand MF terms** — `GO:0020037` heme binding **ACCEPT** (direct human evidence, see
   above; the only MF the human protein is shown to have); `GO:0005506` iron ion binding and
   `GO:0019825` oxygen binding **KEEP_AS_NON_CORE** (both are properties of the same bound heme;
   the oxygen half is SUPERSEDED — now MARK_AS_OVER_ANNOTATED, see Independent review fixes,
   point 3);
   `GO:1901363` heterocyclic compound binding **MARK_AS_OVER_ANNOTATED** (names no ligand, rests on
   an Ensembl projection of a rat IPI row, and is not entailed by the heme row — in current GO
   `GO:0020037` is_a `GO:0046906` tetrapyrrole binding is_a `GO:0005488` binding, with
   `GO:1901363` on a different path, checked in OLS — so TOO_GENERAL would be wrong here).
6. **Cellular component** — `GO:0005789` endoplasmic reticulum membrane (IEA SubCell + Reactome TAS).
   **ACCEPT** both. Now backed by direct human evidence (PMID:40577420 Fig 4H) rather than transfer
   alone; the protein has an N-terminal membrane anchor (deleted in PMID:40577420 to get soluble
   expression in *E. coli*) and UniProt gives ER membrane and microsome membrane. Per the batch
   policy the human evidence is cited on the existing rows, not added as a duplicate NEW row.

## No NEW rows

**SUPERSEDED — see Independent review fixes, point 4: a NOT row for `GO:0140981` was added, and
the blocker stated below was a misreading of the validator.**

Nothing is proposed. The natural thing to add for a pseudoenzyme — a `NOT` row for the
ω-hydroxylase activity, with rabbit as the positive control in the same assay
(`projects/PSEUDOENZYMES.md`, "Proposed NOT annotations") — is blocked: the validator forbids
action `NEW` for any term already present in GOA, and `GO:0140981`/`GO:0120503` are present. The
parent `GO:0120250` would be an ancestor of a term already carried, which CLAUDE.md also forbids.
Raised as a `suggested_questions` entry instead.

The 2025 reports that CYP4B1 suppresses JAK-STAT3 signalling and attenuates cardiac hypertrophy
(PMID:40924729, PMID:40056338; Affinage rates the first "Low") rest on overexpression and knockdown
phenotypes, which establish necessity/sufficiency in a cell line, not that CYP4B1 performs a step of
those processes. They are leads for a non-catalytic function in an otherwise orphan P450, not grounds
for a `NEW` process term.

## Source defects recorded

- **UniProt P13584, MISSING_STATEMENT (CC:CAUTION), ADD, PROBABLE.** The entry's `CC FUNCTION` block
  asserts ω/ω-1-hydroxylation, xenobiotic bioactivation and 7-ethoxycoumarin O-dealkylation entirely
  `By similarity` to P15128/P15129/Q64462 and carries **no CAUTION** about the human enzyme's natural
  inactivity, although that is the single best-established fact about this protein and is what drives
  the ISS rows this review removes. A CAUTION naming p.P427S and PMID:9737862 / PMID:25247810 /
  PMID:40577420 would stop the whole cascade at source. (`projects/UNIPROT_CAUTION_NOTE.md` is exactly
  this pattern, in reverse: a missing CAUTION where one is warranted.)
- **UniProt P13584, WRONG_STATEMENT (CC:TISSUE SPECIFICITY), CHECK, SUSPECTED.** "Detected in the liver
  and lung (at protein level)." is keyed to `ECO:0000269|PubMed:12695542`. That paper is about goat
  CYP4B2; its abstract reports only that "Western blotting studies demonstrated that CYP4B enzymes were
  selectively expressed in lung tissues of rabbits, rats, and mice", and its human content is the cloning
  of the insSer207 cDNA variant from lung. The 1989 paper found CYP4B1 mRNA "undetectable in livers from
  14 individuals", and UniProt's own HPA cross-reference reads "Tissue enhanced (lung)". The full text was
  not read, so this is a query (CHECK/SUSPECTED), not a claim: the liver half of the statement, and
  whether human protein-level detection is in that paper at all, need checking.

## Open questions

1. Which residue 427 did the Imaoka 2001 construct carry, and can lauric-acid ω-hydroxylation by
   native human CYP4B1 be reproduced in a mammalian expression system? This is the one result standing
   against "no catalytic activity has been demonstrated".
2. Does human CYP4B1 metabolise anything? The active site is identical to rabbit's, the protein folds,
   reaches the ER and can hold heme; a broad substrate screen on the native (not S427P) human enzyme in
   a mammalian system is the missing experiment.
3. Is there a non-catalytic function (the JAK-STAT3 and cardiac-hypertrophy reports), and does it need
   heme?
4. Why was CYP4B1 inactivated independently at least five times in hominoids? PMID:40577420 frames this
   as positive selection for loss; the selective agent is unknown.
5. Should GO carry `NOT` rows for the ω-hydroxylase terms on P13584, given rabbit/monkey positive
   controls in the same assays?

## Process notes

- No IBA rows in GOA (UniProt's own cross-reference reads "PAN-GO; P13584; 0 GO annotations based on
  evolutionary models"), so no PANTHER tree extract is needed and no IBA is overruled here.
- reactome.org is unreachable in this environment, and the repository's local `reactome/` cache holds
  no entry for either id (checked): R-HSA-211924 and R-HSA-211935 keep
  `TODO: Fetch title` and nothing is quoted from them.
- GO ids authored in this review (`GO:0020037`, `GO:0005789`, `GO:0019825`) were checked live in OLS
  and are not obsolete; `GO:0020037`'s ancestor path was read there to settle the `GO:1901363` question.

## Independent review fixes

Applied after an independent reviewer read the YAML. Where these conflict with anything
above, these supersede it; the superseded statements are named below.

1. **`GO:0006631` fatty acid metabolic process: MARK_AS_OVER_ANNOTATED → REMOVE.**
   *Supersedes verdict group 4 above.* `GO:0019395` fatty acid oxidation is a descendant of
   `GO:0006631`, and both rows rest on the same refuted chemistry: medium-chain ω- and
   (ω-1)-hydroxylation, absent from the native human protein in three studies with active
   orthologs positive in the same experiments. The split was justified only by provenance
   (R-HSA-211935 could not be read), which says nothing about the gene, so the two actions are now
   aligned on the biology. `PMID:11396967` is handled the same way on both: it is the report that
   keeps the *generic* P450-class terms (`GO:0004497`, `GO:0016705`, `GO:0016712`), where no
   substrate is named, at MARK_AS_OVER_ANNOTATED, and it is not enough to hold a term that names
   the reaction three groups assayed and did not detect — the same judgment already made for
   `GO:0140981`, `GO:0120502` and `GO:0120503`. The unreadability of R-HSA-211935 is now recorded
   as a limit on the review, not as a reason for the action.
2. **`GO:1901363` source defect repointed from UNIPROT to RGD.** QuickGO
   (`geneProductId=P15129&goId=GO:1901363`) returns exactly one row: `IPI`, `PMID:8248926`,
   **assignedBy RGD**, With/From `CHEBI:173764` (4-ipomeanol, confirmed in OLS). So RGD is the
   group that would fix it, and the With/From is a small molecule, which an IPI (physical
   interaction with another gene product) cannot take — strengthening the evidence-code query. Still
   `SUSPECTED` / `CHECK`: the full text of PMID:8248926 was not read. `RGD` is a permissible value of
   `SourceResourceEnum` in `src/ai_gene_review/schema/gene_review.yaml`.
3. **`GO:0019825` oxygen binding: KEEP_AS_NON_CORE → MARK_AS_OVER_ANNOTATED.** *Supersedes verdict
   group 5 and the "terms iron ion binding and oxygen binding follow from the same heme" reading
   above, for the oxygen term only.* The CO-as-O2 step is dropped: PMID:2574990 reports a reduced-CO
   Soret band, which identifies a heme-thiolate P450 and says nothing about dioxygen — CO and O2 are
   different ligands, and the paper neither assayed O2 binding nor stated it. What is left is the
   generic ferrous heme-thiolate property, i.e. an inference from fold and cofactor of exactly the
   kind this review downgrades for the P450-class terms, naming the first step of a cycle this
   protein cannot complete (and recombinant human enzyme gave no 450 nm peak at all in *E. coli*,
   PMID:40577420). Keeping it non-core would assert a ligand-binding event never observed for this
   protein; REMOVE would overstate the other way, since the chromophore is real. `GO:0005506` iron
   ion binding is unchanged: the iron is the heme iron, and heme binding is directly evidenced.
4. **NEW NOT row added: `GO:0140981` medium-chain fatty acid ω-hydroxylase activity, NOT, IDA,
   PMID:40577420.** *Supersedes the "No NEW rows" section above, whose stated blocker was wrong.*
   The validator's novelty check compares negation polarity: an `action: NEW` row conflicts only
   with a GOA row of the same polarity (`_qualifier_is_negated(ann.qualifier) == negated` in
   `src/ai_gene_review/validation/goa_validator.py`, and for a term that also carries a REMOVE the
   lookup is by the `(term, qualifier, negated)` identity), and GOA carries no NOT row for this
   term. Validation passes. This is the positively controlled negative that
   `projects/PSEUDOENZYMES.md` records as a NOT proposal (cf. TBCK `GO:0016887`, PRSS23
   `GO:0004252`, EEPD1 `GO:0003906` in `genes/human`), with the controls quoted from Results:
   recombinant rabbit, OWM and prosimian orthologs hydroxylated lauric acid in the same assay in
   which the human and ape enzymes were "completely inactive" (PMID:40577420), and native human
   Ser427 membranes did not support ω-hydroxylation where the Pro variants of the human and rabbit
   proteins did (PMID:9737862). Scope: only the ω-hydroxylase term, lauric acid being C12 and so
   medium-chain. No NOT for the (ω-1)-hydroxylase terms, which the assays did not resolve
   separately, and none for the substrate-free class terms. The open question about residue 427 in
   the PMID:11396967 construct travels with the row. The ancestor/descendant consistency rules do
   not fire: they select positive rows on both sides, and the REMOVE rows for this term are not
   asserting rows. No entry was added to `projects/PSEUDOENZYMES.md`.
5. **ER-membrane ACCEPT reason tightened.** Three trailing caveats reduced to one: the
   counterstain-only imaging, which is why the row rests on the imaging together with UniProt's
   subcellular location. Dropped as redundant: the child-term-versus-root-organelle paragraph (the
   protein is a type-I-anchored microsomal P450, already said in the first sentence) and the
   separate sentence on the catalytic defect, now a clause.
6. **Reactome.** The repository's local Reactome cache (`reactome/R-*.md`, 11,244 entries) was
   checked: it holds **no** file for either `R-HSA-211924` or `R-HSA-211935`, so both keep
   `TODO: Fetch title`, nothing is quoted from them, and the unreachability caveat stands. The
   reference notes now say that the local cache was checked as well, and no longer let the
   unreadability of R-HSA-211935 drive the action on `GO:0006631` (see point 1).
