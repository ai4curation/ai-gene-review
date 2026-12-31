# FXYD1 (phospholemman, O00168) — review notes

## Sources used

- `FXYD1-uniprot.txt` (O00168), `FXYD1-goa.tsv` (40 rows: ISS 19, IEA 13, TAS 3, NAS 3, IBA 2;
  QuickGO confirms no experimental row for the human protein).
- `FXYD1-deep-research-affinage.md` (treated as unchecked leads; every PMID below was re-read).
- Europe PMC abstracts (cached), QuickGO annotations of the orthologs behind the ISS rows
  (mouse Q9Z239, rat O08589, dog P56513, bovine Q3SZX0, pig I3LMB3), OLS/QuickGO for term ids.
- Consensus / Europe PMC searches for human-protein biochemistry, structures and human tissue work.

## Summary of core function

Single-pass type I membrane protein of the FXYD family; regulatory (gamma-like) subunit of the
Na,K-ATPase (NKA) alpha/beta complex in heart, skeletal muscle and brain. Unphosphorylated FXYD1
modulates (mostly inhibits) pump kinetics; PKA (Ser68) / PKC (Ser63, Ser68) phosphorylation of the
cytoplasmic tail relieves this. It also stabilises the alpha-beta complex via phosphatidylserine
interactions. The "channel" literature of the 1990s (Cl-/taurine currents in oocytes, bilayers) is
not the accepted function. FXYD1 is a regulator, not a transporter and not a channel regulator.

## Human experimental evidence (curation gap — this is substantial)

There is a body of direct biochemistry on the **human** protein, mostly from the Karlish lab
(human FXYD1 expressed in E. coli, purified, reconstituted with human alpha1beta1 / alpha2beta1
NKA expressed in Pichia), plus a 2026 cryo-EM structure of the human alpha1beta1FXYD1 complex.
None of it is in GOA.

### CC

- **GO:0005890 sodium:potassium-exchanging ATPase complex** — IDA.
  - [source: PMID:42669691 "Here we report cryo-EM structures under active ATPase turn-over conditions of the ubiquitously expressed human α1β1FXYD1 and neuron-specific α3β1FXYD1 isoform complexes"]
  - [source: PMID:21449573 "It has been confirmed that FXYD1 spontaneously associates in vitro with the α(1)/His(10)-β(1) complex and stabilizes it in an active mode."]
  - [source: PMID:18052210 "Human FXYD1 spontaneously associates in vitro with either alpha1beta1 or alpha2beta1, to form alpha1beta1/FXYD1 and alpha2beta1/FXYD1 complexes."]
  - The existing NAS row on PMID:21228272 is itself experimental on human proteins
    [source: PMID:21228272 "These FXYD proteins associate spontaneously in vitro with detergent-soluble purified recombinant human Na,K-ATPase (α1β1) to form α1β1FXYD complexes."] — upgrade NAS → IDA.
- **GO:0005886 plasma membrane** — weak human-cell evidence only; human sperm localisation is
  odd and antibody-based [source: PMID:43120538 "Finally, unlike in mice, FXYD1 in human sperm was localized to centrioles."]
  — not recommended for annotation without corroboration.

### MF

- **GO:0044325 transmembrane transporter binding** (with ATP1A1 P05023 / ATP1A2 P50993 / ATP1A3
  P13637) — IPI/IDA, same papers as above (PMID:21449573, PMID:18052210, PMID:42669691).
  Currently ISS from pig only.
