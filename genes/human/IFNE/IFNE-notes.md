# IFNE (human, UniProt Q86WN2) — review notes

Interferon epsilon. Reviewed 2027-01-01. All identifiers, ancestries and annotation counts below
were fetched during this review; the query or file is named beside each.

## 1. What the entry is

A 208-residue precursor of 24414 Da (read off the `SQ` line of `IFNE-uniprot.txt`, not from any
paper) with a predicted 21-residue signal peptide and a 187-residue mature chain, two predicted
N-glycosylation sites (Asn95, Asn104) and one predicted disulfide (Cys53-Cys163). Every one of
those features carries `ECO:0000255` or a PROSITE-ProRule tag, i.e. **sequence analysis, not
experiment** — unlike IFNA7, whose signal peptide is experimentally determined. The entry is
`PE 1: Evidence at protein level` and carries the `Proteomics identification` keyword, so the
protein itself is observed, but protein existence is not evidence of function and is not used to
support any ACCEPT or NEW row here.

UniProt places it in the type-I interferon family
[source: file:human/IFNE/IFNE-uniprot.txt "SIMILARITY: Belongs to the type-I (or alpha/beta) interferon family."]
and PANTHER puts it in PTHR11691 (label read from `interpro/panther/panther.obo`: TYPE I
INTERFERON) subfamily PTHR11691:SF8 (label, same file: INTERFERON EPSILON).

The curated function statement is explicitly an inference from the mouse orthologue
(`ECO:0000250`, i.e. "By similarity"):
[source: file:human/IFNE/IFNE-uniprot.txt "FUNCTION: Type I interferon required for maintaining basal levels of IFN-regulated genes, including 2'-5'-oligoadenylate synthetase, IRF7 and ISG15, in the female reproductive tract. Directly mediates protection against viral and bacterial genital infections (By similarity)."]

## 2. The one thing that makes IFN-epsilon different

Every other human type I interferon is made by haematopoietic cells on pathogen sensing. IFN-epsilon
is made constitutively by mucosal epithelium and is regulated by sex hormones. The foundational
paper is mouse-based but contains the human expression survey:
[source: PMID:23449591 "Expression analysis of a panel of tissues confirmed the lack of basal expression of IFNε in all organs in women with the exception of endometrium (Fig. 2F)."]
and
[source: PMID:23449591 "In contrast, there was no significant change in the expression of Ifnε upon stimulation with these activators (Fig. 1C and fig. S1A and B)."]
(the activators being TLR2/3/4/7-8/9, cytosolic DNA sensor and AIM2 ligands, in mouse cells).

The human follow-up confirms the tissue restriction and adds protein in secretions:
[source: PMID:35862222 "IFN-ε was uniquely, selectively, and constitutively expressed in the hFRT epithelium"]
[source: PMID:35862222 "In the endometrium, strong IFN-ε staining was detected in both the luminal and glandular epithelium (Figure 1A)."]
[source: PMID:35862222 "This study reveals that IFNE was selectively and strongly expressed in the vagina, ectocervix, and endometrium relative to expression of other type 1 (IFNA1, IFNA2, IFNA4, IFNB), type II (IFNG), and type III (IFNL1, IFNL2, IFNL3) IFNs"]
[source: PMID:35862222 "We developed a sandwich ELISA using in-house monoclonal Abs to detect significant levels of IFN-ε production in matched cervicovaginal lavage (CVL) samples collected from cohort 1, confirming IFN-ε protein expression in FRT secretions (Figure 6A)."]

That last result is the only **direct evidence on the endogenous human protein's location** found
anywhere in this literature, and it is what the two `GO:0005576` rows are accepted on. Expression
is not confined to the reproductive tract: IFNE is basally transcribed in airway epithelium
[source: PMID:42117770 "Within common airway epithelial cell lines used to model RSV infection, IFNE was basally expressed at low levels, with the highest expression in adenocarcinoma human alveolar basal cells (A549) and A549 cells overexpressing human ACE2 and TMPRSS2 (AAT) (Fig. 2A)."]
and is present in human testis, where the cell types were reported for mouse first and then
matched in human tissue (PMID:39621805). The UniProt `TISSUE SPECIFICITY: Endometrium-specific.`
line is therefore narrower than the 2022-2026 literature; see the source defects below.

## 3. Contradiction in the literature that the review has to carry

**Which phase of the human menstrual cycle has the most IFN-epsilon, and which hormone drives it.**

