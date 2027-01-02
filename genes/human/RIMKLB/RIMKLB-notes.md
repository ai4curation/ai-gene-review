# RIMKLB (human, UniProtKB:Q9ULI2) — review notes

Reviewed 2027-01-01. Branch `human-no-exp-go-batch15`. This gene entered the batch because
its GOA file carries **no positive experimental evidence**: all 15 rows are IBA, IEA, ISS or
Reactome TAS (see the row census below).

## 1. What the entry is

- `RIMKLB`, beta-citrylglutamate synthase B (EC 6.3.1.17), also named N-acetyl-aspartylglutamate
  synthetase B / NAAG synthetase B (EC 6.3.2.41). Synonyms `FAM80B`, `KIAA1238`.
- 386 residues, 42,464 Da, read off the entry's own SQ line
  (`SEQUENCE   386 AA;  42464 MW;  D9C0D47A831AD9D2 CRC64;`). Not taken from any paper.
- One ATP-grasp domain at 119..304 [source: file:human/RIMKLB/RIMKLB-uniprot.txt "DOMAIN 119..304"],
  with a disordered C-terminal region at 325..359. ATP contacts at 158, 193..203 and 219;
  Mg(2+)/Mn(2+) contacts at 264, 277 and 279 (PROSITE-ProRule PRU00409 and ECO:0000250).
- Family: RimK [source: file:human/RIMKLB/RIMKLB-uniprot.txt "Belongs to the RimK family."];
  PANTHER family PTHR21621, subfamily PTHR21621:SF5. Both labels were read from
  `interpro/panther/panther.obo` by printing the field alone, not from truncated output:
  PTHR21621 is `RIBOSOMAL PROTEIN S6 MODIFICATION PROTEIN` and PTHR21621:SF5 is
  `BETA-CITRYLGLUTAMATE SYNTHASE B`.
- Two isoforms. Isoform 2 (Q9ULI2-2) replaces 282..307 and deletes 308..386 (VSP_024198,
  VSP_024199), so it truncates the ATP-grasp domain (119..304) near its C-terminal end;
  UniProt notes it may be produced at very low levels through nonsense-mediated decay. No
  GOA row carries an `isoform:` qualifier, so no isoform-specific verdict is recorded.
- **Protein existence is PE 1** (evidence at protein level), which comes from proteomics, not
  from any functional assay. It is quoted nowhere in the review as support.

## 2. Reaction and activity

UniProt states both reactions as curated `CATALYTIC ACTIVITY` blocks, each with evidence
`ECO:0000250|UniProtKB:Q80WS1` — i.e. **by similarity to mouse Rimklb**, not from a human assay:

- [source: file:human/RIMKLB/RIMKLB-uniprot.txt "Reaction=citrate + L-glutamate + ATP = beta-citrylglutamate + ADP + phosphate + H(+)"]
- [source: file:human/RIMKLB/RIMKLB-uniprot.txt "Reaction=N-acetyl-L-aspartate + L-glutamate + ATP = N-acetyl-L-aspartyl-L-glutamate + ADP + phosphate + H(+)"]
- [source: file:human/RIMKLB/RIMKLB-uniprot.txt "Beta-citryl-L-glutamate is synthesized more efficiently than N-acetyl-L-aspartyl-L-glutamate."]
- [source: file:human/RIMKLB/RIMKLB-uniprot.txt "Binds 2 magnesium or manganese ions per subunit."]

## 3. Key papers

### PMID:20657015 — Collard et al. 2010, J Biol Chem (abstract only in our cache; `full_text_available: false`)

The identification paper for both activities. RIMKLA and RIMKLB were found as the two
mammalian RIMK homologues; [source: PMID:20657015 "RIMKLB, which shares 65% sequence identity with RIMKLA, is expressed in CNS and testis."]
[source: PMID:20657015 "Both proteins were expressed in bacteria or HEK293T cells and purified."]
[source: PMID:20657015 "RIMKLB catalyzed this reaction as well as the synthesis of β-citrylglutamate."]
[source: PMID:20657015 "The nature of the reaction products was confirmed by mass spectrometry and NMR."]

**Species caveat.** The cached abstract says the genomes searched were mammalian and does not
state which species' cDNAs were expressed. The full text is not in our cache and Europe PMC
returns no full text for PMC2943312, so the species of the purified enzyme is **unstated in
what we can read**. The annotation trail settles the recipient, though not the construct: GOA
records this paper as IDA on **mouse** Rimklb (Q80WS1) for GO:0072590 and GO:0005829 (assigned
by MGI) and for GO:0006538 (MGI), and on mouse Rimkla (Q6PFX8) for GO:0072590 and GO:0006538
(QuickGO, 2027-01-01). No GOA row anywhere attaches this paper to human Q9ULI2.