- **GO:0141108 transporter regulator activity** (proposed replacement for the
  `GO:0017080 sodium channel regulator activity` rows) — IDA on purified human proteins:
  - [source: PMID:26429909 "Compared with control α1β1, FXYD1 reduces Vmax and turnover rate and raises K0.5Na."]
  - [source: PMID:26429909 "The phosphomimetic mutants reverse these effects and reduce K0.5Na below control K0.5Na."]
  - [source: PMID:21449573 "FXYD1 induces an ∼30% increase of the Na(+)-binding affinity in both the E(1) and P-E(2) conformations"]
  - [source: PMID:33231612 "We studied the regulation of the ubiquitous human α1β1 pump isoform by five human FXYD proteins normally located in muscle, kidney, and neurons."] (oocyte expression; FXYD1 alters apparent Na+ affinity and pump surface expression).
  - Direction is context-dependent (detergent/lipid charge, phosphorylation), so the
    non-directional regulator term is safer than GO:0141110 transporter inhibitor activity
    [source: PMID:24105627 "It has been shown that the fraction of negatively charged lipid in the bilayer crucially affects the regulatory properties."].
  - Alternative: GO:0060590 ATPase regulator activity. Either is better than a channel term.
- **GO:0140777 protein-containing complex stabilizing activity** (candidate, non-core) — IDA:
  [source: PMID:21228272 "Compared with the control (α1β1), all three FXYD proteins strongly protect Na,K-ATPase activity against inactivation by heating or excess detergent (C(12)E(8)), with effectiveness FXYD1 > FXYD2 ≥ FXYD4."]
  [source: PMID:18052210 "The reconstituted FXYD1 protects both alpha1beta1 and alpha2beta1 very strongly against thermal inactivation."]

### BP

- **GO:1903406 regulation of P-type sodium:potassium-exchanging transporter activity** — IDA
  (PMID:26429909, PMID:21449573, PMID:24105627). FXYD1 itself does the regulating (it binds alpha
  and docks a cytoplasmic helix), so this passes the participation test
  [source: PMID:26429909 "a cytoplasmic helix (residues 60-70) docks between the αN and αP domains in the E2 conformation"].
  Proposed as the MODIFY target for the `positive regulation of sodium ion export across plasma
  membrane` rows, whose direction is not supported for unphosphorylated FXYD1.
- Human tissue / physiology (expression and PTM, not new GO terms):
  - human failing heart: [source: PMID:21849407 "in left ventricular myocardium from patients with heart failure, PLM Ser-68 phosphorylation was ≈ 50% lower (n=7) than in nonfailing controls (n=7)."]
  - human LV expression: [source: PMID:16100047 "by 24% in human LV homogenate"]
  - human skeletal muscle: [source: PMID:21653224 "PLM phosphorylation was increased both at Ser(63) and Ser(68) immediately after acute exercise"]
  - human variant: [source: PMID:33334125 "In human embryonic kidney cells, the R70C mutation prevented phospholemman phosphorylation at Ser68."] — PTM/genetics; the mechanistic vascular-tone work is in mouse (PLM3SA).
- Structure of the human protein (supports the MF/CC above; not itself an annotation):
  [source: PMID:17511473 "Here, we present the three-dimensional structure of FXYD1 determined in micelles by NMR spectroscopy."]
  (UniProt RN[8]: human residues 21-92). TM-peptide oligomerisation:
  [source: PMID:16597826 "Perfluoro-octaneoate-PAGE of reconstituted proteoliposomes containing PLM reveals a tetrameric homo-oligomerization."]
- Breast-cancer "nuclear scaffold" claim (MAEA/DDX5) [source: PMID:41782411 "FXYD1 acts as a nuclear scaffold that recruits the E3 ubiquitin ligase MAEA to the RNA helicase DDX5"]
  — single recent report, inconsistent with a type I membrane protein; do not annotate yet.

## Non-human evidence behind the ISS / IEA rows

- Mouse Q9Z239 (BHF-UCL IMP): PLM-KO mice
  [source: PMID:15563542 "Total Na-K-ATPase activity was 50% lower in the phospholemman-deficient hearts."];
  PKC effect on pump requires PLM [source: PMID:17095720 "In PLM knockout mice, PDBu had no effect on either V(max) or K(0.5)."]
  → sodium channel regulator activity, regulation of cardiac muscle cell membrane potential,
  positive regulation of Na export, sarcolemma.
