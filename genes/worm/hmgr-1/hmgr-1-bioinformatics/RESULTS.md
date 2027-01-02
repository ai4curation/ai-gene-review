# Does *C. elegans* HMGR-1 have the HMG-CoA reductase membrane anchor?

## Why this was run

PANTHER PTHR10572 propagates `GO:0005789 endoplasmic reticulum membrane` to
*C. elegans* `hmgr-1` from the Eukaryota node PTN000060347, and the UniProt entry
Q19207 states "Endoplasmic reticulum membrane; Multi-pass membrane protein" from the
RuleBase rule RU361219. Both claims assume the canonical class I architecture: an
N-terminal polytopic membrane region carrying a sterol-sensing domain, a linker, and a
C-terminal cytosolic catalytic domain. Q19207 is only 550 aa, which is about 340
residues shorter than human HMGCR, so the architecture was checked directly.

## Scripts

- `analyze_membrane_domain.py` - offline; reads the UniProt flat files already in this
  repository, computes Kyte-Doolittle mean hydropathy in a 19-residue window, lists the
  segments at or above a mean of 1.6, and separates matched InterPro/Pfam/PROSITE
  signatures into membrane-region and catalytic-domain sets.
  Run: `python3 -I genes/worm/hmgr-1/hmgr-1-bioinformatics/analyze_membrane_domain.py <repo-root>`
- `survey_nematode_hmgr.py` - needs network; asks UniProt for every nematode (taxon
  6231) protein cross-referenced to PTHR10572 and reports length and declared
  transmembrane segments, split into Enoplea and Chromadorea.
  Run: `python3 -I genes/worm/hmgr-1/hmgr-1-bioinformatics/survey_nematode_hmgr.py`

## Result 1: no hydrophobic segment anywhere in the N-terminal half

Run on 2026-12-19 against this checkout (window 19 aa, threshold mean Kyte-Doolittle
>= 1.6):

| protein | acc | len | FT TRANSMEM | hydrophobic segments | of those in 1-400 |
|---|---|---|---|---|---|
| *C. elegans* HMGR-1 | Q19207 | 550 | 0 | 2 | 0 |
| *D. melanogaster* Hmgcr | P14773 | 920 | 7 | 10 | 9 |
| *H. sapiens* HMGCR | P04035 | 888 | 8 | 12 | 11 |
| *S. cerevisiae* Hmg1 | P12683 | 1054 | 8 | 8 | 4 |

The only hydrophobic segments in HMGR-1 are a pair of overlapping windows at residues
467-488 (peak 1.69). That is inside the catalytic region, and each comparator has an
equivalent internal segment near its own C-terminus (Hmgcr 864-885, HMGCR 841-859,
Hmg1 992-1017) that is **not** annotated as a transmembrane helix in any of them. So
HMGR-1's one hydrophobic stretch corresponds to a buried segment of the catalytic fold,
not to a membrane anchor, and the N-terminal region that forms the anchor in the
comparators has no hydrophobic segment at all.

## Result 2: no membrane-region signature

| protein | membrane-region signatures | catalytic-domain signatures |
|---|---|---|
| *C. elegans* HMGR-1 | **none** | IPR002202, IPR004554, IPR009023, IPR009029, IPR023074, IPR023076, PF00368, PS50065 |
| *D. melanogaster* Hmgcr | IPR000731, IPR004816, IPR053958, PF12349, PS50156 | all eight |
| *H. sapiens* HMGCR | IPR000731, IPR004816, IPR053958, PF12349, PS50156 | all eight |
| *S. cerevisiae* Hmg1 | IPR000731, IPR053958, PF12349, PS50156 | all eight |

HMGR-1 matches the full catalytic-domain signature set, including the class I/II family
signature, the conserved site and both substrate- and NAD(P)-binding superfamilies, so
the catalytic domain is intact and complete. It matches no sterol-sensing-domain
signature and not the metazoan HMG-CoA reductase family signature IPR004816, which spans
the membrane region.

## Result 3: the architecture is clade-wide, so this is not a gene-model artefact

UniProt query `(taxonomy_id:6231) AND (xref:panther-PTHR10572)`, fetched 2026-12-19,
166 entries:

| clade | entries | with >= 1 TRANSMEM | length range |
|---|---|---|---|
| Chromadorea and unplaced | 131 | 1 | 70-1042 aa |
| Enoplea (*Trichinella*, *Trichuris*) | 35 | 24 | 64-1192 aa |

Every full-length *Trichinella* and *Trichuris* entry carries 3-7 transmembrane segments
and runs 670-1192 aa (for example *T. spiralis* A0A0V1BS58, 1174 aa, 6 TM; *T. papuae*
A0A0V1MXQ1, 807 aa, 7 TM by Phobius). Across Chromadorea - *Caenorhabditis* (ten species,
514-562 aa except *C. auriculariae* at 675), the strongylids (*Haemonchus* 549,
*Ancylostoma* 553, *Cylicocyclus* 549), the filarial worms (*Brugia* 577, *Loa loa* 582,
*Onchocerca volvulus* and *O. ochengi* 583), *Enterobius* 548, *Ascaris suum* 633 and the
plant-parasitic *Meloidogyne*, *Globodera* and *Heterodera* (531-842) - no entry has a
transmembrane segment at all, whatever its length. The one Chromadorea entry with a
TRANSMEM call is a 346-aa *C. tropicalis* fragment (A0A1I7TPP5), too short to be a
complete protein.

Ten independently sequenced *Caenorhabditis* genomes, plus two dozen other
Chromadorea genomes, therefore give the same short, anchor-less protein. A truncated
*C. elegans* F08F8.2 gene model is not a plausible explanation, so no
`gene_model_issues` entry is warranted. The simplest reading is that the N-terminal
membrane and sterol-sensing region was lost on the branch leading to Chromadorea, after
the split from the Enoplea, which retain it.

## Limitations

- Kyte-Doolittle is a first-pass hydropathy measure, not a topology predictor. It is used
  here only for a presence/absence contrast against three proteins whose membrane regions
  are annotated, and the thresholds are stated in the script rather than tuned.
- The absence of a UniProt TRANSMEM feature is weaker evidence than its presence, and the
  features on unreviewed entries are predictions (Phobius, or positions carried by the
  RuleBase rule), not experimental topology. The argument rests on the agreement of three
  independent signals - no hydrophobic window, no membrane-region signature, length - and
  on the clade pattern, not on any one of them.
- No experiment has localised HMGR-1 in *C. elegans*. This analysis shows the protein is
  not a polytopic membrane protein; it does not show where it is. Peripheral association
  with a membrane through a partner is not excluded, and is the reason the review does not
  assert a replacement location.
- Entry sets and predicted features change between UniProt releases, so re-running
  `survey_nematode_hmgr.py` will not reproduce the table above verbatim.