- Fung 2013, on epithelial cells from six women:
  [source: PMID:23449591 "IFNε expression was highest in the proliferative phase when estrogen levels are high and was approximately 10-fold lower in the secretory phase when estrogen levels are low and progesterone is high."]
  and, in ovariectomised mice,
  [source: PMID:23449591 "Estrogen administration induced Ifnε expression over 6-fold (Fig. 2E)."]
- Bourke 2022, on 33 women phased by serum progesterone:
  [source: PMID:35862222 "there was significantly higher IFNE mRNA abundance in the endometrium during the luteal phase of the menstrual cycle compared with expression during the follicular phase"]
  with progesterone acting negatively and oestrogen not acting at all on the human promoter:
  [source: PMID:35862222 "In this in vitro system, progesterone stimulation significantly inhibited activation of the human IFNE promoter (P < 0.001) (Figure 4B) and estrogen stimulation had no effect on promoter activity."]

The two human datasets point opposite ways on the cycle phase, and the oestrogen induction that
UniProt records for the human entry comes from a mouse experiment that the human promoter and
primary-cell assays did not reproduce. Both UniProt lines are recorded as `OUTDATED_STATEMENT`
source defects with `requested_change: CHECK` — the right fix depends on data this review cannot
generate, so neither is asked to be deleted.

## 4. Human evidence that the protein is a working type I interferon

This is what is new since the 2013 paper and what most of the verdicts rest on. All of it uses
**recombinant human IFN-epsilon applied to human cells**.

| Reference | System | Result |
|---|---|---|
| PMID:28045025 | human reporter lines and activated PBLs | recombinant IFN-epsilon blocks HIV after entry, up to viral protein translation; induces restriction factors including IFITM3 |
| PMID:35862222 | human VK2 (vaginal), Ect1 (ectocervical) and primary endometrial epithelial cells | MX1, OAS2, CXCL10 induced 10-100 fold |
| PMID:36897927 | human Ect1 and VK2 cells | ~90% reduction in Zika virus; STAT1/STAT2 nuclear translocation in response to hIFN-epsilon |
| PMID:39621805 | primary human Sertoli, Leydig and TCam-2 cells | ~98% reduction in Zika viral RNA and infectious titre with prophylactic rhIFN-epsilon |
| PMID:42117770 | human BEAS-2B, HEp-2, A549, AAT airway lines | antiviral against EMCV and an RSV clinical isolate; IC50 9 ng/mL vs 0.24 ng/mL for IFN-beta1 |

Key quotes used in the review:
[source: PMID:28045025 "we show that recombinant IFNɛ impairs HIV infection at stage(s) post HIV entry and up to the translation of viral proteins"]
[source: PMID:35862222 "The IRGs MX1, OAS2, and CXCL10 were substantially induced approximately 10-fold to 100-fold."]
[source: PMID:36897927 "IFNε treatment inhibited viral infection of both Ect1 and VK2 cells by ~90%, whether determined by plaque assay or viral RNA (Ect1 vRNA: 88% reduced) (Fig 2B–2E)."]
[source: PMID:36897927 "Similar reduction in viral titres or vRNA were elicited by IFNα (Ect1 vRNA: 78%) and IFNλ (Ect1 vRNA: 83%) (Fig 2B–2G), indicating that IFNε can generate an antiviral state equivalent to that of IFNα or IFNλ-III in epithelial FRT cell lines"]
[source: PMID:39621805 "At both time points, prophylactic IFNε treatment reduced the viral RNA and infectious virus titres by ~98%"]
[source: PMID:42117770 "As anticipated, IFNε possessed the highest best-fit IC50 value (9 ng/mL), followed by IFNλ1 (2.8 ng/mL) and IFNβ1 (0.24 ng/mL)."]
[source: PMID:42117770 "These results demonstrate that rhIFNε can induce a typical pro-inflammatory type I IFN antiviral gene signature in airway epithelial cells but that temporal expression of downstream ISGs is transient compared to rhIFNβ1 and rhIFNλ1 treatment"]

A caveat the review states rather than hides: the antiviral effect is **weak and cell-type
dependent**, not universal.
[source: PMID:42117770 "Using fluorescence as a surrogate marker of viral spread, rhIFNε pretreatment resulted in a significant reduction in virus fluorescence in BEAS-2B (Fig. 3C) and HEp-2 cells (Fig. 3D), but not in A549 or AAT cells (Fig. 3E and F), although there was a trend toward reduction in the latter cell lines."]
SARS-CoV-2 was not inhibited under the conditions tested (PMID:42117770, abstract).

## 5. Species discipline

Statements kept explicitly rodent, because the experiments are rodent and the review must not
present them as human:

