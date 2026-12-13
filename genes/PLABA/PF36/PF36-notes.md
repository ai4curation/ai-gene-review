# P. berghei P36 / PBS36 notes

## Working summary

P36 is a reviewed P. berghei 6-cys protein on the sporozoite surface. The
current GOA file has only two UniProtKB-SubCell rows, `GO:0005886` plasma
membrane and `GO:0009986` cell surface.

Ishino et al. 2005 [PMID:16313615] is abstract-only. The abstract establishes
the main liver-stage biology: Pbs36p and Pbs36 are Plasmodium 6-cys-domain
proteins, disrupting the corresponding genes nearly abolished mammalian-host
infectivity, and the mutants traversed hepatocytes continuously instead of
committing to infection. It does not contain P36 surface-localization evidence.

The 2012 Ploemen et al. double-mutant paper [PMID:23227206] is also
abstract-only in this checkout. Its abstract reports that p52/p36-null
sporozoites usually abort soon after hepatocyte invasion, probably because they
lack a parasitophorous vacuole membrane. Because a minority of p52/p36-null
parasites can complete liver-stage development, P36/P52 are not simple entry
factors.

van Dijk et al. 2010 [PMID:20386715] has full text in
`publications/PMID_20386715.md`. It supersedes the older "specifically produced
in liver-infective sporozoites" framing for P36 by recording that p36 is
transcribed in gametocytes and sporozoites; it disrupts p36 and reports normal
fertilization and mosquito-stage development.

An attempted Perplexity-lite deep-research run failed because that provider is
not configured in this checkout. The curation in this PR is therefore limited
to the Swiss-Prot records and the cached PMID:16313615, PMID:16103357,
PMID:20386715 and PMID:23227206 records. Manual search found later, uncached
work on P36 host-receptor usage and the P36/P52 complex, so the MF knowledge
gap here is intentionally limited to the direct P. berghei activity or complex
left unresolved by the cached local evidence.

## Curation decisions

- Mark `GO:0005886` plasma membrane over-annotated because Q4Z4D1 has no
  anchor feature, no literature attribution for this topology, and no cleaved
  C-terminal propeptide/GPI-anchor pair like the one UniProt predicts for P52.
- Accept `GO:0009986` cell surface on the curated Swiss-Prot surface statement,
  but do not deepen it to external side of plasma membrane because the record
  lacks a GPI-anchor feature.
- Do not add `GO:0046718` symbiont entry into host cell. P36/P52 mark the
  poorly defined commitment to productive infection rather than simple
  breaching of the hepatocyte plasma membrane.
- Do not add `GO:0085017` entry into host cell by a symbiont-containing vacuole.
  The P36/P52 phenotypes suggest defective productive invasion or PVM formation,
  but the participation of P36 in that membrane-remodeling step is still not
  resolved. BP1, RH2b and RIPR are not controlling because their perturbation
  phenotypes directly score erythrocyte invasion, whereas P36/P52's accessible
  local evidence conflicts over whether the block is before entry or after
  hepatocyte infection; PF12 is weaker because it only had localization.
- Do not add `GO:0009897` external side of plasma membrane for P36. Unlike P52,
  the Q4Z4D1 record has no GPI-anchor feature, and the current evidence stops
  at "cell surface".
