# P47 notes

P47/Pfs47 (Q8IDN0, PF3D7_1346800) is a reviewed 439 aa P. falciparum 3D7
six-cysteine surface protein with no PANTHER family. `just paint-losses PLAF7
P47` reported "No PANTHER family in P47-uniprot.txt; losses not checked."

Deep-research status:

- `just deep-research-falcon PLAF7 P47 --fallback perplexity-lite` failed:
  Falcon was unavailable and the configured fallback provider was also
  unavailable. No provider `P47-deep-research-*.md` file was produced.
- `just mod-description-deep-research PLAF7 P47` skipped PLAF7 because no MOD
  description provider is configured for this organism.

Full-text refresh status:

- `just fetch-gene PLAF7 P47` on 2026-11-30 found the P47 UniProt and GOA
  caches up to date.
- Force-refresh attempts for `PMID:25552553` and `PMID:31969456` reached PMC
  XML records that restrict full-text download, then hit HTTP 403 on the PMC
  HTML fallback for `PMC4321252` and `PMC7007573`; both local caches remain
  abstract-only.

## Evidence summary

- P47 was initially characterized as a Pfs48/45 paralog that is female-specific
  and surface-displayed after female gametocyte emergence. The abstract-only
  cache for PMID:16824624 is sufficient for the cell-surface statement but not
  for any assay details beyond the abstract.
- The seeded RCA plasma-membrane row points at the Gilson et al. GPI-HMM paper
  (PMID:16603573). The local cache is abstract-only, and the abstract does not
  name P47, so the exact RCA source table cannot be checked here. The row is
  still biologically consistent with P47's UniProt-curated C-terminal
  GPI-anchor signal and independent surface display on female gametes and
  ookinetes.
- Molina-Cruz et al. 2013 mapped the P. falciparum NF54/GB4 ability to evade A.
  gambiae R-strain immunity to P47/Pfs47, showed that P47 knockout parasites are
  rescued by mosquito TEP1 silencing or by parasite complementation with the
  African P47 allele, and placed P47 on the surface of WT NF54 ookinetes.
- Ramphul et al. 2015 is abstract-only in the local cache. Its abstract directly
  supports the JNK/caspase branch: P47 disrupts JNK signaling, prevents
  activation of several caspases, blocks the effective nitration response, and
  thereby keeps the parasite from being detected by the mosquito
  complement-like system.
- Molina-Cruz et al. 2015 is abstract-only in the local cache. Its abstract
  supports P47 haplotype compatibility with different Anopheles vectors as the
  vector-adaptation extension of the core immune-evasion activity.
- Canepa et al. 2016 has full text in the local cache and shows that individual
  P47 domain-2 substitutions T236I, S242L, V247A, and I248L each disrupt NF54
  survival in A. gambiae R-strain mosquitoes.
- Molina-Cruz et al. 2020 is abstract-only in the local cache. Its abstract
  supports direct receptor binding: recombinant P47 was used to identify the
  Anopheles P47Rec midgut receptor, and P47Rec binds P47 with 17-32 nM affinity.
  The paper localizes P47Rec to the submicrovillar region rather than a
  surface-exposed receptor, so the local evidence does not establish when or
  where a GPI-anchored parasite surface ligand engages this host receptor and
  `GO:0046789` is too specific; the review instead records
  `host receptor binding` as a proposed molecular-function term.

## Curation decisions

- Keep both seeded plasma-membrane rows. The UniProtKB-SubCell row faithfully
  maps UniProt's curated cell-membrane statement; the RCA row points at an
  abstract-only 2006 GPI-HMM source but agrees with UniProt's predicted
  C-terminal GPI anchor and the direct P47 surface-localization papers.
- Keep both cell-surface rows. UniProt's cell-surface mapping is supported by
  female gamete surface localization, and the 2013 TAS row is supported by the
  direct ookinete-surface sentence.
- Accept `GO:0042783` and `GO:0052170` as the central process calls: P47 enables
  P. falciparum to evade mosquito innate immunity by suppressing the HPX2/NOX5
  nitration branch that activates TEP1-dependent complement-like killing.
- Modify broad `GO:0044068` to `GO:0033668`. P47's direct cellular perturbation
  in the 2015 PNAS abstract is suppression of host JNK/caspase-dependent
  apoptosis, not an arbitrary host cellular process.
- Add a proposed `host receptor binding` molecular-function term because the
  2020 P47Rec abstract and UniProt `CC:SUBUNIT` record support direct binding
  between P47 and the Anopheles midgut receptor, but the existing
  `GO:0046789` term requires a host cell surface receptor and P47Rec is
  submicrovillar.
- Add `GO:0009897` as an inferred mature-protein location from direct surface
  display plus the UniProt-curated GPI-anchor signal.

## PANTHER/PAINT follow-up

P47 lacks a PANTHER family despite being a reviewed 6-cysteine surface protein
with direct experimental GO evidence and a mosquito receptor-mediated immune
evasion pathway. A candidate upstream request should classify P47 orthologs in a
Plasmodium 6-cys branch and ask whether surface localization, P47Rec binding,
host receptor binding, and symbiont-mediated suppression of vector innate
immunity are safe to seed at the P. falciparum or Plasmodium-restricted node.