- IFNAR dependence of signalling:
  [source: PMID:23449591 "Incubation of recombinant Ifnε with bone marrow derived macrophages (BMMs) from wild type (WT) mice induced IFN-regulated genes (IRGs) such as Irf7 and 2’5’oas (which encodes oligoadenylate synthetase) (Fig. 1A and 1B), whereas these IRGs were not induced in BMM from Ifnar1 or Ifnar2-deficient mice."]
- In vivo requirement for basal IRG levels:
  [source: PMID:23449591 "The basal levels of 2’5’oas, Irf7, and Isg15 were significantly reduced in uteri from Ifnε−/− mice, similar to the very low levels observed in Ifnar1−/− mice (Fig. 3A) indicating that Ifnε did signal in vivo."]
- Antibacterial protection (*Chlamydia muridarum*):
  [source: PMID:23449591 "More bacteria were detected in vaginal swabs of Ifnε−/− mice throughout the course of infection (Fig. 4B)."]
- Antiviral protection (HSV-2):
  [source: PMID:23449591 "These effects were observed at virus doses of 24 and 2400 pfu/mouse (Fig. 3C and D), and were consistent with elevated viral titres in infected vaginal tissues of Ifnε−/− mice at day 3 p.i., compared with WT animals."]
- NK cells in the infected uterus:
  [source: PMID:23449591 "Notably, both the percentage and total numbers of these cells were decreased in the uteri of Ifnε−/− mice (fig. S6A and B)."]

Non-human, non-rodent: recombinant **canine** IFN-epsilon promotes NK cytotoxicity, less potently
than canine IFN-alpha7:
[source: PMID:23964570 "rCaIFN-α7 was approximately 16-fold more potent than rCaIFN-ε in promoting natural killer cell cytotoxicity activity."]

An evolutionary datum worth recording: IFNE is a natural knockout in pangolins, and the paper that
found it frames the gene as a skin and mucosal immunity gene, which is independent support for the
mucosal reading of its role:
[source: PMID:27510566 "we found that interferon epsilon (IFNE), exclusively expressed in epithelial cells and important in skin and mucosal immunity, is pseudogenized in all African and Asian pangolin species that we examined, perhaps impacting resistance to infection."]

## 6. A second, unresolved controversy: is IFN-epsilon really not pathogen-inducible?

Three datasets published after 2013 contradict the "constitutive, never induced" model, and two of
them are human:

- Human PBMCs respond to a TLR3 agonist (poly(I:C), i.e. exogenous double-stranded RNA) and to LPS:
  [source: PMID:37954158 "IFNɛ transcripts were low at baseline but were significantly up-regulated in response to TLR3 or TLR4 activation (Figure 2A)."]
  [source: PMID:37954158 "Likewise, TLR3 and TLR4 agonists, but not TLR2, TLR5, TLR7, or TLR9 agonists, induced a significant up-regulation of IFNɛ expression in PBMCs"]
  and the authors say so themselves:
  [source: PMID:37954158 "Our findings contrast with a prior work showing that TLR agonists do not induce IFNɛ in primary BMDMs, mouse embryonic fibroblasts, or a mouse macrophage cell line RAW264.7"]
- IFNE rose after RSV infection in nasal epithelial cultures from 1-year-olds but not from newborns
  (PMID:42117770, Fig. 1C).
- IFN-epsilon is markedly up-regulated in HPV-infected keratinocytes and condyloma warts
  (PMID:37516644, abstract; cached abstract-only).

This matters for one row only, `GO:0043330` response to exogenous dsRNA, which turns out to have
direct human support rather than family-level support alone. It does **not** change the action on
that row (see section 9).

The same paper also reports protection that does not need IFNAR1, which, if it holds, would be a
real anomaly for a type I interferon:
[source: PMID:37954158 "Critically, intravaginal administration of recombinant IFNɛ protected Ifnɛ-/- mice and highly susceptible Ifnar1-/- mice against vaginal ZIKV infection, indicating that IFNɛ was sufficient to provide protection even in the absence of signals from other type I IFNs and in an IFNAR1-independent manner."]
Nothing in this review depends on that claim, and the `GO:0005132` row is kept on the evidence that
IFN-epsilon does engage IFNAR. The anomaly is recorded in `suggested_questions`.

## 7. Donor and seed identifiers (each resolved, none guessed)

