# IFNL3 (Q8IZI9) — research notes

Human interferon lambda-3 / interleukin-28B. 196-aa precursor, 21-aa signal peptide, mature
chain 22-196, three disulfide bonds, secreted. PANTHER family PTHR31943 (INTERLEUKIN-28 AND 29),
subfamily PTHR31943:SF1 (INTERFERON LAMBDA-2-RELATED); InterPro IPR029177 (INF_lambda);
Pfam PF15177; PROSITE PS52077 (IFN_III). Gene cluster on 19q13 with IFNL1, IFNL2, IFNL4.

## Starting position

GOA (2026) carries 14 rows and **not one positive experimental row**: 4 IBA (GO_REF:0000033),
5 IEA (InterPro2GO and UniProt SubCell), 2 NAS (Complex Portal, PMID:30936491), 2 ISS
(GO_REF:0000024, donor UniProtKB:B4ER10) and 1 Reactome TAS. That is the reason this gene is in
the batch. The literature situation is the opposite of the annotation situation: the human
protein has a crystal structure, structure-guided mutagenesis with quantitative antiviral
read-outs, measured receptor affinities, a ternary receptor-complex structure, cell-surface
binding data on primary human cells, and antiviral data in three human systems.

## Key papers

### PMID:12469119 — Sheppard et al. 2003, Nat Immunol (abstract only in cache)
Discovery paper (ZymoGenetics). Identified IL-28A, IL-28B and IL-29 and the heterodimeric
class II receptor. "We found that like type I IFNs, IL-28 and IL-29 were induced by viral
infection and showed antiviral activity." "However, IL-28 and IL-29 interacted with a
heterodimeric class II cytokine receptor that consisted of IL-10 receptor beta (IL-10Rbeta)
and an orphan class II receptor chain, designated IL-28Ralpha."
**IL-28B is this gene.** UniProt cites it on Q8IZI9 for FUNCTION and INDUCTION
(ECO:0000269|PubMed:12469119). It is also the paper behind IFNL1's GO:0032003 IPI row.

### PMID:12483210 — Kotenko et al. 2003, Nat Immunol (abstract only in cache)
Independent discovery; named the three proteins IFN-lambda1/2/3 and identified CRF2-12
(IFN-lambdaR1) + CRF2-4 (IL-10R2). "The expression of IFN-lambda mRNAs was inducible by viral
infection in several cell lines." "Both receptor chains are constitutively expressed on a wide
variety of human cell lines and tissues and signal through the Jak-STAT (Janus
kinases-signal transducers and activators of transcription) pathway."
Source of the ECO:0000269 SUBCELLULAR LOCATION (Secreted) statement on Q8IZI9.

### PMID:19457860 — Gad et al. 2009, J Biol Chem (abstract only in cache; PMC2742852 not served)
**The key structural/functional paper on this protein.** "We have determined the crystal
structure of human IFN-lambda3 and characterized the interaction with its receptor complex
through structure-based site-directed mutagenesis. The ability of IFN-lambda3 mutants to signal
was determined by measuring the antiviral activity and induced STAT2 phosphorylation."
PDB 3HHC. The per-residue results are curated onto the UniProt entry as MUTAGEN features
(precursor numbering): K57A 51-fold, D58A 43-fold, V118A 68-fold, Q121A 46-fold, F176A 40-fold,
F179A 650-fold decrease in antiviral activity, all ECO:0000269|PubMed:19457860. So the human
protein's receptor-binding surface and its antiviral activity were both measured.
Note Gad's paper numbering is mature-chain numbering and does not map 1:1 onto the UniProt
precursor positions; no residue number is asserted in the review except by quoting UniProt.

### PMID:18987645 — Dellgren et al. 2009, Genes Immun (abstract only in cache)
All three human IFN-lambda isoforms produced and compared. "Surprisingly, we found
IFN-lambda3 to possess the highest specific activity of the human IFN-lambda subtypes,
exhibiting a twofold higher activity than IFN-lambda1 and a 16-fold higher activity than
IFN-lambda2." The abstract does not name the assay used to define specific activity, so the
review does not state one.

