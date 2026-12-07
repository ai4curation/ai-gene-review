# M1AAP curation notes

- `just fetch-gene PLAF7 M1AAP` created the O96935 GOA/UniProt seed, fetched the
  missing publication caches for PMID:9879894, PMID:12166515, PMID:20591164,
  PMID:21659511 and PMID:33536500, and confirmed that no IBA rows are exported
  for this PLAF7 gene.
- `just paint-losses PLAF7 M1AAP` reported no IRD or IKR losses on the M1AAP
  lineage. M1AAP belongs to PANTHER family PTHR46322, but that fetched family
  metadata is a transient lookup and is intentionally not committed in this
  content PR.
- Two attempts to run `just deep-research-perplexity PLAF7 M1AAP` did not write
  a provider research file. The first attempt exposed that the sparse checkout
  needed `templates/`; after adding that path, the second reported that the
  `perplexity` provider was unavailable and only `claude_code` was configured.
- PMID:9879894, PMID:12166515, PMID:17895246 and PMID:21659511 are abstract-only
  in the local publication cache. Supporting quotes from those records are
  therefore limited to their abstracts.
- The key localization tension is real and spans several primary reports.
  PMID:20591164 routes the p120 precursor through the ER/Golgi and
  parasitophorous vacuole with only marginal p68 delivery to the food vacuole;
  PMID:21659511 reports food-vacuole and nuclear pools; and PMID:33536500
  combines fractionation, endogenous immunofluorescence and live-cell
  fluorogenic substrates to favor a cytosolic location for most functional
  M1AAP.
- The round-1 AI review correctly noted that the submitted review adjudicated
  the cytoplasm-localization controversy without quoting UniProt's explicit
  caution, duplicated the PMID:33536500 cytosol evidence as both a TOO_GENERAL
  cytoplasm row and a NEW cytosol row, used a vacuole-lumen row to cite the
  p68 cytoplasm statement, and leaned on a few overly short or off-target
  quotes. The repair makes the PMID:33536500 cytoplasm row MODIFY to
  GO:0005829, removes the duplicate NEW row, adds PMID:19196988, PMID:21844374
  and PMID:34133730 for structure/substrate coverage, records PMID:21659511's
  food-vacuole argument before keeping those locations non-core, and avoids the
  abstract-only PMID:17895246 for claims its abstract cannot verify.
- The round-2 AI review noted that GO:0043171 peptide catabolic process and
  GO:0016805 dipeptidase activity were both supported by already-cited M1AAP
  evidence but missing from the candidate rows. The repair adds those rows,
  keeps the accepted GO:0006508 rows as true broad proteolysis parents, cites
  Azimzadeh et al.'s membrane-fraction sentence on GO:0020005, and separates the
  p120 parasitophorous-vacuole lumen pool as GO:0020004.
- The round-3 AI review correctly pointed out that the PMID:20591164
  membrane-fraction sentence describes membrane fractions from washed parasite
  pellets, not direct PVM isolation. That supersedes the previous GO:0020005
  reasoning: the PVM row is now retained only as deference to UniProt's
  interpretation of Azimzadeh et al.'s p120 PV-trafficking data, the primary
  paper's saponin-release result carries GO:0020004, and UniProt's CC:CAUTION is
  cited on the nucleus rows rather than on the cytoplasm granularity decision.
- The round-4 AI review identified GO:0042540 hemoglobin catabolic process as a
  supported pathway-level row that is neither an ancestor nor a descendant of
  GO:0043171 or GO:0006508. The repair adds GO:0042540 as a new row and keeps
  GO:0006508 accepted for M1AAP's direct peptide-bond hydrolysis, while noting
  that the sibling PLAF7 APP review laterally MODIFYs the same broad process
  toward hemoglobin and peptide catabolism because it splits APP's food-vacuole
  and cytosolic roles into separate core functions.
- The 16:00 AI review found two remaining action/reason mismatches. The repair
  keeps the direct GO:0004177 aminopeptidase row ACCEPTed while spelling out
  why that parent activity is still informative even though the 1998 paper also
  supports GO:0070006, and it rewrites the nucleus rows to assert positive
  p120-nucleus support from PMID:21659511 and UniProt while still recording the
  stronger 2021 cytosol study as conflicting evidence. It also makes
  GO:0006508 visible in `core_functions`, documents why the dipeptidase row is
  part of the same active-site function rather than a second core function,
  switches the new parasitophorous-vacuole-space row to IDA, records the lack
  of a GO food-vacuole-lumen term, and adds the unresolved schizont/merozoite
  invasion hypothesis as a biology knowledge gap rather than a GO annotation.
- The 19:18 round-6 AI review correctly identified the direct PMID:9879894
  GO:0004177 row as the same case as the merged PLAF7 APP review's direct
  aminopeptidase rows: the generic claim is sound, but the row's own evidence
  supports the exact GO:0070006 metalloaminopeptidase child. The ARBA
  GO:0004177 row remains ACCEPT because its supporting entity does not
  establish zinc dependence. The same repair also brings the APP comparator
  checks into the GO:0042540 and GO:0006508 reasons, clarifies the unpublished
  personal-communication status of the DIGE/LC-MS-MS PV-lumen evidence, and
  distinguishes first-Met endomembrane p120 products from the proposed
  internal-Met nuclear product.