| id on the GOA row | what it is | how resolved |
|---|---|---|
| UniProtKB:Q80ZF2 | mouse Ifne | EBI proteins API (`Interferon epsilon`, gene `Ifne`, *Mus musculus*); also `PTHR11691-entries.csv` |
| ensembl:ENSMUSP00000059199 | mouse Ifne protein, Ensembl Compara projection | GOA row only; named, not independently resolved |
| UniProtKB:P01563 | human IFNA2, interferon alpha-2 | EBI proteins API |
| UniProtKB:P01574 | human IFNB1, interferon beta | EBI proteins API |
| UniProtKB:Q9P0W0 | human IFNK, interferon kappa | EBI proteins API |
| MGI:MGI:107657 | mouse Ifnb1 | NCBI eutils: esearch `MGI:MGI:107657 AND mouse[ORGN]` then efetch on GeneID 15977, whose record carries `MGI:107657` |
| MGI:MGI:107659 | mouse Ifna9 | same method, GeneID 15972 |
| MGI:MGI:107662 | mouse Ifna6 | same method, GeneID 15969 |
| MGI:MGI:107664 | mouse Ifna4 | same method, GeneID 15967 |
| MGI:MGI:107668 | mouse Ifna1 | same method, GeneID 15962 |
| MGI:MGI:2448469 | mouse Ifnz, interferon zeta | same method, GeneID 319146 |
| RGD:2865 | rat Ifnb1 (UniProtKB:P70499) | EBI dbfetch `uniprotxml` for P70499 carries `<dbReference type="RGD" id="2865">`; rest.rgd.mcw.edu is blocked |
| PANTHER:PTN000190054 | PAINT ancestral node, MF and CC rows | GOA row only; data.pantherdb.org unreachable, node not inspected |
| PANTHER:PTN002618644 | PAINT ancestral node, the immune-process rows | GOA row only; not inspected |
| InterPro:IPR000471 | Interferon_I signature | UniProt `DR InterPro` line; `PTHR11691-metadata.yaml` gives `integrated: IPR000471` |
| UniProtKB-SubCell:SL-0243 | Secreted | GOA row; matches the entry's `CC SUBCELLULAR LOCATION` |

**A caution about the NCBI route.** `esearch` on `MGI:MGI:NNNNN` without an organism filter
returned human genes (VPS52, CEBPA, GNAI2) for three of these ids, because the number also matches
a GeneID. Every id above was therefore confirmed by fetching the candidate gene record and reading
its own `MGI:` cross-reference back. Nothing here is asserted from the first hit of a bare search.

### What the seeds actually carry (QuickGO `geneProductId` query, exact term, 2027-01-01)

This stands in for the PANTHER tree, which could not be fetched. `just phylo` cannot be run here,
so there is no `IFNE-phylo.yaml` and **no node placement was inspected**; accordingly no IBA row is
overruled in this review. What the query shows is that every node the rows come from has
experimental grounding in a descendant:

- mouse Ifnb1 (P01575) carries GO:0002250 and GO:0006959 by IDA (PMID:17277142, MGI), GO:0005125 by
  IDA (PMID:15240719, MGI), GO:0042742 by IDA (PMID:15240719, MGI), GO:0051607 by IDA
  (PMID:17277142, MGI) and GO:0060337 by IMP (PMID:27129230, UniProt).
- mouse Ifna1 (P01572) carries GO:0002286 and GO:0002323 by IDA (PMID:19130550, MGI).
- mouse Ifna4 (P07351) and Ifna9 (P09235) carry GO:0002323 by IDA (PMID:19130550, MGI).
- mouse Ifna6 (P07350) carries GO:0051607 by IDA (PMID:19130550, MGI), on two rows.
- human IFNB1 (P01574) carries GO:0002312 by IMP (PMID:12932356, UniProt) and GO:0043330 by IDA
  (PMID:21266579, assigned by MGI).
- human IFNK (Q9P0W0) carries GO:0005132 by IDA (PMID:11514542, UniProt).
- mouse Ifnz (Q8BQT1), a seed on the `GO:0005132` row, carries **no** experimental or
  orthology-transfer row at all: its 15 annotations are IBA and IEA only. A seed that is itself
  only a recipient adds nothing to that row, but the row has IFNK's IDA behind it as well, so this
  is recorded and not used to overrule anything.

Assigners were read from QuickGO's `assignedBy` field, not assumed: the rodent subtype rows are
**MGI**, not UniProt, and the human IFNB1 B-cell row is **UniProt**.

A methodological warning for anyone repeating this. A first pass asked QuickGO for
`goId=GO:0002250&taxonId=10090&limit=200` and filtered the rows whose symbol began `Ifn`; mouse
Ifnb1's IDA row was **not** in the page, because the result was truncated at 200 of many more hits.
Read as an absence that would have been a clean, confident and entirely false "no experimental
grounding exists". The per-accession queries above are what the seed claims rest on.

## 8. Term checks (QuickGO, `relations=is_a,part_of`, fetched 2027-01-01)