### PMID:20643647 — Becker et al. 2010, J Biol Chem (abstract only)

The independent identification of NAAG synthetase, reported under the name NAAGS.
[source: PMID:20643647 "Expression of the gene, which we named NAAGS (for NAAG synthetase) was sufficient to induce NAAG synthesis in primary astrocytes or CHO-K1 and HEK-293T cells when they coexpressed the NAA transporter NaDC3."]
[source: PMID:20643647 "High expression levels of NAAGS were restricted to the brain, spinal cord, and testis."]
The abstract states no loss-of-function experiment and names no knockdown; it is a
gain-of-function reconstitution. NAAGS is identified as Rimklb by the same group's next paper
(below), so this is a Rimklb paper whatever the gene name in its title.

### PMID:21454531 — Lodder-Gadaczek et al. 2011, J Biol Chem (abstract only)

Fixes the NAAGS-I / NAAGS-II nomenclature and the substrate split between the paralogues.
[source: PMID:21454531 "We recently identified a NAAG synthetase (now renamed NAAG synthetase I, NAAGS-I), encoded by the ribosomal modification protein rimK-like family member B (Rimklb) gene, as a member of the ATP-grasp protein family."]
[source: PMID:21454531 "In contrast, NAAG(2) synthetase activity was undetectable in cells expressing NAAGS-I."]
So NAAGS-I = Rimklb, NAAGS-II = Rimkla; RIMKLB makes NAAG but not NAAG2. (Lower-case mouse
gene symbols throughout, i.e. rodent work.)

### PMID:21908619 — Collard et al. 2011, J Biol Chem (**full text cached**)

Identifies beta-citrylglutamate hydrolase as GCP3 and, in doing so, states RIMKLB's place and
the compartment contrast directly:
[source: PMID:21908619 "a compound present in adult testis and in the CNS during the pre- and perinatal periods is synthesized by an intracellular enzyme encoded by the RIMKLB gene and hydrolyzed by an as yet unidentified ectoenzyme"]
[source: PMID:21908619 "RIMKLB is also capable of synthesizing NAAG but, in addition, it catalyzes the synthesis of BCG from citrate, glutamate and ATP."]
[source: PMID:21908619 "RIMKLB is expressed in brain and spinal cord, but also in tissues where NAT8L, the NAA synthesizing enzyme, is not expressed such as testes, ovaries, and oocytes"]
[source: PMID:21908619 "Co-occurrence of the mRNA encoding BCG hydrolase (GCP3) and BCG synthase (RIMKLB) is found in testis, eye, fertilized eggs, oocytes, and ovaries"]
Its Methods use purified recombinant RIMKLB preparatively, which shows the enzyme running both
reactions with ATP-Mg:
[source: PMID:21908619 "1 mU of purified His-tagged RIMKLB was added to a 5-ml solution containing 25 m m Tris, pH 8.0, 5 m m citrate or N -acetylaspartate, 5 m m ATP-Mg, 5 m m MgCl 2"]
(The odd spacing is how the cached text renders the units; it is quoted verbatim.) This paper
also does not state the species of that RIMKLB construct; it cites the 2010 paper for it.

**Consequence that matters for the glutamate rows:** both products are conjugates that are
hydrolysed back, BCG extracellularly by GCP3 and NAAG by GCP2. The glutamate is stored and
released, not degraded.

### PMID:33633267 — Ibi et al. 2021, Sci Rep (**full text cached**) — mouse

CRISPR `Rimklb` A29del/L30V mice. Results, not abstract:
[source: PMID:33633267 "immunohistochemical analysis revealed that Rimklb was mainly expressed in the Leydig cells of the testis"]
Complete male infertility, reduced testis weight, abnormal sperm heads, reduced IVF rate, and
increased phospho-S6. The paper's own caveat is explicit:
[source: PMID:33633267 "we still have no direct evidence of the relationship between ß-CG and spermatogenesis"]
Note for the Affinage assessment: only S6 phosphorylation changed, not the kinases above it —
[source: PMID:33633267 "We found that phosphorylated-S6 (p-S6) was obviously increased in the testes of RimklbA29del, L30V mutant mice. However, with p-AKT, p-mTOR, p-4E-BP1, p-p70S6K and S6, no significant changes could be observed"]