### PMID:28329704 — Mendoza et al. 2017, Immunity (FULL TEXT cached)
Ternary complex IFN-lambda3(H11)/IFN-lambdaR1/IL-10Rbeta, PDB 5T5W (chain C = Q8IZI9 34-195).
Wild-type measurements, which is what matters here:
- "When displayed on yeast, IFN-λ3 bound to IFN-λR1 with a titration midpoint of approximately
  400 nM (Figures S1A and S1B)."
- "Thus, yeast displayed IFN-λ3 is properly folded and forms a binary complex with IFN-λR1 that
  is recognized by IL-10Rβ, albeit with very low affinity (Figure 1A)."
- "H11 has a 5-fold higher affinity for IFN-λR1 (KD∼150 nM) relative to the wild-type IFN-λ3
  affinity for IFN-λR1 (KD∼850 nM) (Figure S1D)."
- "H11 improved the EC50 for phospho-STAT1 on type I and III IFN-responsive Hap1 cells by
  100-fold relative to wild-type IFN-λ3."
- "H11 improved antiviral activity in Huh7.5 cells infected with HCV, with potency 12-fold
  higher than wild-type IFN-λ3, though 10-fold less potent than IFN-ω."
- "We focused our efforts on IFN-λ3 because a crystal structure has been reported (Gad et al.,
  2009) and because it has the highest antiviral potency among the natural IFN-λs (Dellgren et
  al., 2009)."
**Adverse point, recorded rather than glossed:** "Indeed, when we attempted to form a ternary
complex between wild-type IFN-λ3, IFN-λR1, and IL-10Rβ, we did not observe a stable ternary
complex by gel filtration chromatography." The crystallised ternary complex therefore used H11,
an affinity-matured variant carrying five mutations, not the wild-type protein. This is why no
GO:0032002 (interleukin-28 receptor complex) row is proposed here.

### PMID:32353085 — Santer et al. 2020, PLoS Pathog (FULL TEXT cached)
Direct cell-surface binding of recombinant human IFN-lambda3 to primary human cells, plus ISG
induction and virus restriction.
- "Collectively, these results show that primary epithelial cells and specific human immune cell
  subsets bind IFN-λ3, but epithelial cells bind IFN-λ3 at a much higher level."
- "IFN-λ3 also did not significantly bind Huh7 IFNLR1 knockout cells, which were previously
  shown to be unresponsive to IFN-λ3 stimulation [49] (S3D Fig)." — receptor specificity control.
- "B cells, monocytes, pDCs, and mDCs all bound IFN-λ3, whereas little IFN-λ3 bound to total T
  cells, NK cells, and neutrophils (Fig 1B and 1D)."
- "Both monocytes and neutrophils failed to upregulate ISGs in response to IFN-λ3 (Fig 2A),
  demonstrating that the IFN-λ3 we detected bound to monocytes in our binding assay does not
  induce ISG induction, at least under the conditions tested."
- "CD4+ T cells treated with either IFN-λ3 or IFN-α2 had significantly decreased HIV-1 p24
  positive cells, indicating IFN-λR or IFN-αR signaling inhibited HIV-1 infection (Fig 7C and
  7D)."
- Immunomodulation cuts both ways: "Previously, we demonstrated that IFN-λ3 inhibited human B
  cell antibody production and decreased the Th2 response to an H1N1 influenza vaccine antigen
  [47]" and the paper's own conclusion is that it may "promote type 1 and antiviral responses
  and dampen type 2 immune responses." The sign of its effect on an immune response is
  arm-dependent, which is why GO:0050778 is kept as non-core rather than accepted.