- Rat O08589 (RGD/UniProt IDA): caveola, T-tubule, intercalated disc from
  [source: PMID:23532852 "All pools of PLM co-localized to cell surface caveolin-enriched microdomains with sodium pump α subunits"];
  apical membrane from choroid plexus [source: PMID:12657675 "where it colocalized with Na,K-ATPase in the apical membrane"].
- Dog P56513: [source: PMID:12169672 "Interaction of PLM with NKA induces a small decrease in the external K+ affinity of alpha1-beta1 and alpha2-beta1 isozymes and a nearly 2-fold decrease in the internal Na+ affinity."];
  glutathionylation [source: PMID:21454534 "By facilitating deglutathionylation of the β(1) subunit, FXYD proteins reverse oxidative inhibition of the Na(+)-K(+) pump"].
- Bovine Q3SZX0 / pig I3LMB3: NKA complex membership and alpha binding (PMID:12657675, PMID:15563542).
- Phosphosite mapping (rat/peptide): [source: PMID:7999001 "protein kinase C phosphorylates both Ser-63 and Ser-68, while cAMP-dependent protein kinase phosphorylates Ser-68"].

## Per-row verdicts (FXYD1-goa.tsv)

| # | Term | Ev | Action | Reason |
|---|---|---|---|---|
| 1 | GO:0017080 sodium channel regulator activity | IBA | MODIFY | NKA is a pump, not a channel; → GO:0141108 transporter regulator activity (family-wide FXYD convention, flag to PAINT) |
| 2 | GO:1903278 positive regulation of sodium ion export across PM | IBA | MODIFY | Unphosphorylated FXYD1 inhibits; → GO:1903406 |
| 3 | GO:0005886 plasma membrane | IEA | ACCEPT | Correct |
| 4 | GO:0005901 caveola | IEA | KEEP_AS_NON_CORE | Rat IDA (PMID:23532852) |
| 5 | GO:0006811 monoatomic ion transport | IEA | MARK_AS_OVER_ANNOTATED | Regulator, not a transporter; legacy channel hypothesis |
| 6 | GO:0016020 membrane | IEA | KEEP_AS_NON_CORE | Uninformative parent |
| 7 | GO:0016324 apical plasma membrane | IEA | KEEP_AS_NON_CORE | Choroid plexus only |
| 8 | GO:0030315 T-tubule | IEA | KEEP_AS_NON_CORE | Rat myocytes |
| 9 | GO:0042383 sarcolemma | IEA | ACCEPT | Well supported in mammals |
| 10 | GO:0043269 regulation of monoatomic ion transport | IEA | KEEP_AS_NON_CORE | Correct but general |
| 11 | GO:0099106 ion channel regulator activity | IEA | MODIFY | → GO:0141108 |
| 12 | GO:0017080 sodium channel regulator activity | IEA | MODIFY | → GO:0141108 |
| 13 | GO:0086036 regulation of cardiac muscle cell membrane potential | IEA | KEEP_AS_NON_CORE | Indirect, via pump current (mouse) |
| 14 | GO:1902305 regulation of sodium ion transmembrane transport | IEA | ACCEPT | Correct, non-directional |
| 15 | GO:1903278 positive regulation of Na export | IEA | MODIFY | → GO:1903406 |
| 16 | GO:0005890 Na:K-exchanging ATPase complex | NAS (21228272) | ACCEPT | Core; paper is experimental on human proteins — re-code IDA |
| 17 | GO:0006883 intracellular sodium ion homeostasis | ISS (CPX-57) | KEEP_AS_NON_CORE | Complex-level process via subunit membership |
| 18 | GO:0010248 transmembrane electrochemical gradient | NAS (24688018) | KEEP_AS_NON_CORE | Complex-level; cited paper is about native pump proton import and does not concern FXYD1 |
| 19 | GO:0030007 intracellular potassium ion homeostasis | ISS (CPX-57) | KEEP_AS_NON_CORE | Complex-level |
| 20 | GO:0036376 sodium ion export across PM | ISS (CPX-57) | KEEP_AS_NON_CORE | Alpha subunit transports; FXYD1 is complex member |
| 21 | GO:1902600 proton transmembrane transport | NAS (24688018) | REMOVE | Side activity of NKA of unclear significance; paper not about FXYD1 |
| 22 | GO:1990573 potassium ion import across PM | ISS (CPX-57) | KEEP_AS_NON_CORE | Complex-level |
| 23 | GO:0016324 apical plasma membrane | ISS (rat) | KEEP_AS_NON_CORE | As row 7 |
| 24 | GO:0010734 negative regulation of protein glutathionylation | ISS (dog) | KEEP_AS_NON_CORE | Real but secondary (PMID:21454534) |
| 25 | GO:0014704 intercalated disc | ISS (rat) | KEEP_AS_NON_CORE | Rat IDA |
| 26 | GO:0005901 caveola | ISS (rat) | KEEP_AS_NON_CORE | As row 4 |
| 27 | GO:0030315 T-tubule | ISS (rat) | KEEP_AS_NON_CORE | As row 8 |
| 28 | GO:0005890 Na:K-exchanging ATPase complex | ISS (bovine) | ACCEPT | Superseded by human IDA |
| 29 | GO:0016324 apical plasma membrane | ISS (rat) | KEEP_AS_NON_CORE | Duplicate |
| 30 | GO:0042383 sarcolemma | ISS (dog) | ACCEPT | Correct |
| 31 | GO:1903278 positive regulation of Na export | ISS (bovine) | MODIFY | → GO:1903406 |
| 32 | GO:0005890 Na:K-exchanging ATPase complex | ISS (pig) | ACCEPT | As row 28 |
| 33 | GO:0008016 regulation of heart contraction | TAS (19683723) | REMOVE | Cited paper is ATP1B1 cardiac KO, never mentions FXYD1; mouse KO data (PMID:15563542) could support a separate ISS if wanted |
| 34 | GO:0017080 sodium channel regulator activity | ISS (mouse) | MODIFY | → GO:0141108 |
| 35 | GO:0042383 sarcolemma | ISS (mouse) | ACCEPT | Correct |
| 36 | GO:0044325 transmembrane transporter binding | ISS (pig) | ACCEPT | Human IPI available (PMID:21449573, 42669691) |
| 37 | GO:0086036 regulation of cardiac muscle cell membrane potential | ISS (mouse) | KEEP_AS_NON_CORE | As row 13 |
| 38 | GO:1903278 positive regulation of Na export | ISS (mouse) | MODIFY | → GO:1903406 |
| 39 | GO:0005886 plasma membrane | TAS (R-HSA-936897) | ACCEPT | Correct |
| 40 | GO:0005886 plasma membrane | TAS (R-HSA-9684068) | ACCEPT | Correct |

