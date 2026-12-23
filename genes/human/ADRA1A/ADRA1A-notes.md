# ADRA1A (alpha-1A adrenergic receptor) — review notes

Reviewed 2026-12-23. Status DRAFT. 66 existing annotations, all reviewed.

## Sources used

- `ADRA1A-uniprot.txt` (UniProtKB P35348). Curated FUNCTION (Gq coupling and the
  phosphatidylinositol-calcium pathway, catecholamine ligands, the nuclear
  ADRA1A/ADRA1B heterooligomer, the CAVIN4 interaction, the vasopressor role by
  similarity) and SUBCELLULAR LOCATION with its Note (nuclear membrane,
  colocalisation with GNAQ, PLCB1 and LAP2; CAVIN4/CAV3 at the plasma membrane
  and partly in the cytoplasm).
- Cached publications: PMID:37563160 (full text — alpha1A-AR/Gq cryo-EM),
  PMID:22120526 (full text), PMID:18802028 (full text), PMID:24567387,
  PMID:8396931, PMID:8183249, PMID:7737411, PMID:9490024, PMID:10860850,
  PMID:10671514, PMID:10820200 (all abstract-only).
- QuickGO REST: annotation search by gene product, to trace every
  GO_REF:0000024 (rat P43140) and GO_REF:0000107 (mouse P97718) row to the
  rodent paper behind it; and the ontology ancestor service to settle the
  TOO_GENERAL calls (GO:0001994 is under GO:0008217; GO:0045907 under
  GO:0019229; GO:0045987 and GO:0060452 under GO:0006937; GO:0070374 under
  GO:0043410; GO:0031965 under GO:0005634; GO:0007186 under GO:0007165).
- PubMed eutils for the abstracts of the uncached rodent source papers
  (PMID:17588332, 11684150, 19011682, 21335239, 10493741, 15877108, 26531127,
  12093905, 14532911, 17337632).

## Decisions worth recording

- **Core function**: alpha1-adrenergic receptor activity (GO:0004937) at the
  plasma membrane and the nuclear membrane, acting through
  phospholipase C-activating GPCR signalling and a rise in cytosolic calcium.
- **GO:0005634 nucleus → MODIFY to GO:0031965 nuclear membrane.** The row's own
  evidence (endogenous receptor at the nuclear membrane of intact isolated
  nuclei) resolves the location, and the nuclear membrane rows are accepted.
- **GO:0043410 → MODIFY to GO:0070374** (the row's evidence is ERK1/2-specific).
- **GO:0005829 cytosol (HPA) MARK_AS_OVER_ANNOTATED**: a seven-transmembrane
  receptor is not a soluble cytosolic protein; the staining is the intracellular
  membrane pool. The two cytoplasm rows are KEEP_AS_NON_CORE under the cytoplasm
  policy (a propagated/curated row whose evidence does not resolve the
  compartment).
- **GO:0006915 apoptotic process MARK_AS_OVER_ANNOTATED**: PMID:10671514 shows
  the receptor blocking growth-factor Akt activation with a consequent
  difference in UV-induced apoptosis, which is modulation of a survival pathway,
  not participation in apoptosis.
- **Drug/hormone-response rows marked over-annotated.** GO:0009410 (response to
  xenobiotic stimulus) and GO:0009725 (response to hormone) come from rat rows
  whose "xenobiotic" is a synthetic alpha1 agonist or antagonist and whose
  "hormone" is noradrenaline — in both cases the receptor's own ligand, and the
  response measured is its own signalling. CLAUDE.md has no dedicated
  drug-response policy; this follows the participation test in "Do not add what
  curators deliberately declined to add" and the "inducible bystander" pattern
  in `projects/IEP.md`. Not removed, because the pharmacology is genuine.
- **GO:0071880 (adenylate cyclase-activating adrenergic receptor signalling)
  left UNDECIDED** — see Limits.
- **GO:0004935 adrenergic receptor activity ACCEPTed** beside the alpha1
  subtype term, following the maintainer ruling that a respectably specific
  ligand-class term is not TOO_GENERAL (as in the reviewer-approved MC3R review,
  which accepts melanocortin receptor activity beside MSH receptor activity).
- **GO:0005515 (CAVIN4, UniProtKB:Q5BKX8) removed** under the protein-binding
  policy, partner named.

## Limits

- **The PANTHER tree could not be fetched.** `just phylo` needs the PANTHER
  release and PANTHER data is unreachable from this environment. The IBA row on
  GO:0071880 comes from node PTN001205212, whose seeds are the *beta*-adrenergic
  receptors, and alpha1A couples to Gq, not Gs — but overruling an IBA means
  arguing with the node placement, which needs the tree. The row is therefore
  left UNDECIDED, with a `propagation_review` recording the seed mismatch, and
  flagged here as unresolved: it wants a `just phylo human ADRA1A` run on a
  machine with the PANTHER release. The same row sits on ADRA1B and ADRA1D and
  is treated the same way there.
- Most of the pharmacology papers are abstract-only in the cache; quotes come
  from the abstracts, and each affected `reason` says so.
- The rodent rows (GO_REF:0000024, GO_REF:0000107) rest on papers that are not
  in the publication cache. Their abstracts were read through PubMed and are
  described in the `reason` fields, but no quote is given for them, since
  `supporting_text` must be verbatim from a cached source.
- reactome.org is unreachable. Six Reactome titles were filled from the
  repository's committed Reactome cache; R-HSA-390641, R-HSA-9617370 and
  R-HSA-9623384 are in neither the cache nor reachable, so their titles still
  read "TODO: Fetch title".
- No `NEW` rows were proposed. A caveola or nuclear-membrane core location is
  tempting but the caveolar and cytoplasmic pools are cell-type specific, and
  nothing in the evidence needs a term GO lacks.