### PMID:32070272 — Guo et al. 2020, BMC Mol Cell Biol (FULL TEXT cached)
Human IFN-lambda3 expressed from a hepatocyte-specific minicircle vector in human HepG2.2.15
cells: "Like MC.IFN⍺, MC.IFNλ3 can inhibit both viral antigens (HBsAg and HBeAg) expression and
viral DNA release (Fig. 2; Table 1)." Human-cell support for reduction of HBV DNA. Caveat: the
cytokine is produced by the same cells it acts on (autocrine, overexpressed), so it shows the
effect of the gene product without isolating a paracrine route.

### PMID:30936491 — Mesev, LeDesma & Ploss 2019, Nat Microbiol (review; FULL TEXT cached)
The secondary source Complex Portal cites for both NAS rows. "Each type has a distinct
heterodimeric cell surface receptor: type I IFNs bind to the IFNAR receptor complex (composed of
IFNAR1 and IFNAR2); type III IFNs bind to the IFNLR receptor complex (composed of INFLR1 and
IL-10Rβ)." (the "INFLR1" typo is in the source). Also "Binding of type III IFNs with IFNLR forms
a similar ternary complex, the stability of which increases when ligands are engineered to bind
more strongly36." One internal inconsistency: it states "As of yet, the binding affinities of
type III IFNs have not been calculated", while its own reference 36 (Mendoza 2017) reports KD
values for wild-type IFN-lambda3 against IFN-lambdaR1.

### PMID:24371053 — Reuter et al. 2014, J Virol (abstract only in cache)
The basis of the ISS donor. Recombinant chicken IFN-lambda: "We could demonstrate that chIFN-λ
markedly inhibited replication of various virus strains, including highly pathogenic influenza A
viruses, in ovo and in vivo, as well as in epithelium-rich tissue and cell culture systems."
This is the paper behind B4ER10's own GO:0045071 and GO:0051607 IDA rows (both assigned by
UniProt, verified in QuickGO), so both human ISS rows do rest on donor experimental annotations.

### PMID:23291588 — Prokunina-Olsson et al. 2013, Nat Genet (abstract only in cache)
Reassigns the famous "IL28B" HCV-clearance signal. "ss469415590[ΔG] is a frameshift variant that
creates a novel gene, designated IFNL4, encoding the interferon-λ4 protein (IFNL4), which is
moderately similar to IFNL3." rs12979860 is in high LD with it. Consequence for curation: the
large rs12979860/IL28B genetic-association literature is not functional evidence about the IFNL3
protein, and nothing in this review rests on it.

## Donor and seed identifiers (all read off the GOA row or verified in QuickGO)

| id | what it is | how verified |
|---|---|---|
| UniProtKB:B4ER10 | chicken (Gallus gallus) IFNL3 | PTHR31943-entries.csv; carries GO:0045071 and GO:0051607 by IDA (PMID:24371053, assigned by UniProt) in QuickGO |
| UniProtKB:K9M1U5 | human IFNL4 | PTHR31943-entries.csv; QuickGO (GO:0005125 IMP, GO:0051607 IMP, PMID:23291588, UniProt) |
| UniProtKB:Q8IU54 | human IFNL1 | PTHR31943-entries.csv; QuickGO |
| PANTHER:PTN001277107 | PAINT ancestral node for the family | GOA row only; data.pantherdb.org unreachable, node not inspected |
| MGI:MGI:2450574, MGI:MGI:3647279 | mouse seeds | **could not be resolved** — informatics.jax.org is not reachable from this environment, so no mouse gene symbol is asserted anywhere in the review |
| InterPro:IPR029177 | INF_lambda signature | UniProt DR line; PTHR31943 metadata (`integrated: IPR029177`) |
| UniProtKB-SubCell:SL-0243 | Secreted | GOA row; matches the entry's CC SUBCELLULAR LOCATION |

Rodent experimental anchors that exist in the family (stated by accession, not by MGI id):
mouse Ifnl3 (Q8CGK6) carries GO:0045087 and GO:0005576 by IDA from PMID:16751416, **assigned by
MGI**; mouse Ifnl2 (Q4VK74) carries GO:0051607 and GO:0002385 by IDA from PMID:21518880,
**assigned by UniProt**.

