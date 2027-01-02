# TTLL4 (human, UniProtKB:Q14679) — research notes

Review date: 2027-01-01. Branch `human-no-exp-go-batch14`. Gene selected because its GOA
annotation set carries no positive experimental evidence.

## 1. What the entry is

- 1199 residues, 133,378 Da, sequence version 2 (read off the `SQ` line of
  `genes/human/TTLL4/TTLL4-uniprot.txt`, not from any paper).
- One TTL domain at 604-947 (PROSITE PS51221), a `c-MTBD` region at 918-1029, and four
  disordered stretches (1-43, 472-517, 525-544, 1130-1199).
- PANTHER family `PTHR12241` (label read from `interpro/panther/panther.obo`: TUBULIN
  POLYGLUTAMYLASE), subfamily `PTHR12241:SF162` (TUBULIN MONOGLUTAMYLASE TTLL4).
- UniProt's own summary of the activity: [source: file:human/TTLL4/TTLL4-uniprot.txt "Monoglutamylase which modifies both tubulin and non-tubulin proteins, adding a single glutamate on the gamma-carboxyl group of specific glutamate residues of target proteins."]
- Initiase, not elongase: [source: file:human/TTLL4/TTLL4-uniprot.txt "chain initiation step of the polyglutamylation reaction but not in the elongation step."]
- Every `CC FUNCTION`, `CC CATALYTIC ACTIVITY` and `CC SUBCELLULAR LOCATION` statement on the
  human entry is tagged `ECO:0000250|UniProtKB:Q80UG8`, i.e. inferred from mouse Ttll4. The
  binding-site, cofactor and Arg-727 regioselectivity features are tagged
  `ECO:0000250|UniProtKB:A4Q9E8`, which is mouse **Ttll6** (checked at
  `https://www.ebi.ac.uk/proteins/api/proteins/A4Q9E8`), a paralogous elongase, not the
  orthologue.
- The only `ECO:0000269` (experimental) features on the human entry come from
  PMID:25959773: the c-MTBD region and the 978-981 mutagenesis. The entry's one other
  experimental feature of any kind is the phosphoserine at 691, tagged `ECO:0007744` from the
  large-scale phosphoproteomics survey PMID:19690332; it identifies no function.

## 2. Annotation set under review

