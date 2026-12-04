# MTF1 (human, Q14872) — curation notes

Reviewed for the [Cuproptosis project](../../../projects/CUPROPTOSIS.md) tier-1 queue
(issue 3967), where MTF1 is listed as the "metal-responsive TF; protective regulator".
MTF1 was the last gene on that issue's remaining list without a gene folder.

No provider deep-research file could be generated in this environment (no Perplexity /
OpenAI / Asta / FutureHouse credentials are configured), so this file is my own
literature pass. It is **not** a `-deep-research-<provider>.md` file and must not be
renamed to one.

## What the protein is

- 753 aa, six C2H2 zinc fingers (UniProt `ZN_FING 140..164`, `170..194`, `200..224`,
  `229..253`, `259..283`, `289..313`), an NLS just N-terminal to finger 1
  (`MOTIF 133..138`), and a long, largely disordered C-terminal half carrying the
  acidic, proline-rich and serine/threonine-rich activation domains.
- PANTHER places it in `PTHR46179` (Zinc finger transcriptional regulators),
  subfamily `PTHR46179:SF25`. InterPro signatures are generic C2H2
  (`IPR013087`, Pfam `PF00096` ×6) — i.e. the family signature says "zinc finger
  transcription factor" and nothing about metal sensing.
- Cloned from human liver cDNA in 1994: [PMID:8065932 "Human MTF-1 is a protein of 753
  amino acids with 93% amino acid sequence identity to mouse MTF-1"], with "an extension
  of 78 amino acids at the C-terminus without counterpart in the mouse"; mapped to
  1p32-34. The same paper shows human MTF-1 "strongly bind[s] to a consensus MRE of
  metallothionein promoters" and that "human MTF-1 is more effective than the mouse
  MTF-1 clone in mediating zinc-induced transcription".

## Core activity: zinc-sensing MRE-binding transcriptional activator

- The DNA target is the metal response element, "metal-responsive elements of consensus
  TGCRCNC in the target gene promoters" [PMID:11306562]. MREs occur in multiple copies
  in metallothionein promoters and work as metal-inducible enhancers [PMID:3208749].
- The MRE-binding activity is **zinc-dependent and zinc-specific**: in whole-cell
  extracts from human (HeLa) and mouse (Hepa) cells, zinc gave a "6-15-fold increase
  within 1 h" while cadmium did not, and "Recombinant mouse and human MTF-1 were also
  dependent on exogenous zinc for DNA binding activity"; of zinc, cadmium, nickel,
  silver, copper and cobalt, "only zinc facilitated activation of the DNA binding
  activity of recombinant MTF-1" [PMID:9507026]. Cadmium instead "interacts with the
  zinc fingers of MTF-1 and forms an inactive complex".
- The zinc-sensing device is the finger array itself, specifically the non-canonical
  inter-finger linkers: "Replacing the RGEYT linker between zinc fingers 1 and 2 with
  TGEKP abolished the zinc-sensing function of MTF-1, resulting in constitutive DNA
  binding, nuclear translocation, and transcriptional activation of the MT-I gene"
  [PMID:16847313]. Those linkers are "completely conserved among all known vertebrate
  MTF-1 orthologs", so the mouse result transfers to human.
- Transplanted into *S. cerevisiae*, mouse MTF-1 still works as a zinc sensor —
  "Zinc was an effective inducer of reporter gene expression" — but not as a cadmium or
  peroxide sensor, and a Gal4-DBD fusion that binds DNA constitutively loses zinc
  inducibility, which "suggests that zinc activation of the DNA-binding activity of MTF-1
  is the rate limiting step in its metalloregulatory function in yeast" [PMID:12136095].
- Activation is mechanistically coactivator recruitment: zinc triggers "the rapid
  formation of a multiprotein complex containing MTF-1, the histone acetyltransferase
  p300/CBP, and the transcription factor Sp1", and the acidic domain "is required for
  recruitment of p300 but not Sp1 as well as for zinc-dependent activation of MT-I gene
  transcription" [PMID:18458062]. This is the mouse experiment behind the human
  `GO:0035035` histone acetyltransferase binding row (Ensembl projection of mouse IPI
  PMID:18605988).

## Localisation: a regulated nuclear/cytoplasmic partition

- Resting MTF-1 is mostly cytoplasmic and inactive — "in untreated cells, about 83% of
  MTF-1 is found in the cytosolic extracts and is not activated to bind to DNA" — and
  "within 30 min of zinc treatment (100 microM), MTF-1 is detected only in nuclear
  extracts and is activated to bind to DNA", with no change in total MTF-1 content
  [PMID:10734081].
- Human MTF-1 carries both an NLS and "a leucine-rich, nuclear export signal"; export is
  leptomycin-B sensitive (CRM1), and nuclear accumulation is induced not only by zinc and
  cadmium but by "heat shock, hydrogen peroxide, low extracellular pH (pH 6.0), inhibition
  of protein synthesis by cycloheximide, and serum". Crucially, "heavy metals alone (and
  not the other stress conditions) induce a significant transcriptional response via
  metal-responsive element promoter sequences, implying that nuclear import of MTF-1 is
  necessary but not sufficient for transcriptional activation" [PMID:11306562].
- So nuclear vs cytoplasmic partitioning is *the* regulated step for this protein. That is
  why I kept the `GO:0005634` nucleus rows as core (rather than demanding nucleoplasm) and
  the `GO:0005737` cytoplasm rows as non-core rather than accepting them: under
  `projects/CYTOPLASM.md` a propagated cytoplasm row can never be MODIFYed to cytosol, and
  neither the ISS (from mouse Q07243) nor the IEA row resolves the compartment.

## Human-specific: homodimerisation and the copper response

- A C-terminal cysteine cluster `632CQCQCAC638` "mediates homodimerization of human
  MTF-1, and ... dimer formation in vivo is important for basal and especially
  metal-induced transcriptional activity"; the dimerisation mutant still translocates and
  still binds DNA, so dimerisation is a separate requirement for activity
  [PMID:22057392]. GOA has no `GO:0042802` row for MTF1 — proposed as NEW.
- Copper acts on this cluster: copper "on its own activates MTF-1 only weakly in the cell
  lines tested, stabilizes the dimer by inducing intermolecular disulfide bond formation
  and synergizes with zinc to boost MTF-1 dependent transcription" [PMID:22057392]. The
  intro of the same paper frames MTF-1 as a factor that "activates transcription in
  response to heavy metals such as Zn(II), Cd(II) and Cu(I)".
- In human castration-resistant prostate cancer cells, MTF1 "undergoes EP300-dependent
  lactylation of lysine 218, promoting copper-induced nuclear translocation", and
  "Nuclear MTF1 activates metallothioneins (MT1E, MT1F, and MT1M) that sequester cytosolic
  copper and restrict mitochondrial copper accumulation" [PMID:42579622].
- Hence a NEW `GO:0071280` cellular response to copper ion row. Note that this is *not*
  the same claim as cadmium sensing: the cadmium literature is genuinely split (cadmium
  induces MT via MTF-1 in cells, but does not activate MTF-1 DNA binding in vitro
  [PMID:9507026] and does not work in the yeast transplant [PMID:12136095]), so I left
  that under the general `GO:0010038` response to metal ion row rather than proposing a
  cadmium child.

## Target genes beyond metallothionein

- MT-I/MT-II are the canonical targets; the mouse knockout "fail[s] to transcribe
  metallothionein I and II genes" and also shows "diminished transcripts of the gene which
  encodes the heavy-chain subunit of the gamma-glutamylcysteine synthetase"
  [PMID:9582278].
- The dedicated target-gene hunt found only a handful of further candidates
  (alpha-fetoprotein, C/EBPalpha, tear lipocalin) and explicitly walked back
  gamma-GCS(hc): "Some new candidate target genes emerged, including those encoding
  alpha-fetoprotein, the liver-enriched transcription factor C/EBPalpha and tear
  lipocalin/von Ebner's gland protein" [PMID:11266553]. It also notes that superoxide
  dismutases, thioredoxin and heat-shock genes "do not appear to be affected by loss of
  MTF-1". I therefore did not propose any target-specific process terms.
- `ZnT1`/`SLC30A1` is an MTF-1 target whose zinc induction is p300-independent, unlike
  MT-I: p300 knockdown "significantly decreased zinc-dependent metallothionein I (MT-I)
  gene transcription without altering induction of zinc transporter 1 (ZnT1)"
  [PMID:18458062].
- Reactome models the active species as `MTF1 dimer:12Zn2+` binding target genes
  (`Reactome:R-HSA-5660479`, the cached `MTF1 dimer:12Zn2+ binds SNCB gene` event), which
  is consistent with both the six-finger stoichiometry and the homodimer above.

## Cuproptosis relevance (why this gene is in the project)

MTF1 is a *protective* regulator: it does not execute cuproptosis, it raises the threshold
by inducing metallothioneins that buffer cytosolic copper.

- Human CRPC: "Disrupting MTF1 collapses this buffering system, enabling endogenous copper
  to trigger cuproptosis and suppress CRPC growth" [PMID:42579622].
- Human gastric cancer: "we identified that metal-regulatory transcription factor 1 (MTF1)
  was the key gene blocking the sensitivity of ferroptosis and cuproptosis enhanced by the
  combination treatment with FINO2 and ES-Cu in vitro and in vivo" [PMID:41420103].
- Human glioblastoma: YY1 "prevents cuproptosis by regulating the expression of aldehyde
  dehydrogenase 1 family member A3 ( ALDH1A3) and metallothionein ( MT) genes through its
  interactions with specificity protein 1 (Sp1) and metal regulatory transcription factor 1
  (MTF1), respectively" [PMID:43002217].
- The defining CRISPR screens (PMID:35298263) are the usual citation for MTF1 loss
  sensitising cells to copper ionophores, but our cached record for that paper is
  abstract-only and the abstract does not name MTF1, so I did not quote it for this claim.

## Comparator checks run before proposing anything new

Both run against QuickGO, with the query shape verified to return a positive before any
absence was trusted (per `CLAUDE.md`; the negative is the fragile result).

1. **`GO:0008270` zinc ion binding — NOT proposed.** MTF1 has six C2H2 fingers, so zinc
   binding is certain, but GO systematically does not annotate it on C2H2 transcription
   factors: SP1 (P08047), ZNF143 (P52747), GLI3 (P10071), KLF9 (Q13886), ZFX (P17010),
   ZBTB1 (Q9Y2K1) and mouse Mtf1 (Q07243) all return **0** hits for `GO:0008270`, while the
   identical query returns 2 hits (IEA + IDA PMID:3151020) for carbonic anhydrase 2
   (P00918). That is a convention about structural zinc in the DNA-binding fold, not a
   twenty-year oversight. The InterPro API confirms `IPR013087` (Zinc finger C2H2-type
   domain) carries no GO terms at all, so no InterPro2GO mapping would supply it either.
2. **`GO:0106219` zinc ion sensor activity — proposed.** Definition: "Binding to and
   responding, e.g. by conformational change, to changes in the cellular level of zinc."
   256 annotations exist; the experimental holders are *S. pombe* `SPBC14F5.13c`/Loz1
   (IDA, PMID:31239353), human SLC39A4/ZIP4 (IMP, PMID:32348750) and *Drosophila* pHCl-2
   (IDA, PMID:32269334). Loz1 is a zinc-responsive transcription factor — the same role as
   MTF1 — so the convention permits a zinc-sensing TF to carry this term, and MTF1's
   absence is a gap rather than a rule.
3. **`GO:7770152` negative regulation of cuproptosis — proposed, with a caveat recorded in
   the row.** `GO:0160119` cuproptosis and both of its regulation children
   (`GO:7770152`, `GO:7770153`) have **zero** annotations in GOA as of 2026-12-04. So the
   absence here carries no information about convention: the whole branch is new and
   unannotated. The term is a regulation term, which is exactly the right shape for a
   transcription factor acting through target genes.

## Things I did not do, and why

- **No `GO:0006882` intracellular zinc ion homeostasis row.** MTF1 regulates the
  expression of zinc-handling proteins; it does not itself buffer or move zinc. Mouse Mtf1
  carries no homeostasis term either. The participation test in `CLAUDE.md` says the term
  belongs to the metallothioneins and transporters that do the work.
- **No `GO:0006979` response to oxidative stress or `GO:0046686` response to cadmium ion
  row**, although mouse Mtf1 has both by IMP from the knockout (PMID:9582278). For human
  the direct evidence is weaker and partly contrary: H2O2 drives nuclear import but no MRE
  transcriptional response [PMID:11306562], and the yeast transplant is peroxide-blind
  [PMID:12136095]. These are better left to an ISO/ISS row a curator can make deliberately.
- **No phylo extract.** `just phylo` was not run because every IBA row here is kept; the
  tree-evidence requirement in `CLAUDE.md` attaches to `REMOVE` /
  `MARK_AS_OVER_ANNOTATED` verdicts on IBA rows, and there are none.
- **No wrong-reference claim against the two ProtInc TAS rows citing PMID:3208749**, even
  though that 1988 paper predates the 1994 cloning of human MTF1. The band-shift and
  transient assays in it were done in HeLa cells, i.e. on the human factor, so the TAS
  rows are defensible; this is a case where the abstract removes rather than supports the
  accusation.
- **The three `GO:0045944`/`GO:0000978`/`GO:0001228` IDA rows citing PMID:9582278** are a
  mouse knockout paper annotated as IDA on the human protein. The *claims* are correct for
  human MTF1 and `CLAUDE.md` forbids second-guessing a curator's full-text reading, so they
  are accepted; the species mismatch in the evidence code is recorded as a `SUSPECTED`
  `WRONG_EVIDENCE_CODE` source defect with `requested_change: CHECK`, not as a removal.

## Open questions

- Does the MTF1-driven metallothionein pool set the cuproptosis threshold in normal human
  cells, or only in the tumour contexts where it has been measured? All three human
  cuproptosis papers above use cancer lines or xenografts.
- Is K218 lactylation [PMID:42579622] a general copper-response switch or a
  CRPC/AR-specific one? If general, the copper arm of MTF1 regulation is post-translational
  and distinct from the zinc arm (which is the finger/linker sensor).
- Does human MTF1 sense copper directly through the `632CQCQCAC638` cluster, or only
  through zinc displaced from other proteins? The disulfide-stabilised dimer
  [PMID:22057392] is suggestive but was not resolved to direct Cu(I) binding.

## A note on GO:7770152

`negative regulation of cuproptosis` is newer than most GO mirrors. QuickGO serves it as a
live biological-process term (`isObsolete: false`) with the definition "Any process that
stops, prevents or reduces the frequency, rate or extent of cuproptosis" and a PMID xref,
and its sibling `GO:7770153` positive regulation of cuproptosis alongside it. It is **not**
in this repository's GO sqlite snapshot, not in OLS, and the `api.geneontology.org` term
endpoint 404s for it. The id and label used in the review were therefore verified against
QuickGO only; the new-style `GO:77xxxxx` id range is itself well represented in the local
snapshot, so the gap is release lag rather than a bad id. Validation does not reject it
(existing-annotation term ids are not hard-validated), but it is worth re-checking when the
snapshot next refreshes.