Every GO id in this review was checked in QuickGO; **none of the 15 distinct terms in
`IFNE-goa.tsv` is obsolete**, and neither is `GO:0002385`. QuickGO rather than OLS was the source
for every ancestry statement, per the project's standing instruction.

- `GO:0005132` type I interferon receptor binding has `GO:0005126` cytokine receptor binding among
  its 7 is_a/part_of ancestors (`GO:0005126` in turn under `GO:0005102` signaling receptor
  binding). So the InterPro2GO row for the parent is entailed by the child asserted on this gene.
- `GO:0006952` defense response has 176 is_a/part_of descendants, of which **four are asserted on
  this gene**: `GO:0002323`, `GO:0042742`, `GO:0051607` and `GO:0060337`. That is what makes the
  bare defense-response row uninformative rather than wrong.
- `GO:0005125` cytokine activity sits under `GO:0048018` receptor ligand activity and
  `GO:0098772` molecular function regulator. It is **not** under `GO:0005126`, so the cytokine
  activity and receptor binding rows are in different branches and neither subsumes the other.
- `GO:0098586` cellular response to virus (9 ancestors) and `GO:0051607` defense response to virus
  (11 ancestors) are **siblings**: neither is an is_a/part_of ancestor or descendant of the other.
  Both sit under `GO:0009615` response to virus, which is not on this gene. They are kept as two
  distinct claims.
- `GO:0002250` adaptive immune response has only 5 ancestors and is not an ancestor of
  `GO:0002286` or `GO:0002312`; those two sit under `GO:0002285` lymphocyte activation involved in
  immune response. No parent/child pair among the four lymphocyte rows.
- `GO:0043330` response to exogenous dsRNA: 6 ancestors (`GO:0043331`, `GO:1901698`, `GO:0042221`,
  `GO:0050896`, `GO:0008150`). It shares only the generic response-to-chemical ancestors with the
  hormone terms considered in section 10.
- `GO:0060337`'s own definition names this protein's subtype explicitly. QuickGO gives it, in full,
  as: "The series of molecular signals initiated by type I interferon binding to its receptor on
  the surface of a target cell, and ending with the regulation of a downstream cellular process,
  e.g. transcription. Type I interferons include the interferon-alpha, beta, delta, episilon,
  zeta, kappa, tau, and omega gene families." (the misspelling of epsilon is GO's, reproduced as
  fetched).

## 9. Row-by-row reasoning, in brief

19 rows (counted as `tail -n +2 IFNE-goa.tsv | wc -l`): 10 IBA, 5 IEA, 2 ISS, 2 NAS; by aspect,
14 biological process, 3 molecular function, 2 cellular component. No IDA, IMP, TAS or ND row
exists on this entry, and there are **no Reactome rows at all**, so the local `reactome/` cache had
nothing to check for this gene. Two terms carry two rows each from the same mouse donor
(`GO:0042742` and `GO:0051607`, one ISS and one Ensembl IEA); two more carry two rows from
different sources (`GO:0005576` IBA + IEA; `GO:0060337` IBA + NAS). None of these pairs is a
byte-identical duplicate, so no `DUPLICATE_ASSERTION` defect is filed.

- **ACCEPT, core**: `GO:0005125` cytokine activity; `GO:0005132` type I interferon receptor
  binding; `GO:0005576` extracellular region (both rows); `GO:0060337` type I
  interferon-mediated signaling pathway (both rows); `GO:0051607` defense response to virus (both
  rows); `GO:0042742` defense response to bacterium (both rows).
- **TOO_GENERAL**: `GO:0005126` cytokine receptor binding and `GO:0006952` defense response, each
  with an asserted descendant on this gene, as set out in section 8. Deliberately not MODIFY:
  under the 2026-11-14 maintainer ruling MODIFY needs the row's own evidence to reach the
  replacement, and each of these rows is an InterPro family-signature match, not a measurement.
- **KEEP_AS_NON_CORE**: the four lymphocyte rows (`GO:0002250`, `GO:0002286`, `GO:0002312`,
  `GO:0002323`), `GO:0006959` humoral immune response, `GO:0043330` response to exogenous dsRNA,
  and `GO:0098586` cellular response to virus.

Counted with a YAML parser over the finished review rather than by hand: 20 `existing_annotations`
entries, being the 19 GOA rows plus one NEW; 10 ACCEPT, 7 KEEP_AS_NON_CORE, 2 TOO_GENERAL, 1 NEW;
26 references; 5 structured `source_defects`; 132 `supporting_text` quotes in the review YAML and
164 across the review and these notes together (`quote_check`, all verified, no malformed markdown
markers). Every row carries at least one quoted `supported_by` item, including the two TOO_GENERAL
rows and all seven KEEP_AS_NON_CORE rows. Each row's `supporting_entities` was compared with its own
WITH/FROM column item for item by the same script; there are no mismatches, and no row's qualifier
differs from the GOA row's.