QuickGO, queried live on 2027-01-01 for `UniProtKB:Q14679`: 22 rows, matching the cached
`TTLL4-goa.tsv` exactly. By evidence code: 4 IBA, 8 IEA, 7 ISS, 3 TAS — and **zero**
experimental rows (no IDA, IMP, IPI, IGI, IEP, EXP, HDA, HTP). By reference:
`GO_REF:0000024` 5, `GO_REF:0000033` 4, `GO_REF:0000044` 2, `GO_REF:0000107` 5,
`GO_REF:0000116` 1, PMID:21074048 2, Reactome:R-HSA-8865774 3 (counted with
`awk -F'\t'` over the gene's own `-goa.tsv`; 5+4+2+5+1+2+3 = 22). Twelve distinct terms.
No byte-identical duplicate row (checked by sorting term, evidence, reference, WITH/FROM
and qualifier).

Every ISS row's WITH/FROM donor is `UniProtKB:Q80UG8` (mouse Ttll4), and every Ensembl
Compara row's is `UniProtKB:Q80UG8|ensembl:ENSMUSP00000037406`. So thirteen of the
twenty-two rows (7 ISS + 5 `GO_REF:0000107` IEA + the single `GO_REF:0000044` cilium row
that restates a mouse-derived UniProt subcellular-location line) trace to one mouse entry.

### Donor check (QuickGO on UniProtKB:Q80UG8, 2027-01-01, 28 rows)

The mouse donor carries every transferred term experimentally, with the assigner read off
QuickGO's `assignedBy` field:

| Term | Donor evidence | Reference | Assigner |
|---|---|---|---|
| GO:0015631 tubulin binding | IDA | PMID:21074048 | UniProt |
| GO:0070739 protein-glutamic acid ligase activity | IDA | PMID:17499049, PMID:26829768 | UniProt |
| GO:0070740 tubulin-glutamic acid ligase activity | IDA | PMID:17499049, PMID:21074048 | UniProt |
| GO:0106437 ...ligase activity, initiating | EXP | PMID:17499049, PMID:20530212, PMID:21074048, PMID:26829768 | UniProt |
| GO:0018095 protein polyglutamylation | IDA / IMP | PMID:21074048 / PMID:29593216 | UniProt / MGI |
| GO:0018200 peptidyl-glutamic acid modification | IDA | PMID:26829768 | UniProt |
| GO:0005737 cytoplasm | EXP | PMID:26829768 | UniProt |
| GO:0036064 ciliary basal body | IDA | PMID:17499049 | MGI |
| GO:0097731 9+0 non-motile cilium | IDA | PMID:17499049 | MGI |

The one transferred term the donor does **not** carry experimentally is GO:0005929 cilium
(IEA only on the mouse entry) — but the donor does carry its is_a descendant GO:0097731 by
IDA, so the cilium claim is not a false absence. GO:0000226 is IBA-only on the mouse entry
too, and is the one process term with no experimental grounding anywhere in the set.

Since the donor carries the transferred terms, ISO (`ECO:0000266`) would also fit these ISS
rows. They are left as ISS: the distinction is bookkeeping, the orthology is one-to-one, and
re-coding someone else's evidence code is not what this review is for.

### Ancestry (QuickGO `ancestors?relations=is_a,part_of`, 2027-01-01, not OLS)

- GO:0070740 and GO:0106437 are both is_a children of GO:0070739, and **neither is an
  ancestor or descendant of the other** — siblings. GO:0070739's own closure is
  GO:0003674, GO:0003824, GO:0016874, GO:0016879, GO:0016881, GO:0140096.
- GO:0018095 is a descendant of GO:0018200.
- GO:0005829 cytosol is a descendant of GO:0005737 cytoplasm.
- GO:0097731 is a descendant of GO:0005929.
- GO:0036064 is a descendant of GO:0005929, GO:0005856 and GO:0015630 but **not** of
  GO:0005737, so the basal-body rows do not bear on the cytoplasm rows.
- GO:0008017 microtubule binding is a descendant of GO:0015631 tubulin binding
  (closure: GO:0003674, GO:0005488, GO:0005515, GO:0008092, GO:0015631), so it cannot be
  proposed as a NEW row while the gene carries GO:0015631.
- None of the twelve terms is obsolete (QuickGO `isObsolete: false` for each).

## 3. Human-protein experiments that GOA has not captured

This is the main finding. There are at least five published experiments on the **human**
protein, and not one has produced a GOA row.

1. **PMID:32998758** (Arnold et al. 2020, human MDA-MB231 and MDA-MB468 breast cancer
   cells, a human ORFeome TTLL4 clone): [source: PMID:32998758 "The complementary DNA (cDNA) for TTLL4 was purchased from Source BioScience (ORFeomeV8.1 #CCSBo5058H0981131D)"] and the result [source: PMID:32998758 "Thus, increased expression of TTLL4 in MDA-MB231 cells mainly elevated the level of polyglutamylated β-tubulin."]
   This is the cleanest human-protein, human-cell evidence for GO:0070740 and GO:0018095.
2. **PMID:41770829** (Al Kabbani et al. 2026; title names recombinant human TTLLs in human
   cells; EYFP-TTLL4 in HEK293T): [source: PMID:41770829 "Lysates of cells expressing the initiator TTLL4 showed stronger signal when probed with GT335 antibody, which detects the initial branching point of the glutamate chain."]
   GT335 reports the branch point, so this is initiation specifically — GO:0106437.
   The same paper found no microtubule-dynamics effect for TTLL4: [source: PMID:41770829 "We found that TTLL6 expression uniquely decreased microtubule stability, with live-cell imaging of end-binding protein (EB3) showing a TTLL6-induced decrease in microtubule stability."]
3. **PMID:25959773** (Garnham et al. 2015, human tsa201 cells): [source: PMID:25959773 "we expressed internal deletion mutants of this region of six TTLL glutamylases in human tsa201 cells and determined their glutamylation activities"] and [source: PMID:25959773 "While wild-type TTLL enzymes exhibited robust glutamylation activity when overexpressed, the internal deletion constructs had either severely reduced or background levels of activity"]
   UniProt maps this paper's mutagenesis onto the human entry at 978-981 (KMKK), and the
   human sequence really does read K978 M979 K980 K981, so the construct was human TTLL4.
4. **PMID:20442285** (Kashiwaya et al. 2010, human pancreatic ductal adenocarcinoma cells):
   [source: PMID:20442285 "We also found that TTLL4 expression was correlated with polyglutamylation levels of a glutamate stretch region of the proline, glutamate, and leucine-rich protein 1 (PELP1)"]
5. **PMID:18045879** (van Dijk et al. 2008, HeLa): [source: PMID:18045879 "we show that several of them can serve as in vitro substrates for two of the recently discovered polyglutamylases, TTLL4 and TTLL5. We further show that TTLL4 is the main polyglutamylase enzyme present in HeLa cells"]
   (abstract only in our cache; the species of the recombinant enzyme is not stated there,
   but the HeLa depletion is human).

The gap is sharpest at PMID:25959773. Queried in QuickGO on 2027-01-01, human **TTLL7**
(UniProtKB:Q6ZT98) carries six experimental terms: GO:0070740 by IDA, GO:0106437 and
GO:0106438 by EXP, GO:0043014 alpha-tubulin binding by IDA, GO:0048487 beta-tubulin binding
by IDA and GO:0018095 protein polyglutamylation by IDA — all from
PMID:25959773, all assigned by UniProt. Human TTLL4 was assayed in the same figure of the
same paper and received nothing. So this is not a case where curators considered and
declined the annotation; the paper was curated onto one family member and not the other.

## 4. Non-human mechanism (context, not annotation support for the human entry)

All of the following are explicitly **not** human, and are recorded here so that no row in
the review presents them as human evidence.

- Mouse, recombinant enzyme on brain tubulin: [source: PMID:37321451 "here we purified a recombinant mouse TTLL4 and characterized its properties with brain tubulin as the substrate using an antibody-based method"] and [source: PMID:37321451 "confirmed its sole role as an initiator, unlike TTLL7, which both initiates and elongates the side chains"]
- Mouse red blood cells, Ttll4 knockout: [source: PMID:27974641 "Immunoprecipitation using the anti-glutamylation antibody GT335 revealed nucleosome assembly protein 1 (NAP1) to be the sole target of TTLL4 in the RBCs"]
- Mouse innate lymphoid progenitors: [source: PMID:28794449 "Here, we show that IL-7Rα can be glutamylated by TTLL4 and TTLL13, and deglutamylated by CCP2."]
- Mouse reprogramming and embryogenesis: [source: PMID:29593216 "Klf4 polyglutamylation at Glu381 by tubulin tyrosine ligase-like 4 (TTLL4) and TTLL1 during cell reprogramming impedes its lysine 48-linked ubiquitination and sustains Klf4 stability."]
- Mouse innate immunity: [source: PMID:26829768 "Polyglutamylation of cGAS by the enzyme TTLL6 impeded its DNA-binding ability, whereas TTLL4-mediated monoglutamylation of cGAS blocked its synthase activity."]
- Xenopus histone chaperones: [source: PMID:38571760 "Here, we show that the Xenopus laevis Npm2 and Nap1 acidic IDRs are substrates for TTLL4 (Tubulin Tyrosine Ligase Like 4)-catalyzed post-translational glutamate-glutamylation."]
- Mouse pcd genetics: [source: PMID:35404950 "besides TTLL1 only TTLL4 deficiency attenuated degeneration of Purkinje and mitral cells in pcd"]
- Species of the TTLL4 construct in PMID:32747782 is not stated in the cached abstract; what
  it states is [source: PMID:32747782 "We show that TTLL4 is exclusively an initiase"] (its
  cocrystal structures are of murine TTLL6).

### The NEK5 paper is mouse, despite reading as human

PMID:34084286 reports [source: PMID:34084286 "This regulation of TTLL4 activity involves its phosphorylation at Y815 and S1136 amino acid residues."] Those positions are **mouse**
numbering. Its methods say so: [source: PMID:34084286 "TTLL genes amplified from mouse brain or testis cDNA were used because mouse proteins show a better expression level."]
and one construct is named TTLL4 C347-1193, the length of mouse Q80UG8 (1193 aa) and not of
human Q14679 (1199 aa). Checked against the sequences: human Q14679 position 815 is Lys and
1136 is Lys; mouse Q80UG8 position 815 is Tyr and 1136 is Ser. Aligning on the local
peptides, mouse Y815 corresponds to human Tyr820 (anchor NYSVNKKN, offset +5) and mouse
S1136 to human Ser1143 (anchor PKSKK, offset +7). The cells were human (HEK293T), so the
paper does show that a TTLL4 enzyme is active in human cells, but the enzyme was the mouse
orthologue.

## 5. A real conflict in the literature: alpha versus beta preference

UniProt asserts [source: file:human/TTLL4/TTLL4-uniprot.txt "Preferentially modifies beta-tail tubulin over the alpha-tubulin."] and Reactome agrees:
[source: Reactome:R-HSA-8865774 "Initial characterization of the mouse TTLL family showed that TTLL1, 5, 6, 11, and 13 preferentially poly-glutamylate alpha-tubulin, while TTLL4 and 7 prefer beta-tubulin."]
PMID:37321451 found the preference to depend on the tubulin source:
[source: PMID:37321451 "Recombinant TTLL4 increased the GT335 signal of β-isoform of tubulin from HEK293 cells but predominantly produced GT335-reactive α-isoform in tubulin from NB mouse brain."]
So the blanket statement is superseded rather than wrong, which is why it is filed as an
`OUTDATED_STATEMENT` with `requested_change: CHECK` and not as a correction. No GO term in
this review depends on which isoform is preferred: GO:0070740's definition says only
"one or more specific glutamate residues on a tubulin molecule".

## 6. Terms considered for NEW and rejected

None was proposed. The reasoning, so it is not re-done:

- **GO:0008017 microtubule binding**, **GO:0043014 alpha-tubulin binding**, **GO:0048487
  beta-tubulin binding** — each is an is_a descendant of GO:0015631, which the gene already
  carries. CLAUDE.md's flat rule rejects a term that is a descendant of one the gene carries,
  whatever the argument, so these go to `suggested_questions` instead.
- **GO:0106438 protein-glutamic acid ligase activity, elongating** (as a NOT row) — TTLL4
  genuinely does not elongate, and human TTLL7 carries GO:0106438 by EXP from the same
  literature, so a negated row would be informative. It is still a descendant of GO:0070739,
  which the gene carries, so the same flat rule applies. Raised as a question.
- **GO:0005524 ATP binding** and **GO:0000287 magnesium ion binding** — the reaction consumes
  ATP and the entry has Mg(2+) cofactor and ATP-binding features. Comparator check
  (QuickGO, 2027-01-01, exact term, gene products UniProtKB:O95922 TTLL1, Q6ZT98 TTLL7,
  A6NNM8 TTLL13, Q8N841 TTLL6, Q14679 TTLL4, Q80UG8 mouse Ttll4, A4Q9E8 mouse Ttll6):
  zero hits for all three terms. The same query shape with UniProtKB:O14965 (AURKA) added
  returned one hit, so the query can return a positive and the absence is real. A systematic
  absence across the family in two species is a convention, not an oversight.
- **GO:0005874 microtubule** — human TTLL1 carries it (IDA, PMID:34782749, UniProt; QuickGO
  2027-01-01), so the family convention would admit it, but no experiment localises human
  TTLL4 to microtubules. The one imaging result in the cached literature is for TTLL7-GFP in
  U2OS cells, not TTLL4. Left to `suggested_experiments`.
- **Nucleus (GO:0005634)** — the Affinage record grounds localisation partly in the nucleus,
  and the human substrates PELP1 and the NAP/chromatin proteins are nucleocytoplasmic, but
  no paper in the set localises TTLL4 itself to the nucleus. Filed as an Affinage grounding
  defect, not proposed here.
- **Innate-immune and reprogramming process terms** from PMID:26829768 and PMID:29593216 —
  UniProt and MGI curated both papers onto mouse Ttll4 (five rows from the first, one of them
  a bare protein-binding IPI, and three from the second, counted in QuickGO on 2027-01-01) and
  added no immune or reprogramming process term beyond GO:0018095, GO:0018200 and GO:0120222. Curators reading the full text declined the broader
  process terms; the evidence is mouse in any case.

## 7. Open questions and curation gaps

- The whole human annotation set is an orthology projection from one mouse entry, while five
  human experiments exist. The correct fix is for UniProt to curate the human papers, not for
  this review to invent rows; recorded as a `MISSING_STATEMENT`-style `ADD` defect on the
  GO:0070740 ISS row.
- The four IBA rows share one PAINT node, PTN000260978. Splitting their WITH/FROM columns on
  the pipe and taking the distinct set gives nineteen identifiers: the node itself and eighteen
  seeds. The eight MGI ids resolve through NCBI eutils (2027-01-01) to the mouse glutamylase and
  glycylase set, MGI:MGI:1913589 Ttll9, MGI:MGI:1914784 Ttll4, MGI:MGI:1918142 Ttll7,
  MGI:MGI:1920845 Ttll13, MGI:MGI:1921660 Ttll11, MGI:MGI:2443047 Ttll1, MGI:MGI:2443657 Ttll5
  and MGI:MGI:2683461 Ttll6. The five UniProt seeds resolve at the EBI proteins API to human
  TTLL13 (A6NNM8), TTLL1 (O95922), TTLL7 (Q6ZT98), TTLL6 (Q8N841) and the Trypanosoma brucei
  ligase Q580T7. The remaining five are a fly gene, two worm genes, a frog gene and a zebrafish
  gene. The gene's own mouse orthologue is therefore among the seeds, and the seeds bracket the
  gene across the family and across metazoa.
- No `GENE-phylo.yaml` could be generated (`data.pantherdb.org` is blocked here) and
  `interpro/panther/PTHR12241/` holds only `PTHR12241-entries.csv` and
  `PTHR12241-metadata.yaml` — no `-review.yaml` and no `-paint.tsv`. So the PAINT node
  `PTN000260978` behind the four IBA rows could not be inspected, its seed list could not be
  compared item by item with the rows' WITH/FROM columns, and no family review exists to
  cross-check. No IBA row is removed or marked over-annotated here, so no tree citation is
  required.
- One seed in the GO:0070740 and GO:0000226 WITH/FROM columns, `UniProtKB:Q580T7`, is a
  *Trypanosoma brucei* tubulin-tyrosine ligase (checked at
  `https://www.ebi.ac.uk/proteins/api/proteins/Q580T7`), not a TTLL4 orthologue. That is
  expected for a node placed deep in the TTL/TTLL family and is not treated as a defect.
- Whether human TTLL4 acts in cilia at all is untested. Every ciliary claim on the entry
  descends from mouse imaging in PMID:17499049.
