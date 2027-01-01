# pdhD (MG271, P47513) review notes

Mycoplasma genitalium G37 dihydrolipoyl dehydrogenase, the E3 component of the
pyruvate dehydrogenase complex (PDHc). Karr et al. 2012 call it LpdA. Part of the
whole-cell-model (WCM) mismatch pilot.

## Literature search (2026-12-02, PubMed MCP; no deep-research provider available)

No deep-research provider file exists for this gene; this section is the documented
literature search.

| Query | Hits | Relevant |
|---|---|---|
| `Mycoplasma lipoamide dehydrogenase` | 24 | PMID:14597175 (M. hyopneumoniae PDH genes); others are veterinary antigen papers |
| `Mycoplasma pneumoniae pyruvate dehydrogenase PdhD` | 2 | PMID:14597175 |
| `Mycoplasma pneumoniae pyruvate dehydrogenase plasminogen` | 4 | PMID:25978044, PMID:23197176, PMID:26667841, PMID:27616280 |
| `Mycoplasma pyruvate dehydrogenase complex activity purified` | 3 | PMID:33794298 (M. synoviae E1), PMID:14597175, PMID:25978044 |
| `Mycoplasma pneumoniae proteome organization complexes tandem affinity` | 2 | PMID:19965468 (Kuhner 2009 TAP-MS; abstract only, no PdhD detail quotable) |
| `Mycoplasma gallisepticum lipoamide dehydrogenase PdhD` | 0 | - |
| `Mycoplasma genitalium NADH oxidase` | 2 | PMID:8844861 (M. capricolum PDH/nox locus), PMID:9439886 (Pollack review) |

Result: there is **no biochemical study of M. genitalium PdhD**. The function rests on
family membership, conserved catalytic residues, the PDH gene cluster, the PAINT IBA,
and work on M. pneumoniae and other mollicute orthologs. Experimental data on the
gene itself are limited to transposon disruption phenotypes (Glass 2006, via Karr
2012).

## Evidence

- UniProt: class-I pyridine nucleotide-disulfide oxidoreductase; InterPro IPR006258
  Lipoamide_DH; redox-active disulfide Cys40-Cys45 and His437 proton acceptor (by
  similarity); catalytic activity RHEA:15045. PE 3 (inferred from homology).
- Proteome context (pdhD-bioinformatics/RESULTS.md): PdhD is the **only** E3 and the
  only class-I PNDR in the genome; the only lipoyl-dependent complex components are
  PdhA/PdhB (E1), PdhC (E2) and LplA. There is no 2-oxoglutarate dehydrogenase,
  BCKDH or glycine-cleavage system. pdhD is in a contiguous lplA-pdhD-pdhC-pdhB-pdhA-nox
  block (MG270-MG275).
- Mollicutes lack the TCA cycle [source: PMID:9439886 "Mollicutes have no cytochromes or the TCA cycle except for malate dehydrogenase activity."].
- Ortholog in M. pneumoniae (MPN390): [source: PMID:25978044 "The components are encoded by the genes pdhA (mpn393), pdhB (mpn392), pdhC (mpn391) and pdhD (mpn390)"];
  PDHD found among cytosolic and membrane-associated proteins but not surface-exposed
  [source: PMID:25978044 "In contrast to PDHA-C, PDHD does not appear to be surface-located."].
  The recombinant protein bound plasminogen in vitro, but this was not confirmed on
  whole cells; no moonlighting annotation is warranted for MG271.
- PDH activity exists in mollicutes: M. hyopneumoniae [source: PMID:14597175 "Since previous studies have shown pyruvate dehydrogenase activity in M. hyopneumoniae"].
- PAINT: all three IBA rows come from PTN000530299 (family root, LUCA). pdhD is in
  SF160 with E. coli Lpd (nearest seed, 32% identity), inside the seed clade, no PAINT
  loss on the path (`just paint-losses MYCGE pdhD`: none).

## Whole-cell model (Karr 2012, PMID:22817898)

What the model claims:
- LpdA is "part of the pyruvate dehydrogenase complex" and catalyses its NAD-reduction
  step. This matches the reviewed annotation.
