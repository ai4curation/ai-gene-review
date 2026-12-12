# RON2 manual notes

Falcon deep research was attempted for `TOXGM RON2`, but the provider was not
available in this checkout and the configured fallback was also unavailable. Per
the campaign instructions, these notes record the manual literature extraction
instead of fabricating a provider-named deep-research file.

## Core literature

- RON2 was originally recovered as the approximately 145 kDa TgAMA1-associated
  protein in Toxoplasma tachyzoites. Alexander et al. showed that AMA1
  immunoprecipitation brings down rhoptry-neck partners rather than generic
  microneme cargo and argued that AMA1 and RON proteins form a conserved
  moving-junction apparatus [PMID:16244709, "We identify here a trio of proteins
  that associate with TgAMA1, at least one of which associates with TgAMA1 at the
  moving junction."].
- Besteiro et al. added RON8 to the RON2/4/5 complex, showed that RON2, RON4,
  RON5 and RON8 all localize to tachyzoite rhoptry necks, and placed the RON
  complex on the host-cell membrane during invasion [PMID:19247437, "the RON
  complex is targeted to the host cell membrane"].
- Lamarque et al. demonstrated that RON2 is inserted into the host-cell membrane
  and mapped the AMA1-binding region near the C terminus; recombinant RON2
  fragments blocked Toxoplasma invasion [PMID:21347343, "RON2 is inserted as an
  integral membrane protein in the host cell"].
- Tyler and Boothroyd endogenously tagged TgRON2, visualized it in rhoptry necks
  and at the moving junction, and showed that D3 and D4 segments on the RON2 C
  terminus bind the TgAMA1 ectodomain [PMID:21347354, "These results demonstrate
  that both GST-D3 and GST-D4 independently and specifically interact with the
  ectodomain of TgAMA1."].
- Tonkin et al. solved a co-structure of TgAMA1 with a RON2 D3 peptide, giving
  structural support to the existing IPI annotation [PMID:21778402, "We have
  determined the structure of TgAMA1 complexed with a RON2 peptide at 1.95
  angstrom resolution."].

## Annotation decisions

- `GO:0020002 host cell plasma membrane` is accepted for all four rows once the
  2009 and 2011 papers are considered together. The 2005 paper identified RON2
  in the AMA1/RON complex but did not itself settle membrane topology.
- `GO:0005576 extracellular region` is over-annotated. RON2 is injected from the
  parasite rhoptry into the host plasma membrane, and the AMA1-binding
  ectodomain remains membrane-tethered rather than soluble in the extracellular
  region.
- `GO:0005737 cytoplasm` is a host-cytosol topology claim. The experimental row
  should be modified to `GO:0030430 host cell cytoplasm`; the electronic SubCell
  row from `SL-0086` should be removed as a wrong-organism mapping.
- `GO:0005515 protein binding` is not wrong, but the row should become
  `GO:0098632 cell-cell adhesion mediator activity`, which captures the direct
  RON2 bridge between the host and parasite plasma membranes.
- Missing from GOA and proposed as `NEW`: `GO:0020008 rhoptry` and
  `GO:0085017 entry into host cell by a symbiont-containing vacuole`.
- GO is also missing the more specific `rhoptry neck` child term that would
  capture the RON storage compartment directly observed in tachyzoites.

## Open points

- D3 is the strong AMA1-binding segment and a clean invasion competitor. D4 also
  binds AMA1 in vitro but was not cleanly separable in invasion assays because
  GST-D4 was toxic to tachyzoites.
- The exact way RON2 tethers AMA1 to RON4/RON5/RON8 on the host cytosolic face
  is still a mechanistic gap.
