# GAP45 notes

GAP45 (Q8I5I8, PF3D7_1222700) is a 204 aa P. falciparum 3D7
glideosome-associated protein. UniProt has no PANTHER cross-reference for
Q8I5I8, so there is no PTN family from which PAINT could propagate inner
membrane complex, glideosome, adaptor-activity, or invasion annotations.

Deep research was attempted with the Falcon recipe and a Perplexity-lite
fallback, but neither external provider was available in this environment. The
review is therefore manual, based on cached GOA/UniProt records and cached
PubMed records.

## Literature

- Baum et al. 2006 identified PfGAP45 in the conserved merozoite glideosome
  motor complex [source: PMID:16321976 "homologues of the key proteins that make up the motor complex"]. The cached publication is abstract-only, so the review
  uses the abstract plus the curated UniProt SUBUNIT and SUBCELLULAR LOCATION
  comments for the GOA rows assigned from this paper.
- Rees-Channer et al. 2006 showed that GAP45 is N-myristoylated and
  palmitoylated in merozoites [source: file:PLAF7/GAP45/GAP45-uniprot.txt "N-myristoylated by NMT"] (UniProt CC:PTM) [source: file:PLAF7/GAP45/GAP45-uniprot.txt "Palmitoylated"]. PMID:16750579 is abstract-only in the cache and has no
  scientific abstract body, so no direct methods or results were quoted from it.
- Green et al. 2008 showed that PfCDPK1 phosphorylates GAP45 in vitro and that
  GAP45 is phosphorylated in schizonts [source: PMID:18768477 "Both MTIP and GAP45 were efficiently phosphorylated by CDPK1"].
- Jones et al. 2009 found that staurosporine changes PfGAP45 isoform
  distribution and disrupts the glideosome, while cADPR-mediated calcium release
  regulates invasion without changing GAP45 phosphorylation or glideosome
  association [source: PMID:19576251 "staurosporine, affects both PfGAP45 isoform distribution and the integrity of the glideosome complex"]. The cached
  publication is abstract-only.
- Ridzuan et al. 2012 showed by internally tagged GAP45 that full-length GAP45
  reaches the developing IMC in early schizogony and remains there until
  merozoite release [source: PMID:22479457 "full length GAP45 labelled internally with GFP is assembled into the motor complex"]. Full-length GAP45 and an N-terminal
  deletion both co-immunoprecipitated MyoA, MTIP and GAP50, whereas the first 29
  residues alone went to the parasite plasma membrane rather than the IMC.
- Thomas et al. 2012 showed that PfPKB and PfCDPK1 phosphorylate GAP45 at
  S89, S103 and S149 and that those sites are dispensable for localization and
  glideosome association [source: PMID:22558243 "The localization of PfGAP45 and its association may be independent of the phosphorylation of these sites"]. The
  cached publication is abstract-only.
- Green et al. 2017 used MyoA-GFP immunoprecipitation and mass spectrometry to
  show that the Plasmodium glideosome contains GAP40 and ELC as well as GAP45,
  GAP50, MTIP and MyoA [source: PMID:28893907 "the complex included GAP40, an additional myosin light chain designated essential light chain (ELC)"].
- Perrin et al. 2018 conditionally excised P. falciparum GAP45 with DiCre and
  found that MyoA and MTIP levels were strongly reduced, intracellular merozoite
  IMC morphology was still normal by TEM, egress proceeded, and released
  merozoites bound erythrocytes but did not deform or invade them
  [source: PMID:29970464 "Our results confirm the essential nature of GAP45 for invasion"].

## Curation decisions

- The three `GO:0005515 protein binding` rows are removed under the
  protein-binding policy. The interaction evidence itself is real and is captured
  as glideosome membership plus a new `GO:0043495 protein-membrane adaptor
  activity` row.
- The IMC and glideosome rows are accepted. GAP45 is a defining component of the
  P. falciparum glideosome and localizes to the IMC as the motor complex
  assembles in schizonts.
- `GO:0019898 extrinsic component of membrane` is accepted because it captures
  the peripheral, lipid-anchored and protein-tethered nature of GAP45 at the
  IMC/plasma-membrane interface.
- The `GO:0033644 host cell membrane` row is marked as over-annotated pending a
  GeneDB curator check of the Baum 2006 full text. GAP45 reaches the
  merozoite-erythrocyte interface during invasion, but it remains on the
  parasite side of the glideosome rather than becoming a host erythrocyte
  membrane protein.
- The review adds `GO:0085017 entry into host cell by a symbiont-containing
  vacuole` from the conditional deletion phenotype: GAP45-depleted merozoites
  egress and attach but fail to deform or invade erythrocytes.

## PANTHER and PAINT follow-up

Q8I5I8 has InterPro `IPR063210` and Pfam `PF29346` but no PANTHER family in the
current UniProt record. A useful upstream request would be to classify the
Plasmodium GAP45 proteins into a PANTHER family and seed the experimentally
supported ancestral node for `GO:0160055 glideosome`, `GO:0070258 inner
membrane pellicle complex`, `GO:0043495 protein-membrane adaptor activity`, and
`GO:0085017 entry into host cell by a symbiont-containing vacuole`.