The reason the lymphocyte rows are non-core is the participation test, not the evidence code: the
proliferation, differentiation, class switching and cytotoxic programmes the terms name are
performed by the responding lymphocyte after IFNAR engagement. This is the same reading the
`genes/human/IFNA7` review took for the same five PAINT rows, and it is kept consistent here.
`GO:0006959` humoral immune response is a closer fit for IFN-epsilon than for the leucocyte-derived
subtypes, because its definition is "An immune response mediated through a body fluid" and the
human protein is measurable in cervicovaginal lavage; it is still non-core, because the term names
the response and not the ligand's own step.

`GO:0043330` stays non-core for a reason the repository has already worked out: `projects/IEP.md`
records the GO best-practice bar that response-to terms are for gene products *required for the
response to occur*, and a change in a gene's own abundance is not participation. The human
poly(I:C) result is cited on the row as real support for the claim, not as grounds to promote it.

`GO:0098586` cellular response to virus is the one row where the newer literature cuts against the
textbook account of this gene, and the review says so on the row rather than suppressing it.

## 10. The one NEW row, and the terms rejected

**Proposed: `GO:0002385` mucosal immune response, IDA, PMID:35862222.** QuickGO definition, in
full: "An immune response taking place in mucosal tissues, including those of the intestinal tract,
nasal and upper respiratory tract, and genital tract."

The four checks CLAUDE.md requires before a NEW process term:

1. **Which entity performs the step.** The secreted interferon engages IFNAR on mucosal epithelium
   and drives the protective interferon-regulated gene state there; that state is the mucosal
   immune response, and the ligand performs its first step. It is not merely necessary for, or
   consumed by, the process.
2. **Not already in GOA under any code.** `GO:0002385` is not one of the 15 distinct terms in
   `IFNE-goa.tsv`.
3. **Redundancy.** Neither `GO:0002385` nor any of those 15 terms is an is_a/part_of ancestor or
   descendant of the other: `GO:0002385` has 6 ancestors (none of them a gene term) and 16
   descendants (`GO:0002227`, `GO:0002389`, `GO:0002394`, `GO:0002400`, `GO:0002401`, `GO:0002402`,
   `GO:0002403`, `GO:0002404`, `GO:0002405`, `GO:0002406`, `GO:0002412`, `GO:0002415`,
   `GO:0002425`, `GO:0002426`, `GO:0002427`, and itself), none of them on the gene.
4. **Comparator check, run by term id so a positive can be returned.** `GO:0002385` has 390
   exact-term annotations across all taxa (3731 descendant-inclusive); restricted to human and
   mouse and to the IDA/IMP/IGI/IEP/TAS/NAS evidence classes (QuickGO
   `evidenceCode=ECO:0000314,ECO:0000315,ECO:0000316,ECO:0000270,ECO:0000305,ECO:0000304` with
   `evidenceCodeUsage=descendants`) it returns 8 on the exact term and 40 descendant-inclusive,
   so the query is not a false-absence machine. Among the 8, **mouse Ifnl2 carries `GO:0002385`
   by IDA from PMID:21518880, assigned by UniProt** — a mucosal interferon standing in exactly
   IFN-epsilon's role — together with Ifnlr1 by IMP from the same paper. The
   descendant-inclusive set adds mucosal effectors and their receptors: PIGR, LTF, CAMP, DEFA1,
   DEFA3, DEFB1, RNASE3, BPIFB1 (human, IDA) and Cldn2, Nod2 (mouse, IMP); Ffar2 and Ffar3
   (mouse, IMP) are on the exact term.
   The convention therefore exists and an interferon already sits inside it.

Evidence code IDA, anchored on PMID:35862222, because the purified human gene product was applied
directly to human mucosal epithelial cells and the protective gene programme was read out, and
because the endogenous protein was measured in mucosal secretions in the same work. The
organism-level in vivo demonstration is rodent and is stated as rodent.

The IFNL3 review in this repository did **not** propose `GO:0002385` for human IFNL3. The
distinction is not arbitrary: IFN-lambda-3 is not tissue-restricted in the way IFN-epsilon is,
whereas for IFN-epsilon the mucosal restriction is the defining, human-documented property —
uniquely and selectively expressed in the hFRT epithelium, the only interferon expressed there, and
detectable in cervicovaginal secretions.

