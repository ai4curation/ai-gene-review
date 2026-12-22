# AFR1 manual deep research

Provider deep research was attempted after the round-3 review pointed out that
`just deep-research-claude-code` was available in `project.justfile`, but the
available providers could not complete in this checkout:

- `just deep-research CRYN9 AFR1 --provider perplexity` was not usable because
  the local deep-research client exposed only `claude_code`.
- `just deep-research-claude-code CRYN9 AFR1` reached the `claude_code`
  provider but failed with "Not logged in".
- `just deep-research-codex CRYN9 AFR1` targeted the `cyberian` provider and
  failed because only `claude_code` was available.

The following primary AFR1 papers were then verified by PMID and fetched into
`publications/`. All three local caches are abstract-only, so the review uses
only claims present in those abstracts.

## Founding azole-resistance paper

Posteraro et al. 2003, PMID:12519188, used a cDNA subtraction library comparing
the fluconazole-resistant BPY22.17 mutant with the susceptible BPY22 parent,
isolated the overexpressed full ABC-transporter gene as `CnAFR1`, and showed
that disrupting `CnAFR1` in BPY22.17 increased fluconazole susceptibility while
reintroducing the gene restored resistance. This paper establishes AFR1 as the
original C. neoformans fluconazole-resistance ABC pump, although the local
abstract does not report an in vitro ATP-dependent transport assay.

## Mouse fluconazole-response and virulence paper

Sanguinetti et al. 2006, PMID:16428784, tested the BPY22 wild type, the BPY444
`afr1` disruption mutant and the BPY445 AFR1-overexpression strain in a mouse
model. Fluconazole prolonged survival and lowered tissue burdens for BPY22 and
BPY444 infections but not for BPY445 infections; BPY445 was also more virulent
than BPY22 after inhalational or intravenous inoculation and had enhanced
intracellular survival in macrophages. These phenotypes show that AFR1
expression changes in vivo fluconazole response and host-cell survival, but do
not by themselves prove that the Afr1 transporter directly executes a
phagocyte-interaction GO process.

## Microglia phagosome paper

Orsi et al. 2009, PMID:19220870, compared the same BPY22-derived AFR1 phenotype
series in microglia. The AFR1-overexpressing strain resisted
microglia-mediated anticryptococcal activity, and its phagosomes had reduced
acidification and delayed maturation even though the wild type, `afr1` mutant
and overexpression strains were phagocytosed to a similar extent. This is strong
host-interaction biology for the top-level AFR1 summary and follow-up
questions, but it remains downstream of efflux-pump overexpression and should
not become a direct new GO biological-process row without a mechanism showing
what Afr1 exports during phagocyte infection.