Comparator note: GO:0017080 is the PANTHER/IBA term for all FXYDs (FXYD2 P54710, FXYD3,
FXYD5 Q9H0Q3, FXYD6 Q14802, FXYD7 P59646 all carry it), so the MODIFY is a family-level
ontology/convention issue rather than an FXYD1-specific error; raise it once for the family.

## Affinage check

- All 23 cited PMIDs resolve and the spot-checked ones match their stated content
  (e.g. 38236777 Prdx6 depalmitoylation; 33334125 R70C in HEK cells; 17095720 PKC/KO).
- Weak/overstated: NCX1 association is asserted (17446450, 23224879, rat) but FRET found none
  [PMID:16943195 abstract reports no FRET between PLM and the Na/Ca exchanger]; the 1995 "Cl-
  channel" finding (7836447) is presented without the caveat that it is now considered non-physiological.
- Wrong grounding: "GO:0140096 catalytic activity, acting on a protein" — FXYD1 is not an enzyme.
- Major omission: nothing on the human purified-protein biochemistry (PMID:16608841, 18052210,
  21228272, 21449573, 24105627, 26429909) or the human cryo-EM structure (PMID:42669691), which are
  exactly the human experimental evidence GOA lacks. Narrative is mostly rodent/dog/rabbit data
  presented as if human.

