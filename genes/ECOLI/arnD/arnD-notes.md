# arnD (P76472, b2256, pmrJ, yfbH) notes

## 2026-12-09 review session

Deep research: `just deep-research` with the perplexity provider failed in this
session (no provider key; client not resolvable offline), so no provider file
exists. The review rests on the cached papers (PMID:15695810 abstract only;
PMID:17928292 full text; PMID:15322361 and PMID:12139617 abstracts) and the
UniProt record.

### Function
- The arn (pmrHFIJKLM) operon builds undecaprenyl phosphate-alpha-L-Ara4N, the
  donor that ArnT uses to add 4-amino-4-deoxy-L-arabinose (L-Ara4N) to lipid A,
  which confers polymyxin resistance.
- Pathway order: ArnA (C-terminal domain) oxidatively decarboxylates
  UDP-GlcA; ArnB transaminates; ArnA (N-terminal domain) N-formylates UDP-L-Ara4N;
  ArnC transfers the formylated sugar to undecaprenyl phosphate; ArnD deformylates
  it [source: PMID:17928292 "ArnC next transfers the N-formylated L-Ara4N moiety to undecaprenyl phosphate, the product of which is rapidly deformylated by ArnD (Fig. 2A) (28)"].
- The formyl intermediate and the need for a deformylase were established in
  PMID:15695810: "only the formylated sugar nucleotide is converted in vitro to an undecaprenyl phosphate-linked form by the enzyme ArnC" and "Because the L-Ara4N unit attached to lipid A is not derivatized with a formyl group, we postulate the existence of a deformylase, acting later in the pathway." [PMID:15695810]
- UniProt names the protein "Probable ... deformylase ArnD" and its FUNCTION line
  is marked (Probable), but the CATALYTIC ACTIVITY line (RHEA:27734, EC 3.5.1.n3)
  carries ECO:0000269 PubMed:15695810 as well as the HAMAP rule MF_01870. The
  enzyme has a NodB (polysaccharide deacetylase family, CE4) domain, the same fold
  as deacetylases of N-acetyl sugars; deformylation of an N-formyl sugar is the
  chemically equivalent amide hydrolysis.
- An arnD deletion mutant loses polymyxin resistance [source: PMID:17928292 "An arnD deletion mutant (Fig. 2, A and B) of MST100, previously shown to regain polymyxin sensitivity, was utilized as another control."].
- The arn operon (yfbE operon) is induced by external Fe(III) through BasS-BasR
  [source: PMID:15322361 "the hypothetical yfbE operon that appears to be implicated in the modification of lipopolysaccharides is regulated at the level of transcription in response to external iron"].

### GO term gap (RHEA:27734)
Searched go-ontology master `src/ontology/go-edit.obo` (copy of origin/master
1fa35227b, 2026-12-08) with a stanza-aware awk search (`stanza_grep.sh REGEX FILE`,
case-insensitive, prints id/name of matching [Term] stanzas; obo-grep.pl is not
installed here):

| query | hits |
|---|---|
| `RHEA:27734` | none |
| `EC:3\.5\.1\.n3` | none |
| `formamido.*deformylase\|deformylase.*formamido\|undecaprenyl.*deformyl` | none |
| `deformylase` | 9 terms (peptide, formylmethionine, formyltetrahydrofolate, N-formylglutamate, formylaspartate, N-substituted formamide deformylases, etc.); none on an undecaprenyl-linked sugar |
| `aminoarabinose\|4-amino-4-deoxy` | the Ara4N pathway BP terms and the ArnA/ArnB/ArnT activities, no deformylase |
| positive control `RHEA:27722` (ArnC reaction, preceding step) | GO:0099621 undecaprenyl-phosphate 4-deoxy-4-formamido-L-arabinose transferase activity |

Conclusion: every other enzyme step of the Ara4N pathway has a GO MF term
(GO:0099619 formyltransferase, GO:0099620 transaminase, GO:0099621 ArnC transferase,
GO:0103015 ArnT), but the ArnD step does not. GO:0033966 N-substituted formamide
deformylase (EC 3.5.1.91) is a different reaction (N-benzylformamide-type
substrates, product formate + amine), not a parent that names this substrate.

Proposed: "undecaprenyl phosphate-4-deoxy-4-formamido-L-arabinose deformylase
activity", parent GO:0016811.

### Annotation decisions
- GO:0016811 (IEA, HAMAP MF_01870/IPR023557): rule carries RHEA:27734, so MODIFY to NTR.
- GO:0016810 (IEA, NodB domain IPR002509): the domain mapping supports only the
  C-N hydrolase class; KEEP_AS_NON_CORE (the specific activity is captured by the
  NTR via the GO:0016811 row).
- GO:0036108 Ara4N-undecaprenyl phosphate biosynthetic process (IEA): ACCEPT, the
  step ArnD catalyses. GO:1901760 beta-L-Ara4N-lipid A biosynthetic process (TAS):
  ACCEPT, the pathway end product.
- LPS biosynthesis, lipid A biosynthesis/metabolism: KEEP_AS_NON_CORE. In the GO
  graph (go.db snapshot) neither GO:0036108 nor GO:1901760 is a descendant of
  GO:0009103, GO:0009245 or GO:0046493, so TOO_GENERAL does not apply.
- GO:0005975 carbohydrate metabolic process (IEA, NodB/IPR011330): the substrate
  is a lipid-linked amino sugar; GO places these pathways under carbohydrate
  derivative and glycolipid metabolism, not carbohydrate metabolic process.
  The kept GO:0009103 row is under it, however, so the action is TOO_GENERAL (revised 2026-12-31).
- response to iron(III) ion (IEP, IGI): first draft KEEP_AS_NON_CORE, revised to
  MARK_AS_OVER_ANNOTATED (see revision below). Response to antibiotic (IMP):
  KEEP_AS_NON_CORE (resistance phenotype downstream of the lipid A modification).

## 2026-12-09 revision after PR 8020 review

- Compared with the merged arnE and arnF reviews (same operon, same rows):
  - GO:0010041 response to iron(III) ion, IEP (PMID:15322361) and IGI
    (PMID:12139617, P30843): changed from KEEP_AS_NON_CORE to
    MARK_AS_OVER_ANNOTATED to align with arnE/arnF. The reason already argued that
    the response is regulatory context and not ArnD's activity, so the action now
    matches it.
  - GO:0009103 LPS biosynthesis, GO:0009245 lipid A biosynthesis and GO:0046493
    lipid A metabolic process: deliberately kept as KEEP_AS_NON_CORE, unlike the
    ACCEPT in arnE/arnF. ArnD supplies the L-Ara4N donor and is not needed to make
    lipid A or LPS. Its core processes are GO:0036108 (donor synthesis) and
    GO:1901760 (Ara4N-lipid A), and neither is a descendant of these three terms
    in go.db. Each reason now says so.
  - GO:0046677 response to antibiotic: KEEP_AS_NON_CORE kept; reason reworded so it
    no longer argues against the term.
- The proposal's justification now carries the caveat that the ArnD activity has
  not been assayed with purified enzyme (UniProt "Probable"; PMID:15695810
  postulated the deformylase).

## 2026-12-31 audit of rejected rows

GO:0005975 carbohydrate metabolic process (IEA): over-annotated -> TOO_GENERAL. The Ara4N pathway
terms are not under carbohydrate metabolic process, as noted above, but GO:0009103 lipopolysaccharide
biosynthetic process is (through polysaccharide biosynthesis), and this review keeps GO:0009103.