### PMID:35419597 — Wang-Eckhardt et al. 2022, Biochem J (abstract only) — mouse

[source: PMID:35419597 "Rimklb-deficient mice are impaired in a late step of spermiogenesis and produce spermatozoa with abnormally shaped heads and nuclei."]
[source: PMID:35419597 "Sperm chromatin in Rimklb-deficient mice was less condensed and showed impaired histone to protamine exchange and retained transition protein 2."]
Subfertile, partially rescued by IVF — a weaker phenotype than the 2021 allele's complete
infertility. The authors attribute it to the product, hedged ("probably via its reaction
product"), not to a direct role of the protein in chromatin.

### PMID:38011891 — Becker et al. 2024, J Inherit Metab Dis (abstract only) — mouse

`Rimkla`/`Rimklb` single and double deficiency on an Aspa-nur7 Canavan background.
[source: PMID:38011891 "The brain NAA accumulation in CD mice was, however, not significantly reduced in the absence of NAAG synthesis."]
Abolishing NAAG synthesis does not measurably drain the brain NAA pool in vivo — relevant to
whether RIMKLB's substrate consumption is a catabolic flux (section 5).

### PMID:39800628 — Xia et al. 2025, Sci Bull (abstract only) — mouse models plus human samples

[source: PMID:39800628 "NAAG or its synthetase RimK-like family member B (RIMKLB) significantly disrupted anti-tumor immunity"]
via an NR2B-NMDAR-dependent p38-NOTCH1 axis and PMN-MDSC expansion;
[source: PMID:39800628 "An analysis of clinical samples revealed that high levels of NAAG and NR2B-NMDAR predicted a poor prognosis in TNBC patients."]
Everything downstream of NAAG is receptor signalling in other cells. RIMKLB's own contribution
is making the metabolite.

### PMID:43211699 — 2026, Free Radic Biol Med (abstract only) — human CRC cells

The only human-cell perturbation work found.
[source: PMID:43211699 "Genetic depletion of RIMKLB sensitized CRC cells and xenograft tumors to oxaliplatin, whereas RIMKLB overexpression promoted resistance."]
[source: PMID:43211699 "RIMKLB was enriched in tumor cells and was associated with a lactylation-related transcriptional state, poor prognosis, predicted oxaliplatin resistance and clinically annotated non-response in CRC."]
No enzymatic assay on the human protein; the readouts (alpha-ketoglutarate, lactate, H3K18
lactylation, PCBP2, ferroptosis) are several steps removed from a ligase reaction. It does not
license any GO row, but it is the reason a human-enzyme assay is now worth asking for.

## 4. GOA row census (all 15 rows, counted from the gene's own `-goa.tsv`)

Counted with `awk` over `genes/human/RIMKLB/RIMKLB-goa.tsv`, 2027-01-01; 15 data rows, 7
distinct terms, **no byte-identical duplicate rows** (`sort | uniq -d` returns none).

| Term | Rows | Codes |
|---|---:|---|
| GO:0072590 N-acetyl-L-aspartate-L-glutamate ligase activity | 4 | IBA, IEA, TAS, ISS |
| GO:0072591 citrate-L-glutamate ligase activity | 3 | IBA, IEA, ISS |
| GO:0005737 cytoplasm | 3 | IBA (is_active_in), IEA, ISS (both located_in) |
| GO:0005829 cytosol | 2 | IEA (is_active_in), TAS (located_in) |
| GO:0005524 ATP binding | 1 | IEA |
| GO:0046872 metal ion binding | 1 | IEA |
| GO:0006538 L-glutamate catabolic process | 1 | IEA |

By reference: `GO_REF:0000024` (ISS) 3, `GO_REF:0000033` (IBA) 3, `GO_REF:0000107` (Ensembl
Compara) 3, `GO_REF:0000120` 2, `GO_REF:0000002` (InterPro2GO) 2, `Reactome:R-HSA-8942575` 2.

### Donor and seed identifiers, each resolved rather than assumed

- `UniProtKB:Q80WS1` — mouse Rimklb. Its own UniProt record (EBI dbfetch `uniprotxml`) gives
  `<name type="primary">Rimklb</name>` and the cross-reference `type="MGI" id="MGI:1918325"`.
- `MGI:MGI:1918325` — mouse *Rimklb*, resolved by reading that cross-reference back off
  Q80WS1, not by an eutils search on the bare number (which also matches a GeneID).
- `MGI:MGI:3040686` — mouse *Rimkla*, resolved the same way from RIMKA_MOUSE (Q6PFX8), whose
  record gives `<name type="primary">Rimkla</name>` and `type="MGI" id="MGI:3040686"`.
- `UniProtKB:P04425` — *E. coli* glutathione synthetase GshB; it is the reference protein of
  the family review, `interpro/panther/PTHR21621/PTHR21621-review.yaml`.
- `ensembl:ENSMUSP00000064467` — a translation of mouse *Rimklb*, listed in Q80WS1's own
  Ensembl cross-references.
- `InterPro:IPR011761` ATP-grasp, `InterPro:IPR013815` ATP-grasp subdomain 1, both on the entry.
- `UniProtKB-SubCell:SL-0086` — the UniProt Cytoplasm subcellular-location keyword.
- `ARBA:ARBA00029243` — an ARBA association rule. Nothing in the review is supported by ARBA text.

### What the donor Q80WS1 actually carries (QuickGO, 2027-01-01, 15 annotations)

This was queried before writing any "the donor does not carry it" sentence, in both directions:

| Term | On Q80WS1 | Evidence |
|---|---|---|
| GO:0072590 | yes | IDA PMID:20643647 (UniProt), IDA PMID:20657015 (MGI), plus IBA/IEA |
| GO:0072591 | yes | IDA PMID:20643647 (UniProt), plus IBA |
| GO:0005737 | yes | IDA PMID:20643647 (UniProt, located_in), plus IBA/IEA |
| GO:0005829 | yes | IDA PMID:20657015 (MGI, is_active_in), plus IEA |
| GO:0006538 | yes | IDA PMID:20657015 (MGI), plus IEA |
| GO:0005524, GO:0046872 | yes | IEA InterPro only |

So **every ISS and Ensembl-projected row on the human entry has a donor annotation behind it**,
each resting on experimental mouse data. ISO would fit those rows on the letter of the codes.
The repository's settled convention is to leave ISS as ISS, and each row's reason says so.

Assigners were read off the `assignedBy` field, not assumed: the GO:0072590/GO:0072591/
GO:0005737 IDA rows on the donor are **UniProt**, the GO:0005829/GO:0006538/GO:0072590 ones are
**MGI**. Neither is SynGO, CACAO or BHF-UCL.

### Donor curation oddity worth reporting upstream

Q80WS1's GO:0072591 (citrate-L-glutamate ligase) IDA is keyed to **PMID:20643647**, the Becker
NAAGS paper, whose cached abstract reports only NAAG synthesis and never mentions
beta-citrylglutamate. The BCG activity is the Collard paper, PMID:20657015. The full text of
PMID:20643647 is not in our cache, so the BCG half could sit in a figure we cannot see; this is
therefore filed as a `SUSPECTED` / `CHECK` `WRONG_REFERENCE` defect against UNIPROT on record
`UniProtKB:Q80WS1`, naming PMID:20657015 as the candidate, not as a correction.

### PAINT: extract compared with the rows item by item, dates included

`interpro/panther/PTHR21621/PTHR21621-paint.tsv` holds 9 IBD rows. The three that reach this gene:

| Node | Term | PAINT seeds | PAINT date | GOA WITH/FROM (minus the node) | GOA date |
|---|---|---|---|---|---|
| PTN000492628 | GO:0005737 | MGI:MGI:1918325, MGI:MGI:3040686, UniProtKB:P04425 | 20260529 | the same three | 20260529 |
| PTN001091645 | GO:0072591 | MGI:MGI:1918325 | 20260305 | MGI:MGI:1918325 | 20260305 |
| PTN002728119 | GO:0072590 | MGI:MGI:1918325, MGI:MGI:3040686 | 20170228 | the same two | 20170228 |

Each list was compared id by id and each pair of dates is identical, so the extract neither
adds nor drops a seed and does not post-date any of the three rows.

The extract also carries `PTN000492628 GO:0016879` (seeded from five proteins across four
subfamilies) which the human entry does **not** receive, because the two specific ligase terms
it does receive are is_a descendants of GO:0016879 (QuickGO closure, below). The family review
scopes GO:0016879 `FAMILY_WIDE`; since no row on this gene carries that term, and since this
review removes nothing, `family_gene_crosscheck` has nothing to disagree with.

`PTHR21621-entries.csv` is a representative member subset, not a PAINT extract, and is cited
nowhere.

## 5. Ancestry, counts and the comparator check

**Ancestry — QuickGO, `relations=is_a,part_of`, fetched 2027-01-01.** OLS was not used.

- GO:0005829 cytosol: closure includes GO:0005737, GO:0005622, GO:0110165, GO:0005575.
  So cytosol **is** an is_a/part_of descendant of cytoplasm; this is the fact the cytoplasm
  verdicts rest on.
- GO:0072590: closure includes GO:0016879, GO:0016874, GO:0003824, GO:0003674.
- GO:0072591: the same four.
- GO:0006538: closure includes GO:0006536, GO:0009063, GO:0043648, GO:0043649, GO:0009056,
  GO:0046395, GO:0006520, GO:0043436, GO:0019752, GO:0044281, GO:0044282, GO:0044238,
  GO:0170039, GO:0170040, GO:0008152, GO:0009987, GO:0008150.

Every GO id authored in the review was checked against QuickGO on 2027-01-01 and none is
obsolete. `cache/go/terms.csv` was not consulted; it is stale in this checkout.

**Annotation counts.** Two counts are given below. Both were run with `goUsage` passed
explicitly, because QuickGO's default is descendant-inclusive over a relationship set that
follows `regulates`.

- GO:0072591, **exact term**, all taxa: 102 annotations. Every one inspected on the first page
  is on a RIMKLB orthologue; none is on a RIMKLA.
- GO:0006538, **exact term**, all taxa: 34,778 annotations; restricted to `taxonId=9606,10090`,
  57 annotations on one page of 200, so the list is complete and needed no pagination.

**The GO:0072591 node is on the RIMKLB branch, checked rather than assumed.** Human RIMKLA
(Q8IXN7) carries GO:0072590 by IBA but has **no** GO:0072591 row of any kind (QuickGO, its
full 15-annotation list). If PTN001091645 sat above the RIMKLA/RIMKLB duplication, RIMKLA would
inherit GO:0072591 too. It does not, which is consistent with the SF5-only reading the family
review left `UNRESOLVED`.

**Comparator check for GO:0006538 L-glutamate catabolic process.** The question is whether GO
annotates an ATP-dependent ligase that consumes free L-glutamate to the glutamate *catabolic*
term. Query shape confirmed able to return a positive first: `geneProductId` + `goId` +
`goUsage=exact` returns 4 rows for GLUD1 (P00367) and 1 for GLUL (P15104).

- Carry it: GLUD1 and GLUD2 (oxidative deamination of glutamate), GAD1 (decarboxylation to
  GABA), GOT1 and GOT2 (transamination) — these act on glutamate directly and break it down —
  together with ALDH18A1/Aldh18a1, OAT and PYCR1/PYCR2/Pycr3, the glutamate–proline–ornithine
  interconversion enzymes, where glutamate's carbon skeleton is committed to proline or
  ornithine (ALDH18A1 acts on glutamate itself; OAT and the PYCRs act on pyrroline-5-carboxylate
  one or two steps away, so they are further from glutamate than the first group). Then GLUL
  (glutamine synthetase, one TAS row) and the two RIMKL enzymes.
- Do **not** carry it: GCLC (P48506), GCLM (P48507), GSS (P48637), FPGS (Q05932) — 0 rows each.
  These are the closest same-role comparators: ATP-dependent ligases whose substrate is free
  L-glutamate (or a glutamyl peptide) and which conserve its skeleton in an amide product.

The negative is therefore not a clean convention in either direction: GLUL shows an
amide-forming ligase can carry it, four other glutamate-consuming ligases show that most do
not. That is why the row is marked over-annotated rather than removed.

**Comparator check for a spermiogenesis or chromatin term.** Q80WS1 has **zero** annotations in
the is_a/part_of descendant closure of GO:0007283 spermatogenesis (QuickGO, `goUsage=descendants`
with `goUsageRelationships=is_a,part_of`; the same query shape returns rows on other genes). MGI
curated both infertility papers onto Rimklb for nothing at all — the only BP term on the donor
is GO:0006538. Curators who read PMID:33633267 and PMID:35419597 declined to add a reproductive
process term, and the papers' own hedges say why. No such row is proposed here.

## 6. Verdicts, in one line each

- GO:0072591 ×3 (IBA, IEA, ISS) — **ACCEPT**, core. The defining activity.
- GO:0072590 ×4 (IBA, IEA, TAS, ISS) — **ACCEPT**, core. Real second activity of the same active
  site, slower than the BCG reaction but physiologically used (brain NAAG, tumour NAAG).
- GO:0005524 ATP binding (IEA, InterPro2GO) — **KEEP_AS_NON_CORE**. True and as precise as the
  row's own evidence allows; a substrate-binding step of the mechanism, not the informative
  function, so deliberately not in `core_functions`.
- GO:0046872 metal ion binding (IEA, InterPro2GO) — **KEEP_AS_NON_CORE**. Not TOO_GENERAL,
  because no metal-specific descendant is asserted on this gene; not MODIFY, because an
  InterPro2GO row's own evidence stops at metal ion binding (2026-11-14 ruling) and because the
  enzyme uses either Mg(2+) or Mn(2+), which no human assay has resolved.
- GO:0005737 cytoplasm ×3 — **TOO_GENERAL** under `projects/CYTOPLASM.md` rule 2. Cytosol is
  asserted on this gene and is in cytoplasm's is_a/part_of closure; `is_active_in` cytosol
  entails both the `is_active_in` and the two `located_in` cytoplasm rows. Not MODIFY: all three
  are propagated rows, which CYTOPLASM.md rule 3 bars from supporting a deeper term. Not REMOVE:
  the claim is true.
- GO:0005829 cytosol ×2 — **ACCEPT**, and the core location.
- GO:0006538 L-glutamate catabolic process (IEA) — **MARK_AS_OVER_ANNOTATED**, with a
  `SUSPECTED`/`CHECK` `WRONG_TERM` defect filed against MGI on the donor record.

## 7. Reactome

Both TAS rows cite `Reactome:R-HSA-8942575`. **There is no `reactome/R-HSA-8942575.md` in this
checkout**, so nothing is quoted from it and no claim in the review rests on its text. What can
be said from outside it: human RIMKLA (Q8IXN7) carries GO:0072590 *and* GO:0005829 from the same
event id (QuickGO), which is what a shared NAAG-synthesis reaction with both paralogues as
catalysts would look like, and the entry's own `DR   Reactome` line points at R-HSA-8964539
"Glutamate and glutamine metabolism". Neither observation is used as evidence for a row.

## 8. Affinage record

The record is about the right gene (its header gives Q9ULI2, which matches this entry; the value
is named in the defect fields rather than quoted, since front matter is not quotable text). Its
narrative is accurate on the chemistry, the paralogue split, the GCP3 link and the mouse
phenotypes, and every one of its 7 PMIDs resolves to a paper about this gene or its product.

**It is cited nowhere in the review.** Every claim it makes that the review relies on is made by
the primary paper the record itself cites, so citing it beside that paper would add no evidence.
That is recorded in its `reference_review`, with two defects:

1. `molecular_activity` is grounded only at GO:0016874 ligase activity and GO:0140657
   ATP-dependent activity, when GO has the two exact reactions (GO:0072591, GO:0072590) that the
   record's own narrative describes, and `localization` is `*(none)*` although its cited
   PMID:20657015 is the source of the cytosol annotation on the mouse orthologue. Filed as
   `MISSING_STATEMENT` / `ADD` on slot `localization`.
2. Its 2021 row says the mTOR/S6 pathway is hyperphosphorylated. PMID:33633267 reports the
   opposite for the pathway above S6: p-S6 rose while p-AKT, p-mTOR, p-4E-BP1 and p-p70S6K did
   not change. Filed as `WRONG_STATEMENT` / `CHECK`.

Its narrative also writes "RIMKLB protein localizes to testicular Leydig cells" for what is a
mouse immunohistochemistry result; that is noted in `review_notes` rather than filed separately,
since the whole row is explicitly about mouse.

## 9. Ontology gap

GO has no term for the synthesis of either product. Searching QuickGO for
"N-acetylaspartylglutamate", "citrylglutamate" and "dipeptide biosynthetic process" returns
nothing that names either compound. Two terms are proposed in the review; neither is an
is_a/part_of ancestor or descendant of any term this gene carries.

## 10. Open questions

1. Has the **human** enzyme ever been assayed? Nothing found states the species of the purified
   RIMKLB in PMID:20657015 or PMID:21908619, and no GOA row attaches either paper to Q9ULI2.
2. Which metal does the human enzyme use, and with what kinetics?
3. Does RIMKLB loss cause human male infertility, as PMID:35419597 suggests it might?
4. Is the human colorectal-cancer phenotype (PMID:43211699) downstream of BCG, of NAAG, or of
   neither?
5. Should GO create the two biosynthesis terms, and should the L-glutamate catabolic row be
   retired from both RIMKL enzymes in mouse and human?
