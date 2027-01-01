# tdk (MG034, P47280) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012) mismatch pilot, reviewed
together with thyA (MG227, P47469).

## Literature search (manual; no deep-research provider available)

Date: 2026-12-02. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `thymidine kinase Mycoplasma` | 22 | PMID:20860090, PMID:14617140, PMID:15611477, PMID:16336273, PMID:11737647, PMID:23919755, PMID:24940683, PMID:20378362; the rest are TK1 biomarker / cell-therapy / contamination papers |
| `Wang L[Author] Ureaplasma thymidine kinase` | 4 | PMID:14617140, PMID:15611477, PMID:16336273, PMID:20378362 |
| `Mycoplasma pneumoniae thymidine kinase kinetic` | 0 | — |
| `thymidylate synthase Mycoplasma` | 6 | PMID:20860090 |
| Europe PMC full-text `"Ureaplasma" AND "thymidine kinase" AND kcat` | 7 | PMID:23919755 (Table 4, TFT kinetics with Ureaplasma TK), PMID:20378362 (thymidine kinetics only in supplementary Table S1) |

No paper assays M. genitalium Tdk (MG034) itself. The M. pneumoniae enzyme has not been
purified [source: PMID:23919755 "Mpn TK is not available"]; the purified Mollicute TK that has been
characterised is the Ureaplasma urealyticum/parvum enzyme (Uu-TK/UpTK), whose structure is
solved (PMID:15611477, PMID:16336273).

## Identity and sequence

- 213 aa, PE 3. HAMAP MF_00124; PANTHER PTHR11441:SF0; Pfam PF00265 (TK1-type, cellular
  thymidine kinase), PROSITE PS00603 TK_CELLULAR_TYPE.
- Checked against the UniProt sequence: P-loop 20-27 GPMFSGKT; catalytic base Glu94
  (equivalent of Uu-TK Glu97, PMID:16336273); zinc ligands at 150, 153, 185, 188 are
  Cys, Cys, Cys, His (a 3Cys+His structural zinc site; the TK1 family carries a structural
  zinc [PMID:15611477]).
- TK1 family: tetramer, structural zinc, lasso loop binding thymidine (PMID:15611477).

## Ortholog experimental evidence

- Uu-TK (Ureaplasma) [PMID:14617140]: "Uu-TK efficiently phosphorylated thymidine (dThd)
  and deoxyuridine (dUrd)"; "All natural ribonucleoside/deoxyribonucleoside triphosphates,
  except dTTP, served as phosphate donors, while dTTP was a feedback inhibitor." So
  Mollicute TK1-type kinases also act on deoxyuridine and are dTTP-feedback-inhibited.
- M. pneumoniae extracts have high TK activity [PMID:11737647].
- M. pneumoniae thyA mutant [PMID:20860090]: TK activity and transcript are
  growth-phase regulated, and inactivation of thyA gives "a 10-fold increase in TK activity";
  dT uptake/incorporation tracks TK activity; "upregulation of TK activity in the thyA mutant
  compensates for the lack of ThyA activity".
- M. pneumoniae TP mutant [PMID:24940683]: TK activity is also upregulated when thymidine
  phosphorylase is lost.
- TFT and 5FdU induce Mpn TK activity [PMID:23919755].

## Whole-cell model (Karr 2012, PMID:22817898) — claim and kind of evidence

- The thyA disruption strain grew more slowly than predicted. The model encodes Tdk as an
  alternative dTMP source ("The thyA gene product catalyzes dTMP production and can be
  complemented by the tdk gene product"). The authors lowered the Tdk kcat until the
  predicted thyA-strain growth matched; a narrow range also kept wild-type growth right
  (Figure 7F). They state the original Tdk kcat came from "distantly related organisms" and
  that the revised value is "consistent with reports from more closely related species"
  (Figure 7H).
- Kind of evidence: a parameter fit within a flux-balance-based metabolic sub-model, i.e. a
  computational hypothesis about in vivo Tdk capacity. It is not a measurement of Tdk
  kinetics and is not evidence for any GO annotation. The thyA-strain growth rate is an
  experimental phenotype of thyA, not of tdk.
- Agreement with the reviewed annotation: the model's function for Tdk (thymidine + ATP ->
  dTMP, salvage route complementing ThyA) agrees with GOA (thymidine kinase activity, dTMP
  salvage). No naming disagreement. The model does not include Tdk's deoxyuridine kinase
  activity (shown for the Ureaplasma ortholog), nor dTTP feedback inhibition, nor
  transcriptional induction.

## Does the refitted kcat agree with measured Mycoplasma TK kinetics?

- I could not verify the numbers. The cached Karr text (and the PMC full text retrieved via
  the PubMed MCP) gives no kcat values; they are only in Figure 7H (image) and Data S1, which
  are not available here. The Figure 7H legend says only that measured Tdk kcat values from
  several organisms are plotted with "The nearest M. genitalium relative is highlighted".
- Measured Mollicute TK values I could read: Ureaplasma TK with the analog trifluorothymidine,
  Km 9.9 uM, kcat 0.055 s-1 at 100 uM ATP [PMID:23919755, Table 4]. This is not the thymidine
  kcat; thymidine values for UpTK are in supplementary Table S1 of PMID:20378362 and in the
  full text of PMID:14617140, neither of which is cached. No M. pneumoniae or M. genitalium TK
  has been purified, so no kinetic constant exists for the actual enzyme or its closest
  relative.
- Conclusion: "consistent with closely related species" cannot be checked from accessible
  text, and at best it can mean consistent with Ureaplasma TK (a different Mollicute order,
  ~46% identity to Mpn TK per PMID:23919755), not with M. pneumoniae.
- More important, the biology contradicts the premise that a single fixed kcat represents
  Tdk capacity. In M. pneumoniae, losing thyA raises TK activity 10-fold (PMID:20860090), TK
  is growth-phase regulated, and the enzyme is feedback inhibited by dTTP (PMID:14617140).
  Lowering kcat to slow the thyA strain also slows wild type (as Karr note), which in a real
  cell would be offset by induction. The fitted kcat therefore absorbs whatever actually
  limits the thyA strain: thymidine supply/uptake in SP-4, Tdk expression level and its
  regulation, dTTP inhibition, or a second TS. It is a phenomenological parameter, not an
  estimate of turnover number, and should not be used as a kinetic constant for Tdk.

## Annotation decisions (summary)

- GO:0004797 thymidine kinase activity (IBA, IEA): ACCEPT (core).
- GO:0036198 dTMP salvage (IBA): ACCEPT (core).
- GO:0005524 ATP binding (IEA): KEEP_AS_NON_CORE (P-loop intact; part of kinase mechanism).
- GO:0008270 zinc ion binding (IEA UniRule): KEEP_AS_NON_CORE (structural zinc, 3Cys+His).
- GO:0042802 identical protein binding (ARBA): KEEP_AS_NON_CORE (TK1-family tetramer,
  shown for Ureaplasma TK; ARBA itself is not evidence).
- GO:0006259 DNA metabolic process (IEA UniRule keyword "DNA synthesis"): MARK_AS_OVER_ANNOTATED
  — Tdk acts on a nucleoside, not on DNA; its process is dTMP salvage.
- GO:0005737 cytoplasm (IEA), GO:0005829 cytosol (IBA): ACCEPT (prokaryote).
- No NEW rows. Deoxyuridine kinase activity is shown only for Ureaplasma TK; put as a
  suggested experiment.