## PANTHER / PAINT

`just phylo` could not be run: data.pantherdb.org is blocked, so no IFNL3-phylo.yaml exists and
no node placement was inspected. There is **no** `interpro/panther/PTHR31943/PTHR31943-paint.tsv`
in this checkout; the only family file is `PTHR31943-entries.csv`, which is a representative-entry
subset (964 proteins in the family per PTHR31943-metadata.yaml, 7 listed) and is **not** a PAINT
extract. It is cited only as a lead for who the seed accessions are, which is all it can show.
Consequently no IBA row is overruled in this review; each was judged on the biology of the human
protein, and all four are kept.

## Term checks (OLS / QuickGO, December 2026)

- GO:0005125 cytokine activity **is_a** GO:0048018 receptor ligand activity. So the Affinage
  record's GO:0048018 grounding is an ancestor of a term already on the gene and adds nothing.
- GO:0038196 type III interferon-mediated signaling pathway has GO:0045087 innate immune response
  among its is_a/part_of ancestors, but **not** GO:0007259 and **not** GO:0051607. The path was
  traced edge by edge with the QuickGO graph endpoint rather than read off the flat ancestor list,
  because the first route guessed from the labels was wrong: GO:0140888 interferon-mediated
  signaling pathway does **not** have GO:0045087 or GO:0006955 among its ancestors. The real path
  is `GO:0038196 --part_of--> GO:0071358 cellular response to type III interferon --is_a-->
  GO:0034342 response to type III interferon --part_of--> GO:0045087`.
  So GO:0045087 is entailed by a more specific term
  asserted on this gene (TOO_GENERAL), while GO:0007259 and GO:0051607 are separate claims that
  stand on their own evidence.
- GO:0007259 sits under GO:0097696 cell surface receptor signaling pathway via STAT; GO:0038196
  sits under GO:0019221 cytokine-mediated signaling pathway. Neither entails the other.
- GO:0045071 is under GO:0045069 regulation of viral genome replication / GO:0050792 regulation of
  viral process, **not** under GO:0051607 defense response to virus. The two rows are independent.
- GO:0051607 has no asserted descendant on this gene, so it is not TOO_GENERAL.
- GO:0050778 has no asserted descendant on this gene either (GO:0045087 is the process, not its
  positive regulation), so KEEP_AS_NON_CORE rather than TOO_GENERAL.
- **GO:0005615 extracellular space is OBSOLETE** (QuickGO, verified; `cache/go/terms.csv` in this
  checkout still lists it as live). There is therefore no live, more specific child of GO:0005576
  to prefer for a secreted cytokine, which is part of why all three GO:0005576 rows are accepted
  rather than refined.
- GO:0032003 interleukin-28 receptor binding exists, is not obsolete, is_a GO:0005126 cytokine
  receptor binding, and has no children. Definition: "Binding to an interleukin-28 receptor."
- GO:0032002 interleukin-28 receptor complex exists; its definition names the ligand explicitly:
  "It is composed of an alpha and a beta receptor subunit (in human IFNLR1/IL28Ralpha & IL10RB)
  and either Interleukin-28 (IFNL2 or IFNL3) or Interleukin-29 (IFNL1)."
- Interactor accessions verified against the EBI proteins API: Q8IU57 = human IFNLR1
  (INLR1_HUMAN, "Interferon lambda receptor 1"), Q08334 = human IL10RB (I10R2_HUMAN,
  "Interleukin-10 receptor subunit beta").

## Comparator check for the one NEW row (GO:0032003)

Run by term id so that a positive can come back. GO:0032003 has **26 annotations across all taxa
(the term has no children, so that is also the descendant-inclusive count) and exactly 1 in
human**. The human one is IFNL1 (Q8IU54) by IPI with UniProtKB:Q8IU57, PMID:12469119, assigned by
UniProt. Mouse Ifnl2 (Q4VK74) and mouse **Ifnl3** (Q8CGK6) both carry it by ISO from Q8IU54,
assigned by GO_Central. The remaining 23 are Ensembl Compara IEA projections (GO_REF:0000107) of
the human IFNL1 row onto IFNL1 orthologues in other vertebrates.