### Terms considered and rejected

- **`GO:0002227` innate immune response in mucosa** — the most tempting term, and barred. QuickGO
  puts `GO:0006952` defense response among its 17 is_a/part_of ancestors, and this gene carries
  `GO:0006952`. CLAUDE.md's bar on a term that is an ancestor or descendant of one the gene already
  carries is flat and is not mine to argue around, so the narrower term is dropped and the broader
  sibling `GO:0002385`, which has no such overlap, is proposed instead.
- **`GO:0032570` response to progesterone** and **`GO:0071393` cellular response to progesterone
  stimulus** — both live, neither on a project drop list (checked against `projects/**`, including
  `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv`), and both clear the
  redundancy bar. Rejected anyway. The evidence is that progesterone lowers *IFNE's own
  transcription*, which would make this an IEP-shaped claim, and `projects/IEP.md` is this
  repository's own survey of exactly that failure mode, quoting GO's best-practice bar that
  response-to terms are for gene products required for the response to occur. Adding one would
  manufacture precisely the row the project is trying to clear. The hormonal regulation is recorded
  in the description, here, and in `suggested_questions` instead.
- **`GO:0043627` response to estrogen and `GO:0032355` response to estradiol** — rejected for the
  same reason and for a second one: the only oestrogen induction is in ovariectomised mice, and the
  human promoter and primary-cell assays found no oestrogen effect at all (PMID:35862222).
