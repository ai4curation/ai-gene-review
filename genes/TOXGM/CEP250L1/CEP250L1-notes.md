# CEP250L1 notes

- `just deep-research-falcon TOXGM CEP250L1 --fallback perplexity-lite`
  failed because the checkout only exposed the `claude_code` deep-research
  provider; these notes therefore record a manual literature review rather than
  a provider-authored `CEP250L1-deep-research-*.md` file.
- `just fetch-gene TOXGM S8F3G6 --alias CEP250L1` seeded one GOA row, a broad
  UniProtKB-SubCell centrosome mapping. The fetched UniProt record had no
  PANTHER family, so there was no family tree or PAINT node to inspect for a
  missing terminal TOXGM IBA.
- Suvorova et al. discovered the bipartite T. gondii centrosome and identified
  TGME49_290620 as a CEP250-related centrosomal protein with a single central
  coiled-coil domain, which they named TgCEP250-L1 [source: PMID:25734885 "The distinguishing structural feature of this CEP250-related factor was a single coiled-coil domain that spanned a central 800 residues within the large 2663 amino acid protein"].
- The same paper localized TgCEP250-L1 to the centrosome inner core, a
  TgCentrin1-negative perinuclear core distinct from the outer core
  [source: PMID:25734885 "The TgCentrin1-associated protein core was named the outer core because it was always distal to the tachyzoite nucleus (Fig. 3A), while an inner core (protein complex with immediate perinuclear orientation) lacking TgCentrin1 harbored proteins TgCEP250myc and TgCEP250-L1HA"].
- Chen and Gubbels used TgCep250L1-HA as an inner-core marker while studying
  the related TgCep250 protein; this confirms the marker value but does not
  directly test TgCep250L1 function [source: PMID:30865554 "During the G1 phase of the cell cycle, TgCep250-YFP is closely associated with the centrosomal inner core (highlighted by TgCep250L1), whereas during cytokinesis, we observed four TgCep250-YFP foci"].
- Tomasina et al. produced an auxin-inducible TgCep250L1-mAID-3HA strain and
  verified both centrosome localization and rapid depletion [source: PMID:36069445 "Degradation of TgCep250L1-mAID-HA is rapidly triggered by the exogenous addition of the auxin indole acetic acid (IAA) to the growth media. Protein knockdown is observed by Western blotting (WB) as early as 30 min after IAA addition"].
- TgCep250L1 depletion left daughter-cell scaffold formation, outer-core
  segregation, apicoplast segregation and mitochondrial segregation intact, but
  blocked normal nuclear segregation and displaced nuclei to residual bodies
  [source: PMID:36069445 "We observed that upon depletion of TgCep250L1 parasites exhibit nuclear segregation defects, while forming daughter cells containing other correctly segregated organelles."].
- The direct process call is mitotic spindle assembly: TgCep250L1 cell-cycle
  localization follows the spindle region, and after knockdown the TgEB1 and
  acetylated-tubulin spindle signals are lost in dividing parasites
  [source: PMID:36069445 "Finally, we demonstrated that the spindle marker TgEB1 and acetyl-tubulin are absent upon TgCep250L1’s knockdown in dividing parasites, suggesting that either the formation or the stability of the mitotic spindle is affected."].
