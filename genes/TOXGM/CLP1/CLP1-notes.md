# CLP1 curation notes

Deep-research provider status: `just deep-research-falcon TOXGM CLP1 --fallback
perplexity-lite` could not produce a provider report in this checkout. Falcon
and the Perplexity fallback both exited before writing a file because the
provider stack reported only `claude_code` as available. These notes therefore
record the manual synthesis from the Swiss-Prot entry, the two CLP1 primary
papers, and the local PTHR22595 files.

## Identity and localization

- ToxoDB TGME49_293770 / UniProt A0A125YKR8 is reviewed in Swiss-Prot as
  CLP1_TOXGM, a 714-aa signal-peptide precursor with a glycoside hydrolase
  family 19 catalytic domain (`InterPro:IPR000726`, `Pfam:PF00182`) and PANTHER
  family `PTHR22595:SF79`.
- Bando et al. detected HA-tagged CLP1 in bradyzoites and observed partial
  microneme localization in the bradyzoite stage (PMID:38828265).
- Fu et al. confirmed endogenous HA-tagged CLP1 colocalization with the
  microneme marker MIC2 in bradyzoites. A CLP1-Gaussia luciferase reporter was
  secreted after A23187 stimulation, and ultrastructure expansion microscopy
  showed A23187-dependent relocalization from the apical microneme pattern to a
  punctate cyst wall distribution (PMID:39879244).

## Catalytic activity

- The 2025 PNAS paper established CLP1 as an unusual but active GH19
  glycosidase. Full-length recombinant CLP1 had modest activity on colloidal
  chitin, stronger activity on the longer 4-MU-(GlcNAc)3 reporter than on
  4-MU-(GlcNAc)2, and competition by chitopentaose but not cellopentaose. The
  E158A, H169A and E177A GH19 mutants impaired activity, including the unusual
  H169-to-glutamate substitution. In the in vivo complementation series,
  H169/E177 catalytic substitutions failed to rescue daughter cyst formation,
  while a rice chitinase OsChi GH19 domain rescued daughter cyst formation and
  spontaneous cyst rupture (PMID:39879244).
- The GO:0008843 endochitinase activity row from UniProt EC is therefore the
  best available GO activity for the assayed bond preference.
- The broader InterPro2GO GO:0004568 chitinase activity row is true and
  retained as a core MF claim. The two InterPro2GO process rows,
  GO:0006032 chitin catabolic process and GO:0016998 cell wall macromolecule
  catabolic process, over-project the plant/fungal GH19 context. Fu et al. show
  that Toxoplasma and its host both lack a chitin synthase and interpret the
  measured chitinase substrates as proxies for an unresolved endogenous
  cyst-wall glycan.

## Cyst wall function

- Delta-clp1 bradyzoite cysts had thicker, more rigid walls and produced fewer
  daughter cysts under alkaline in vitro differentiation. They also changed the
  WGA-reactive glycoprotein profile of purified cyst wall fractions and altered
  the wall/matrix localization of the candidate CLP1-modulated proteins GRA56
  and KRUF4 (PMID:39879244).
- CLP1 loss impaired export of the bradyzoite virulence effectors TgIST and
  TgNSM to the host nucleus and caused loss of brain cysts by 6 weeks
  post-infection in mice (PMID:39879244).
- Bando et al. reported that CLP1 knockout bradyzoites made apparently intact
  cyst walls but failed to reactivate efficiently in vitro after alkaline
  stress was removed (PMID:38828265). Fu et al. saw reduced spontaneous
  excystation and cyst turnover, but ex vivo delta-clp1 bradyzoites that had
  already been liberated from cysts reactivated normally after pepsin
  treatment. The synthesis used in the review is therefore cyst-wall remodeling
  and turnover, not a direct tachyzoite-stage growth or invasion role.

## PAINT and ontology follow-up

- `interpro/panther/PTHR22595/PTHR22595-paint.tsv` currently has two IBD rows,
  and both are scoped to green plants: GO:0050832 defense response to fungus on
  `taxon:3398`, and GO:0004568 chitinase activity on `taxon:3193`.
- CLP1 is therefore not a missed Toxoplasma export of an existing
  apicomplexan IBD node; any future PAINT propagation requires T. gondii leaf
  coverage plus a coccidian GH19 branch decision.
- GO:0020003 symbiont-containing vacuole is the existing cellular-component
  parent that covers the Toxoplasma bradyzoite cyst wall, GO still lacks a
  precise Toxoplasma tissue cyst wall child, and GO:0006517 protein
  deglycosylation is the existing biological-process term that best fits
  CLP1's glycoprotein trimming until the native cyst-wall substrate is
  identified.
