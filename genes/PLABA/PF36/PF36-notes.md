# P. berghei P36 / PBS36 notes

## Working summary

P36 is a reviewed P. berghei 6-cys protein on the sporozoite surface. The
current GOA file has only two UniProtKB-SubCell rows, `GO:0005886` plasma
membrane and `GO:0009986` cell surface.

The key experimental paper is Ishino et al. 2005 [PMID:16313615]. The cached
record is abstract-only, but the abstract is enough for the main biology: it
states that Pbs36p and Pbs36 are Plasmodium 6-cys-domain proteins, that both
are specifically produced in liver-infective sporozoites, that disrupting the
corresponding genes nearly abolished mammalian-host infectivity, and that the
mutants traversed hepatocytes continuously instead of committing to infection.

The 2012 Ploemen et al. double-mutant paper [PMID:23227206] is also
abstract-only in this checkout. Its abstract reports that p52/p36-null
sporozoites usually abort soon after hepatocyte invasion, probably because they
lack a parasitophorous vacuole membrane. Because a minority of p52/p36-null
parasites can complete liver-stage development, P36/P52 are not simple entry
factors.

## Curation decisions

- Accept the two existing IEA SubCell rows. They trace to Swiss-Prot's
  subcellular-location statement, not to a DR GO cross-reference; the primary
  abstracts available here do not include a P36 localization experiment, but
  the curated surface statement is plausible for a secretory 6-cys
  liver-infective sporozoite protein.
- Do not add `GO:0046718` symbiont entry into host cell. P36/P52 mark the
  poorly defined commitment to productive infection rather than simple
  breaching of the hepatocyte plasma membrane.
- Do not add `GO:0009897` external side of plasma membrane for P36. Unlike P52,
  the Q4Z4D1 record has no GPI-anchor feature, and the current evidence stops
  at "cell surface".