## Open questions

- Which MF term the FXYD family should use (GO:0141108 vs GO:0060590 ATPase regulator activity);
  needs one family-wide decision.
- Whether the ComplexPortal-derived transport/homeostasis rows should stay for a regulatory subunit
  (kept as non-core here, consistent with complex-membership convention).
- PMID:16608841 used human FXYD1 with porcine alpha1 — usable for IDA on FXYD1 complex/regulation
  but not as IPI with a human alpha partner.

## Corrections made while writing the review (2026-12-12)

- The claim above that PMID:19683723 "never mentions FXYD1" is wrong. The cached full text does:
  the introduction states "FXYD-1, also known as phospholemman (PLM), is mainly expressed in the
  heart and regulates the transport properties of Na,K-ATPase [4]." and "PLM KO mice showed
  depressed left ventricular function and increased Na,K-ATPase activity [9], suggesting that PLM
  regulates cardiac contractility [10]." A TAS needs only an author statement, so the BHF-UCL row
  on GO:0008016 was kept as non-core with no source defect filed.
- PMID:24688018 (Vedovato & Gadsby) was read in full: Xenopus alpha1 pumps in Xenopus oocytes, with
  zero mentions of FXYD1, phospholemman or any FXYD protein. The two Complex Portal rows that cite
  it (GO:0010248, GO:1902600) carry WRONG_REFERENCE source defects at PROBABLE confidence, filed as
  CHECK because propagating complex-level references to each subunit is deliberate practice.
- The family-wide channel terms (GO:0017080 x3, GO:0099106) were MODIFYed to GO:0141108 transporter
  regulator activity rather than removed; GO:0141108 is a verified ancestor of the channel terms
  (channel regulator activity is_a transporter regulator activity), so this is a generalisation that
  does not dispute the PAINT node placement. The PANTHER tree extract could not be generated here.

## Independent review fixes (2026-12-12)

- `description` is now biology only. The removed curation remark: the FXYD-family signature terms that
  describe FXYD1 as a channel regulator (GO:0017080 x3, GO:0099106) are revised in this review, by
  MODIFY to GO:0141108 transporter regulator activity.
- The NEW row for GO:1903406 regulation of P-type sodium:potassium-exchanging transporter activity
  was dropped. OLS confirms GO:1903406 is_a GO:2000649 is_a GO:1902305 regulation of sodium ion
  transmembrane transport, which the gene already carries (IEA, ACCEPT), and a NEW term below a carried
  term is redundant. MODIFY of the GO:1902305 row was not used because that row's own evidence is an
  Ensembl Compara projection of the mouse term, which does not show the pump-specific claim; TOO_GENERAL
  was not used because GO:1902305 is respectably specific. The human evidence (PMID:26429909, 21449573)
  stays on the GO:1902305 row, and core_functions now names GO:1902305 as the core process. A GO curator
  could still make a direct IDA to GO:1903406 from PMID:26429909.
- The GO:1903278 rows and the GO:0043269 TOO_GENERAL row now point to the GO:1902305 row rather than
  to the dropped NEW row; the GO:1903278 reasons state that the positive sign holds only for
  phosphorylated FXYD1. (The per-row table above still lists those rows as MODIFY to GO:1903406; the
  review keeps them as KEEP_AS_NON_CORE.)
- The NEW GO:0141108 row was kept. It is the same term as the four MODIFY replacements, not an extra
  claim; it adds the one direct human experimental basis (IDA, PMID:26429909), whereas every MODIFYed
  row is IBA, IEA or ISS. Its reason now says so.
