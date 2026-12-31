# PRKRA (PACT / RAX), human, O75569 — curation notes

313-aa cytosolic protein, three dsRBDs (dsRBD1 34–101, dsRBD2 126–194, dsRBD3
240–308). dsRBD1/2 bind dsRNA; dsRBD3 does not bind RNA, mediates
homodimerization and Dicer-helicase binding, and carries the PKR-activation
function (modular structure: [source: PMID:11238927 "domain 3, consisting of 66 residues, was absolutely required for PKR activation in vitro and in vivo"]).
Paralog of TARBP2/TRBP; invertebrate counterparts Loquacious (fly) and RDE-4
(worm). No catalytic activity.

## Three functional axes

1. **Dicer cofactor / RISC-loading complex.** Alternative dsRBD subunit of the
   human RLC (Dicer–PACT–AGO2), in place of TRBP
   [source: PMID:16424907 "PACT is associated with an approximately 500 kDa complex that contains Dicer, hAgo2, and TRBP"]. Binds pre-miRNA/dsRNA via dsRBD1-2 and
   Dicer via dsRBD3. Modulates substrate choice and isomiR output; Dicer–PACT
   slows perfect pre-siRNA processing relative to Dicer–TRBP
   [source: PMID:23661684 "PACT in complex with Dicer inhibits the processing of pre-siRNA substrates when compared with Dicer and a Dicer-TRBP complex"].
   PACT depletion reduces mature miRNA and RNAi efficiency; not required for the
   cleavage chemistry itself [PMID:16424907]. siRNA production step:
   [source: PMID:17452327 "TRBP and PACT form a triple complex with Dicer and facilitate the production of small interfering RNA (siRNA) by Dicer"]. Ancestral,
   family-wide role (IBA seeds include TARBP2 and Drosophila Loqs members).

2. **PKR (EIF2AK2) regulation — activator vs suppressor.**
   - *Classical (stress activator).* Discovered as dsRNA-independent PKR
     activator [source: PMID:9687506 "PACT heterodimerized with PKR and activated it in vitro in the absence of dsRNA"]. Stress → Ser246 then Ser287
     phosphorylation in dsRBD3 [PMID:16982605], freeing PACT from TRBP and
     promoting PKR binding [source: PMID:21526770 "stress-induced PACT phosphorylation functions to free PACT from the inhibitory interaction with TRBP"].
   - *Revised (physiological suppressor), 2025.* PACT raises the dsRNA
     threshold for PKR activation by blocking PKR scanning along dsRNA
     [source: PMID:40199855 "PACT directly suppresses PKR activation by endogenous dsRNA ligands, such as inverted-repeat Alu RNAs, which robustly activate PKR in the absence of PACT"]; cooperates with ADAR1 (synthetic lethality rescued
     by PKR loss) [PMID:40185749]; PACT loss kills TNBC cells PKR-dependently
     [PMID:40803890]; Prkra-null mouse defects rescued by PKR loss
     [source: PMID:26414443 "Ablating PKR expression rescued the developmental and reproductive deficiencies in rax(-/-) mice"].
   - *Reconciliation.* [PMID:40903202] — low PACT / no dsRNA → activation; high
     PACT or dsRNA present → suppression. Review represents both: NEW
     GO:0004860 (inhibitor, physiological) + MODIFY to GO:0030295 (activator,
     stress/in-vitro).

3. **RIG-I / MDA5 coactivation.** Binds RIG-I CTD, stimulates its ATPase and IFN
   induction [source: PMID:21501829 "PACT physically binds to the C-terminal repression domain of RIG-I and potently stimulates RIG-I-induced type I interferon production"]; activates ATPase directly [PMID:23870315]. Coactivates MDA5 by
   promoting oligomerization [source: PMID:28760879 "promoted dsRNA-induced oligomerization of MDA5"]. Antagonised by Ebola VP35 and coronavirus N
   proteins. NEW GO:1900246 / GO:1900245; ATPase activator activity (GO:0001671)
   as MODIFY of the RIG-I protein-binding row.

## Localization
Cytosol / perinuclear (UniProt; HPA). Nucleus/nucleoplasm = minor pool, no known
function → KEEP_AS_NON_CORE. Membrane (HDA NK proteome, PMID:19946888) =
over-annotation (no TM/anchor). Cytoplasm rows → TOO_GENERAL (eukaryote policy).

## Protein binding (GO:0005515)
50 IPI rows, nearly all from HT interactome / host–virus screens. Removed under
protein-binding policy as uninformative (REMOVE), except the RIG-I row
(PMID:23870315) → MODIFY to ATPase activator activity (paper measures the
activity). Self-interaction rows: GO:0042802 → TOO_GENERAL (homodimerization
kept); GO:0042803 homodimerization → KEEP_AS_NON_CORE (structural).

## Disease
DYT-PRKRA / DYT16, early-onset dystonia-parkinsonism. Recessive P222L
[PMID:18243799]; variants strengthen PACT–PACT / PACT–PKR interaction and
dysregulate the ISR [PMID:26231208]. Dominant frameshift [PMID:31246344]. Not
encoded as GO annotations (disease, not function).

## Comparator checks for NEW rows (QuickGO, human, verified 2026-12)
- GO:0004860 protein kinase inhibitor activity: carried by DNAJC3, DUS2, NCK1,
  NPM1, PRKRIP1 (same role — cellular PKR inhibitors). ✓
- GO:1900246 positive regulation of RIG-I signaling: carried by DHX58 (LGP2). ✓
- GO:1900245 positive regulation of MDA-5 signaling: carried by DHX58, DDX60. ✓

## Phylogeny (PRKRA-phylo.yaml, PANTHER 19.0)
PTHR46205:SF2; IBA node PTN005287422 (Eumetazoa). PRKRA is itself a seed and sits
inside the seed clade for every IBA row; nearest seed is the paralog TARBP2
(Q15633). No PAINT losses on the lineage. All IBA rows ACCEPT (or
KEEP_AS_NON_CORE / TOO_GENERAL for the generic location rows) — no IBA overruled,
so no tree-evidence citation required.

## Provider research
`PRKRA-deep-research-claude-code.md` (claude-code; falcon/perplexity providers
unavailable in this environment — no API keys). Treated as leads; every claim
used here was re-verified against the primary paper. Lee 2006 (PMID:16424907)
full text read at PMC (local cache abstract-only) for the Dicer-stability datum,
quoted via `supporting_text_fulltext`.