So the query returns positives; IFN-lambda ligands in exactly this role do carry the term; the
mouse IFNL3 orthologue carries it and human IFNL3 does not. The Ensembl projections reached only
IFNL1 orthologues because only IFNL1 ever had the seed row. This is a curation gap, not a
convention.

Participation test: the term is a binding term, and the entity doing the binding is this protein.
Parents (GO:0005126 -> GO:0005102 -> GO:0005515) say what kind of thing carries the term: a
ligand or other receptor-binding partner. No ancestor or descendant of GO:0032003 sits on IFNL3
in GOA (checked against all 14 rows; GO:0005125 is in the receptor-ligand-activity branch, not
the binding branch).

## The central curation gap

PMID:12469119 and PMID:12483210 assayed IL-28A, IL-28B (= IFNL3) and IL-29 side by side. UniProt
curators attached experimental rows from those two papers to **IFNL1 only**: GO:0032003 (IPI,
Q8IU57), GO:0032002 (IDA), GO:0051607 (IDA), GO:0005102 (IDA), GO:0005576 (IDA), GO:0045345
positive regulation of MHC class I biosynthetic process (IDA), GO:0046427 and GO:0045893 (IDA).
IFNL3 and IFNL2 got ISS, IBA and IEA. Everything this review proposes or upholds is really a
request to close that asymmetry for the one gene in front of it. Per the batch policy, where
human experimental evidence exists for a term GOA already carries under a non-experimental code,
it is cited on the existing row rather than duplicated as a NEW row; GO:0032003 is the only term
with human experimental support that is absent from GOA entirely.

Flagged but not acted on, because the full text of the two 2003 papers is not in the cache and
the MHC claim cannot be attributed to a specific ligand from the abstracts: UniProt's own
CC FUNCTION on Q8IZI9 says "Exerts an immunomodulatory effect by up-regulating MHC class I
antigen expression" with ECO:0000269 to both papers, which is the same claim IFNL1 carries as
GO:0045345 by IDA. That is raised as a question rather than proposed as a row, and the FUNCTION
sentence is instead used as support on the GO:0050778 row.

## Assessment of the Affinage record

Relevant and partly useful, but three verifiable defects and one framing problem; all recorded in
`references[].reference_review` for `file:human/IFNL3/IFNL3-deep-research-affinage.md`.

1. **Monocyte binding is stated backwards.** The narrative says IFN-lambda3 "binds its receptor
   directly on primary human B cells and CD8+ T cells but not on monocytes, neutrophils, NK
   cells, or resting CD4+ T cells". Its own cited paper (PMID:32353085) reports the opposite for
   monocytes in Results: "B cells, monocytes, pDCs, and mDCs all bound IFN-λ3". The paper
   separates binding (monocytes positive) from ISG induction (monocytes negative); the record
   collapses the two.
2. **Porcine experiments are presented as properties of the human protein.** "Across epithelial
   and immune targets it induces a canonical ISG signature (ISG15, OAS1, IFITM3, Mx1) and
   suppresses replication of diverse viruses including PRRSV, PRV, HBV, and coronaviruses
   [PMID:33115475, PMID:36122903, PMID:32070272]." PMID:33115475 is porcine IFN-lambda3 in porcine
   alveolar macrophages, PMID:36122903 is porcine IFN-lambda3 in PK-15 cells, and PMID:36448799
   (used for the TGEV mechanism) is porcine IPEC-J2. Only PMID:32070272 is a human system. The
   dated-findings table does say "porcine" for two of these; the narrative paragraph does not.
