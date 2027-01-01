# Mouse Ifi202a / p202 (Q9R002) review notes

Reviewed 2026-12-23 in the inflammasome/pyroptosis batch; p202 is the inhibitor in GO-CAM `63d320cd00000399`
("Negative regulation of the AIM2 inflammasome by Ifi202"). No provider deep-research file existed. PANTHER
unreachable: no `Ifi202a-phylo.yaml`, no node placement asserted, **no IBA row overruled**. Naming: the UniProt
entry is Ifi202 with Ifi202a/Ifi202b as synonyms (the locus is duplicated in mouse); the literature says "p202".

## Architecture explains everything

Two HIN domains, **no pyrin domain**. [source: PMID:23850291 "only HIN1 of p202 binds double-stranded DNA (dsDNA), while HIN2 forms a homotetramer"]; HIN1 binds dsDNA on the face opposite the AIM2/IFI16 site and
[source: PMID:24419611 "binds DNA more tightly than does AIM2 HIN"]; tetramerisation "provided enhanced avidity for dsDNA".
So p202 out-competes AIM2 for ligand but cannot nucleate ASC - a dominant-negative by construction. Second route:
[source: PMID:23850291 "HIN2 of p202 interacts with the AIM HIN domain"], preventing dsDNA-dependent ASC clustering.
Knockdown confirms the direction: [source: PMID:19131592 "Knockdown studies showed p202 to be an inhibitor of DNA-induced caspase activation"], while AIM2 "was required for caspase activation by cytoplasmic dsDNA".

## The sign-inversion problem (GO:0002218)

Two rows give this gene **activation** of innate immune response - an IBA at a HIN-200 node whose seeds include
Aim2 and IFI16, and an IEA from the InterPro **IPR040205 "HIN-200 family"** mapping - while two direct assays on
this gene give *negative* regulation. Handling:

- **Both rows KEEP_AS_NON_CORE with the inversion recorded**, not MARK_AS_OVER_ANNOTATED or REMOVE: PANTHER is
  unreachable, so the node placement cannot be read, and overruling would mean asserting a placement I have not
  seen. A `propagation_review` on each row records root_cause UNRESOLVED, failure modes
  REGULATORY_SIGN_INVERSION + ROLE_CONFLATION, and both source entities (PTN001385751 as UNRESOLVED, IPR040205 as
  SUPPORTS_SOURCE_BUT_NOT_TARGET).
- **Source defect filed against INTERPRO** on the IEA row (`WRONG_TERM`, CHECK, **PROBABLE**): the family mapping
  fits the pyrin-domain members, not this one; suggests narrowing it or using a sign-neutral regulation term. The
  GO:0035458 mapping from the same entry is correct and is ACCEPTed.
- Flagged as the first row to revisit when PANTHER returns.

## Other calls

- **GO:0005730 nucleolus (IBA): KEEP_AS_NON_CORE with doubt.** The localisation paper cited for p202 contrasts it
  with **p204**, which is the nucleolar Ifi200 member [PMID:8454910]; p202 was "localized in the cytoplasm and the
  nucleus". Kept, not overruled, for the same PANTHER reason. GO:0005654 nucleoplasm likewise non-core.
- **Cytoplasm x3 -> TOO_GENERAL** (is_active_in cytosol is asserted and ACCEPTed; UniProt states the protein binds
  dsDNA "in the cytosol"). Neither direct-assay row resolves cytosol - one reports a cytoplasmic *membranous*
  fraction - so neither is a MODIFY.
- **Second source defect (SUSPECTED, CHECK):** the GO:0003690 row citing **PMID:23567559** - the cached record types
  that paper as a comment/editorial (a Preview on PMID:23850291), so it reports no experiments. Row ACCEPTed (the
  claim has five other rows behind it); reference marked MISCITED; candidate repoint to PMID:23850291, which
  UniProt may also want for its cytosolic-dsDNA FUNCTION citation.
- **REMOVE (3):** bare GO:0005515 rows for mouse Aim2 (whose content is carried by GO:0140972), human RB1 and
  mouse Rb1 (the nuclear growth-regulatory arm; no MF term proposed from binding data alone).

## Validation

`just validate mouse Ifi202a` passes; `quote_check`: 180 quotes verified, 0 not found.