- **`GO:0045071` negative regulation of viral genome replication** — clears the redundancy bar
  (no overlap with the gene's terms), but fails the participation test: the restriction factors
  IFN-epsilon induces block replication; IFN-epsilon does not. `GO:0051607`, already on the gene
  and accepted, is the right level.
- **`GO:0005615` extracellular space** and other sub-terms of `GO:0005576` — `GO:0005615` is
  obsolete (merged into `GO:0005576` as the same concept; checked in QuickGO, not in the stale
  `cache/go/terms.csv`), and the live sub-terms of `GO:0005576` are barred as descendants of a
  term the gene carries. The batch-9 ruling that the flat bar applies to cellular-component
  terms as well as process terms was followed.

## 11. Source defects filed

Five, all against records rather than rows:

1. **UNIPROT, `CC:DEVELOPMENTAL STAGE`** — `OUTDATED_STATEMENT`, `CHECK`. The entry states that
   expression is highest in the proliferative phase and about 10-fold lower in the secretory
   phase, on PubMed:23449591 (six women); a 2022 study of 33 women phased by serum progesterone
   found the opposite. The review cannot say which is right, so the resource is asked to check, not
   to delete.
2. **UNIPROT, `CC:INDUCTION`** — `OUTDATED_STATEMENT`, `CHECK`. "By estrogens", carrying
   `ECO:0000305|PubMed:23449591`, rests on oestrogen administration to ovariectomised mice; the
   human IFNE promoter did not respond to oestrogen and primary human endometrial cells did not
   change their IFNE expression on oestrogen stimulation, while progesterone repressed both.
3. **UNIPROT, `CC:TISSUE SPECIFICITY`** — `OUTDATED_STATEMENT`, `CHECK`. "Endometrium-specific."
   Human IFN-epsilon protein is also in vaginal and ectocervical epithelium (PMID:35862222),
   IFNE is basally transcribed in airway epithelial lines (PMID:42117770), and the protein is
   present in human testis (PMID:39621805).
4. **AFFINAGE, the dated-findings table** — `OTHER`, `CHECK`. One row is dated 2019 and cites
   PMID:27510566 (Genome Res, 2016) and PMID:38195813 (Sci Rep, 2024) together; neither paper is
   from 2019, and the row merges two studies eight years apart. Titles and years were read from
   NCBI eutils esummary. The substantive claim in that row is right: the 2016 paper does report
   IFNE pseudogenisation in all pangolin species examined.
5. **AFFINAGE, `molecular_activity`** — `WRONG_TERM`, `DELETE_VALUE`, `CONFIRMED`. The mechanism
   profile grounds the gene's molecular activity on `GO:0060089` molecular transducer activity
   alongside `GO:0048018` receptor ligand activity. `GO:0060089` is wrong: QuickGO defines it as a
   compound molecular function in which an effector function is controlled by one or more
   regulatory components, it is not among `GO:0005125`'s seventeen is_a/part_of ancestors, and a
   secreted ligand is not a transducer. `GO:0048018` is merely uninformative, being an is_a
   ancestor of a term the gene already carries.

## 12. Assessment of the Affinage record

Relevant and largely accurate, and it is the reason several of the newer papers were found. It is
**cited nowhere** in the review, because on inspection every claim of its that a row needs is also
in a primary source that the row cites, and CLAUDE.md says a provider record should not be cited
beside the paper it merely restates. Defects and weaknesses found:

- The dated-findings year error described above.
- Its mechanism profile grounds the molecular activity on `GO:0048018` receptor ligand activity and
  `GO:0060089` molecular transducer activity. The first is an is_a ancestor of `GO:0005125`, which
  the gene already carries, so it adds nothing. The second is wrong: QuickGO defines `GO:0060089`
  as "A compound molecular function in which an effector function is controlled by one or more
  regulatory components", it is not among `GO:0005125`'s 17 is_a/part_of ancestors, and a secreted
  ligand is not a transducer. Its pathway grounding, Reactome R-HSA-168256 Immune System and
  R-HSA-162582 Signal Transduction, is top-of-hierarchy and uninformative.
- Its narrative says endometrial expression varies "under progesterone control via the progesterone
  receptor acting on the IFNE promoter" without the sign. The control is negative, and the same
  paper found no oestrogen effect on the human promoter — which contradicts the record's own
  framing of IFN-epsilon as oestrogen-regulated elsewhere and contradicts UniProt. The record does
  not flag either conflict.
- Its canine entry says rCaIFN-epsilon "exhibited natural killer cell cytotoxicity activity", which
  ascribes cytotoxicity to the interferon; the paper reports promotion of NK cytotoxicity, about
  16-fold less potently than canine IFN-alpha7.
- Its testis entry does not separate the mouse result from the human one; the paper establishes the
  cell-type distribution in mouse and reports a similar pattern in human tissue.
- Claims taken from papers not fetched here (equine endometrium PMID:29807828, camel IFN-epsilon
  PMID:31490936, LCN2/PERK PMID:37321037, pemphigus PMID:41491145, pangolin RNA-seq PMID:38195813)
  are neither relied on nor endorsed.

## 13. What could not be checked

- **PANTHER.** `data.pantherdb.org` is blocked, so `just phylo` could not run, there is no
  `IFNE-phylo.yaml`, and neither PTN000190054 nor PTN002618644 was inspected. No IBA row is
  overruled here, so no tree quote is required; the `missing_tree_evidence` check has nothing to
  fire on.
- **No family review exists.** `interpro/panther/PTHR11691/` holds only `PTHR11691-entries.csv` and
  `PTHR11691-metadata.yaml`; there is no `PTHR11691-review.yaml` and no `PTHR11691-paint.tsv`, so
  the family/gene crosscheck has no family review to run against and no PAINT extract could be
  compared with any row's WITH/FROM column. `PTHR11691-entries.csv` is a representative subset
  (85 lines listing 84 proteins, against 5460 family members in the metadata) and is cited only as
  a lead for who the seed accessions are, which is all it can show. It does confirm that human
  Q86WN2, mouse Q80ZF2 and pig A7UHZ5 are all placed in PTHR11691:SF8.
- **Reactome.** No Reactome row exists on this gene, so nothing in `reactome/` was applicable.
  `reactome.org` is blocked in any case.
- **Full text of nine cited papers** (PMID:15233997, PMID:28045025, PMID:31734130, PMID:37516644,
  PMID:23964570, PMID:19130550, PMID:17277142, PMID:11514542, PMID:12932356) is not cached; each
  was checked with `grep full_text_available:` and is `false`, so every quote from them is from the
  abstract and is labelled `ABSTRACT` in the review. Quotes from the seven papers whose
  `full_text_available:` is `true` are taken from Results, not from the abstract.
- **Receptor-affinity numbers.** No primary measurement of human IFN-epsilon's IFNAR1/IFNAR2
  binding constants was found in a fetchable source. The review therefore states that IFN-epsilon
  binds IFNAR1 and IFNAR2 with lower affinity than IFN-alpha or IFN-beta on the strength of a
  review (PMID:31734130) and does not give a figure.

## 14. Curation gaps (not knowledge gaps)

- Mouse Ifne (Q80ZF2) carries GO:0042742 and GO:0051607 by IMP from PMID:23449591, but nothing for
  the signalling pathway its own Figure 1 establishes in Ifnar1/Ifnar2-deficient macrophages; its
  `GO:0060337` row is IBA only. That is an MGI/UniProt curation gap, recorded here rather than as a
  `knowledge_gaps` entry.
- Human IFNE has no experimental GO row of any kind, although recombinant human IFN-epsilon has now
  been assayed directly on human cells in at least five published studies. That is the whole point
  of this batch and is likewise a curation gap.
