# NT2 notes

## 2026-12-07

- `just fetch-gene LEIDO NT2` seeded five electronic GOA rows for UniProtKB:Q9NBV4:
  nucleoside transmembrane transporter activity, plasma membrane, membrane,
  motile cilium, and nucleoside transmembrane transport.
- `just deep-research-falcon LEIDO NT2 --fallback perplexity-lite` failed because
  only `claude_code` is registered as an automated deep-research provider in this
  runtime. I wrote `NT2-deep-research-manual.md` from the cached primary papers
  and UniProt record instead.
- The GOA rows cite only GO_REF electronic sources. I fetched the six primary
  NT2 papers named in Swiss-Prot; all are abstract-only in the local cache:
  PMID:10783393, PMID:12807872, PMID:12835315, PMID:15501825,
  PMID:16464630, and PMID:17050001.
- The MF/process rows are sound for an SLC29/equilibrative nucleoside transporter:
  Carter et al. cloned `LdNT2` by rescuing inosine/guanosine uptake in an FBD5
  transport mutant, and Stein et al. showed that LdNT family transport is
  electrogenic. Liu et al. identified xanthosine as an LdNT2 ligand, and
  UniProt records a 43 uM xanthosine Km with direct PubMed:17050001 support. I
  did not add `xanthosine:proton symporter activity` because UniProt's
  xanthosine:H+ Rhea reaction is an ECO:0000305 curator inference.
- The curated UniProt SubCell mapping places NT2 at the cell membrane and in the
  parasite flagellum/cilium. Because this transporter is a predicted multi-pass
  membrane protein, I added `ciliary membrane` beside the curated `motile
  cilium` row.
- UniProt flags Q9NBV4 as a fragment with a C-terminally open chain
  (`CHAIN 1..>499`, `NON_TER 499`). I did not add a gene-model issue because the
  record already captures the fragment status.
- Candidate IBA scope query, not an asserted PAINT defect: Q9NBV4 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000035880 in PTHR10332, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from the
  PAINT reference-taxon set. If PAINT already places nucleoside transporter and
  plasma-membrane IBDs on the corresponding equilibrative nucleoside transporter
  node, those assertions should be exported to L. donovani once the taxon is in
  scope.
