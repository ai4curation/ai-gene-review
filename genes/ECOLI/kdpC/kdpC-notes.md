# kdpC (E. coli K-12) curation notes

## 2026-11-01 review pass

- No provider deep-research file exists for this gene; provider deep research was
  not run for this pass. Evidence came from cached publications (full text:
  PMID:28636601, PMID:30478378, PMID:34272288; abstract-only: PMID:7896809,
  PMID:9789555, PMID:356049, PMID:2849541, PMID:8499455, PMID:21711450) and the
  curated UniProt entry.
- GO:1903103 potassium:proton antiporter complex (IBA and ComplexPortal IPI on
  PMID:28636601) is defined by K+/H+ antiporter activity (GO:0015386). KdpFABC is an
  ATP-driven P-type K+ uptake pump [source: PMID:28636601 "Mutagenesis has been used to establish that K+ is transported through KdpA5,6 and that the energy of ATP is harnessed by KdpB7."]. Both rows set to MODIFY -> GO:0031004 with source_defects.
- Bare protein binding rows removed per policy; complex membership captured by GO:0031004.
- KdpC "catalytic chaperone"/ATP-binding model [source: PMID:21711450 "both ATP binding to KdpC and ATP hydrolysis activity of KdpFABC were sensitive to the"] conflicts with
  structures placing the KdpC soluble domain in the periplasm [source: PMID:28636601 "This topology puts the soluble domain, which appears to have a novel fold, on the periplasmic side of the membrane."]. ATP binding set to MARK_AS_OVER_ANNOTATED;
  GO:0008556 "enables" rows are MODIFY to the same term (KdpC contributes_to only).


## 2026-11-07 E. coli Kdp module consultation

Reviewed all existing annotation claims against the cached primary literature, UniProt record, and current GO definitions. Original ordered annotation payloads and source files were frozen before editing; no new annotation rows were added. The two inherited KdpD NEW proposals remain present. Detailed decisions and source scope are recorded in `analysis/module_audits/bacterial_kdp_potassium_homeostasis/ecoli-consultation/`.

A genuine configured Falcon research request was attempted for this gene and failed with HTTP 403 authentication; no provider report was fabricated. The exact attempt log is `.cache/module-audit-logs/kdp-20261107/ecoli-consultation/falcon-kdpC.log`. PAINT-loss checking found no IRD/IKR loss on the recorded lineage.

Pump activity rows now ACCEPT the positive structural contribution of KdpC, consistently with its existing core representation. Necessity alone is not the justification; the protein is an integral subunit contacting the transport machinery. Stabilization is a proposed accessory mechanism, not a demonstrated molecular folding activity. ATP binding becomes UNDECIDED: the PMID:21711450 publisher Results reports no direct ITC signal through 2.8 mM ATP but real ATP-dependent isolated-domain interaction. Its periplasmic topology contradicts the proposed cytoplasmic chaperone arrangement without proving universal absence of ATP binding. Publisher read: https://febs.onlinelibrary.wiley.com/doi/10.1111/j.1742-4658.2011.08224.x ; cached publication remains unchanged.


## 2026-11-07 PR6179 round-one adjudication

Reviewed the source relation, core role and source-specific limits relevant to this gene. See `analysis/module_audits/bacterial_kdp_potassium_homeostasis/round1/evidence.md` for the full evidence and disagreement record. Original ordered annotation payloads, qualifiers and historical NEW/retired flags are preserved. GO0008556 now has a relation-specific overannotation judgment and probable source correction from enables to contributes_to; structural contribution remains core. KdpF requirement is conditional on the tested detergent-solubilized preparation, not universal native essentiality. [PMID:10608856; PMID:34272288].

## 2026-12-31 audit of rejected rows

GO:0008556 (IBA, IDA x2, IEA): The term is right and only the GOA relation is wrong, so the action is now MODIFY to the same
term with a `WRONG_QUALIFIER` defect (enables -> contributes_to), as for the complex I and RecBCD
subunits. The earlier action, over-annotated, disagreed with the contribution this review
records in `core_functions`.
