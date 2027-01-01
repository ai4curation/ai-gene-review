# Mouse Gm12250 / Irgb10 (Q8K2D2) review notes

Reviewed 2026-12-23 with mouse Gbp2 and Gbp5, its partners in GO-CAM `63a86a8600001865` ("Irgb10/Gm12250 mediates
disruption of the pathogen membrane, liberating ligands that are detected by inflammasomes"). No provider
deep-research file existed. PANTHER unreachable: no `Gm12250-phylo.yaml`, no node placement asserted, **no IBA row
overruled**.

## One activity, many annotations

Everything on this gene follows from a single mechanism: **nucleotide-switched disruption of the pathogen's own
membrane**, which both kills the organism and releases inflammasome ligands.

- **The switch.** [source: PMID:33469160 "IRGB10 bound to GDP forms an inactive head-to-head dimer"]; GTP-driven
  homo-oligomerisation "is required for the association with membranous structures" (UniProt); oligomerisation "is
  necessary and sufficient to target Irgb10" to the Chlamydia inclusion [PMID:23785284]; myristoylation delivers it
  to pathogen-containing vacuoles.
- **The attack.** [source: PMID:27693356 "Localization of IRGB10 to the bacterial cell membrane compromised bacterial structural integrity and mediated cytosolic release of ligands for recognition by inflammasome sensors"]; fungal
  version: "IRGB10 targets the fungal cell wall, and the antifungal activity of IRGB10 causes hyphae damage"
  [PMID:30510167], which liberates beta-glucan - itself a direct inflammasome trigger.
- **Recruitment is GBP-dependent:** the Gbp2/Gbp5 reviews in this batch cover the other side of the same step.

So GO:0140912 membrane destabilizing activity is the molecular function for both core functions, and the killing,
membrane-integrity, defence (bacterium/fungus/protozoan) and AIM2/NLRP3/pyroptosis rows are all ACCEPTed as
consequences of it.

## Calls that needed care

- **GO:0003925 -> MODIFY to GO:0003924.** Irgb10 is a dynamin-like *effector* GTPase that uses its nucleotide cycle
  to oligomerise and deform a membrane, not a GAP-regulated signalling G protein. Same correction as the human GBP1
  review.
- **GO:0016020 membrane -> TOO_GENERAL** (cytoplasmic vesicle membrane `located_in` and symbiont cell surface
  `is_active_in` are both asserted). The multi-pass topology the EXP row establishes is kept in the reasons and
  core functions.
- **Three IBA rows kept non-core with the doubt stated, not overruled** (PANTHER unreachable, so the tree could not
  be read): **autophagosome assembly** (an Irgm1/Irgm3 function; nothing on Irgb10), **ER membrane** (no Irgb10
  study places it there; `is_active_in` overstates it), **cellular response to interferon-beta** (this gene's own
  evidence names IFN-gamma and IRF1). Flagged as the first rows to revisit when PANTHER returns.
- **GO:0051607 defense response to virus: ACCEPT with a caveat.** [source: PMID:34694641 "IRGB10 facilitates endosomal maturation and nuclear translocation of IAV, thereby regulating viral replication"] - the protein is pro-viral in
  that respect while still being required for NLRP3 activation. Raised as a `suggested_questions` entry rather than
  resolved.

## Source defect filed

UniProt's **CC:SIMILARITY** on Q8K2D2 reads "GB1/RHD3 GTPase family. GB1 subfamily" - the 65-kDa guanylate-binding
proteins - while every signature on the same record is IRG-specific (Pfam PF05049 IIGP, PROSITE PS51716 G_IRG,
InterPro IPR030385/IPR007743/IPR051515, PANTHER PTHR32341). InterPro entry names were read from the EBI API
(2026-12-23). ProRule PRU01052 could not be checked (prosite.expasy.org is not reachable from this environment), so
this is filed as `WRONG_STATEMENT` / `CHECK` / **SUSPECTED** on `references[].reference_review.source_defects` for
the UniProt file, and that reference is marked DISPUTED for that one statement only.

## Validation

`just validate mouse Gm12250` passes; `quote_check`: 214 quotes verified, 0 not found. `backfill-record-sections`
reports 7 UniProt quotes as "in more than one section" (the FUNCTION text is repeated in SUBCELLULAR LOCATION and
PTM notes); those entries were left as the tool wrote them.