- Experimental input: the lpdA (MG271) transposon strain is viable (Glass 2006 called it
  non-essential), but no growth was detected by the colorimetric assay and an
  alternative method gave a doubling time "40% lower than the wild type" (I read this
  as a strongly impaired growth rate). This is a necessity/fitness phenotype on the gene:
  it is consistent with PdhD performing a growth-relevant step, but it does not show the
  activity.
- The model initially predicted lpdA to be essential (as the sole E3). To reconcile the
  viable strain, the authors hypothesised that Nox (MG275) catalyses the E3 reaction by
  substrate promiscuity, with a fitted kcat ~50 s-1. Evidence offered: Nox is the
  genome's closest LpdA homolog (25% identity, 61% coverage), Nox "has been shown to
  oxidize NAD" (Schmidt 1986, on another organism's NADH oxidase; the phrase itself
  is an error, an NADH oxidase oxidises NADH), and nox is in the PDH operon and
  co-expressed with pdhA. No assay was done.

Assessment:
- The model's assignment of LpdA as the PDHc E3 agrees with this review.
- The Nox-substitution hypothesis is a computational inference (model fit), not
  evidence. It concerns Nox, not PdhD, and does not change any PdhD row. It is recorded
  in suggested_questions / suggested_experiments here and in the nox review.
- Caveat on the phenotype: transposon insertions in a polycistronic cluster can be
  polar on neighbouring genes (PMID:31262838 is cached on polar transposon effects;
  not checked for this locus). The lpdA strain's slow growth might therefore partly
  reflect reduced expression of other PDH genes, or the insertion might leave a
  partially functional product. Strand and transcript structure of MG270-MG275 were
  not examined here. Not resolved.
- Alternatives to Nox substitution not considered by Karr: (a) residual PDH-independent
  acetyl-CoA/acetyl-phosphate supply; (b) a Nox reaction using O2 rather than NAD+ as
  electron acceptor for the dihydrolipoyl dithiol (a dihydrolipoamide oxidase), which
  would regenerate the lipoyl arm without producing NADH; (c) slow non-enzymatic
  reoxidation of the lipoyl arm. None tested.

## Decisions

- GO:0004148 (IBA, IEA): ACCEPT. Core function.
- GO:0050660 FAD binding (IBA, IEA): KEEP_AS_NON_CORE (cofactor binding).
- GO:0016668 (IEA, class-I active-site signature): ACCEPT; correct parent of
  GO:0004148, as specific as the row's evidence allows.
- GO:0016491 (IEA): TOO_GENERAL (GO:0004148 asserted).
- GO:0005737 cytoplasm (IEA): ACCEPT (prokaryote; cytoplasm informative).
- GO:0006103 2-oxoglutarate metabolic process (IBA): REMOVE. The organism has no
  OGDH complex or TCA cycle, so the E3's housekeeping OGDH role cannot be inherited
  here. The PAINT node is sound for housekeeping E3s; the failure is pathway absence
  in the recipient. The PTHR22912 family review rates this node SOUND and does not
  yet carry a member exception for MG271; that edit is outside this PR's scope and
  is flagged for follow-up.
- NEW GO:0045254 pyruvate dehydrogenase complex (IC) and NEW GO:0006086 pyruvate
  decarboxylation to acetyl-CoA (IC): PdhD is the sole E3 and PDH is the only
  lipoyl-dependent complex the cell encodes; E3 performs the lipoyl-reoxidation step
  of the complex (participation test passes: it catalyses a step). The two lines are
  family/catalytic-residue evidence and genome context. Comparator check (QuickGO by
  term id, 2026-12-02): human DLD (P09622) carries GO:0045254 (IDA, IPI) and GO:0006086
  (IDA, IC); E. coli LpdA (P0A9P0) carries GO:0045254 (NAS) but not GO:0006086; in
  B. subtilis 168 only pdhA and acoA carry GO:0006086 (IBA) and only acoA carries
  GO:0045254, so its PdhD (E3) carries neither. Positive control: the same query shape
  returns E. coli aceF/aceE/lpdA for GO:0045254. So E3s can and do carry both terms
  (DLD by IDA); the absence on bacterial E3s is sparse curation, not a convention
  against E3 participation. E3 does part of the work (reoxidises the lipoyl arm,
  producing the NADH of the overall reaction), so the participation test passes.