3. **GO:0060089 molecular transducer activity** in the mechanism profile is a receptor-side term
   ("a compound molecular function in which an effector function is controlled by one or more
   regulatory components"); IFN-lambda3 is the ligand, and the transducer is IFNLR1:IL10RB. The
   profile's other molecular activity, GO:0048018 receptor ligand activity, is correct but is a
   parent of GO:0005125, which GOA already carries.
4. **Framing:** the record's human-cell narrative omits epithelial cells, which are the canonical
   IFN-lambda target and the cells that bound IFN-lambda3 most strongly in the very paper it
   cites, and its 2014 genetics finding repeats the rs12979860/IL28B attribution without noting
   the IFNL4 reassignment (PMID:23291588).

What the record is cited for, honestly: its statement that the soluble IFN-lambda-R1 splice
variant acts as a decoy that dampens ISG induction, which is the one claim used from it, on the
GO:0038196 row beside the primary evidence.

## Open questions

- Should the GO:0032003 row be IPI from PMID:28329704 (wild-type yeast-display/SPR affinities) or
  from PMID:12469119 (the paper the IFNL1 row uses, whose full text is not in the cache)? This
  review uses PMID:28329704 because the wild-type measurement is readable in the cached full text.
- Should IFNL3 carry GO:0032002 interleukin-28 receptor complex, as mouse Ifnl3 does by ISO and
  the term definition suggests, when wild-type human IFN-lambda3 does not form a stable ternary
  complex by gel filtration? Policy question about transient ligand-receptor complexes.
- The two human ISS rows transfer from a **chicken** orthologue while the human protein's own
  direct antiviral data (PMID:19457860, PMID:28329704, PMID:32070272) are not curated. The rows
  are sound, but the direction of transfer is backwards.
- Is IFN-lambda3's antiviral action against HBV and HCV specifically on genome replication, or on
  other steps of the cycle? GO:0045071 is kept non-core partly because the human read-outs are
  secreted viral DNA and antigen, not a replication-step assay.

## Validation

`uv run ai-gene-review validate --verbose genes/human/IFNL3/IFNL3-ai-review.yaml` run without
`--terms` (the GO database host is blocked). Expected remaining warnings are recorded in the
review and in the hand-off: PANTHER unreachable, hence no phylo file.

## Independent review: findings applied (2026-12-22)

- GO:0032003 comparator check, item (4): the 26 QuickGO rows are 1 human IPI (Q8IU54), 2 mouse
  ISO (GO_Central), 1 rat ISO on Ifnl1 (UniProtKB:A0A0G2JWM7, RGD, GO_REF:0000121) and 22
  Ensembl Compara IEA, not 23 Compara rows. Re-queried in QuickGO and corrected; the row's
  conclusion is unchanged.
- The Affinage record's `reference_review.correctness` was MISCITED, which means the paper does
  not support the claim it is cited for. The one claim relied on here (the soluble-IFNLR1 decoy)
  is supported, and the filed defects are wrong statements elsewhere in the record, so this is
  now LOW_QUALITY, as the sibling ADAMTS8 review uses for the same kind of machine-generated
  record. DISPUTED was the alternative and was rejected: the claims are not contested in the
  literature, the record is simply unreliable.
- Affinage defect 2 (porcine narrative): `cause` OTHER -> SCOPE_OVER_REACH, which is the typed
  mechanism for a claim carried across a taxon boundary and is what the explanation already
  described. The citation count was also wrong: the asserted sentence cites three PMIDs
  (33115475, 36122903, 32070272), two of them porcine; PMID:36448799 (also porcine, IPEC-J2) is
  cited in the record's next sentence. Reworded.
- GO:0050778 KEEP_AS_NON_CORE reason: the MHC class I clause read as an ontology entailment.
  QuickGO (checked 2026-12-22) gives GO:0045345 positive regulation of MHC class I biosynthetic
  process 16 is_a/part_of ancestors, none of them GO:0050778 or GO:0002376, all under regulation
  of biosynthetic process; IFNL1 (Q8IU54) carries GO:0045345 by IDA from PMID:12483210. Reworded
  as a biological, not an ontological, claim, and the whole-block scope of the FUNCTION
  ECO:0000269 tags is now stated here too. The action is unchanged.
