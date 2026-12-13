# LPG2 manual literature synthesis

`just deep-research-falcon LEIDO LPG2 --fallback perplexity-lite` could not
produce a provider research file in this workspace because the configured
remote research providers were unavailable. I therefore built the LPG2 review
from the cached primary LPG2 papers and the local UniProt record.

## Key evidence

- PMID:7569927 cloned *L. donovani* `LPG2` by functional complementation of a
  phosphoglycan-defective mutant and identified it as an integral Golgi
  membrane protein implicated in LPG biosynthesis.
- PMID:9013638 showed that sealed *L. donovani* microsomes import GDP-Man, that
  `lpg2` deletion selectively removes GDP-Man uptake while leaving UDP-Gal
  uptake, that adding `LPG2` restores GDP-Man uptake, and that active tagged
  LPG2 localizes to the Golgi apparatus.
- PMID:10684651 expressed LPG2 in mammalian cells and in a Leishmania `lpg2`
  mutant, demonstrating GDP-Man, GDP-Ara and GDP-Fuc uptake and GMP antiport.
- PMID:15542612 purified epitope-tagged *L. donovani* LPG2 and reconstituted
  GDP-Man uptake in proteoliposomes, showing that LPG2 itself is sufficient for
  nucleotide-sugar transporter activity.
- PMID:28465349 established an *L. major* requirement for GDP-Fuc and showed
  that high engineered GDP-Fuc is accessible in the secretory pathway, while
  leaving the native essential fucoconjugate unidentified.
- PMID:36394313 deeply profiled *L. major* and found no protein fucosylation or
  fucosylated N-glycans, reinforcing that the native fucosylated acceptor
  remains unresolved.
- PMID:19328787 tested an `lpg2` null mutant in virulent LdBob *L. donovani* and
  found attenuated mouse infection, failure to replicate in macrophages, loss of
  phagolysosomal-fusion delay and increased complement sensitivity.
- PMID:25063865 supports the seeded host Syt XI annotation at the level of
  LPG-dependent exclusion from Leishmania parasitophorous vacuoles, but the
  accessible abstract names LPG and GP63 as the proximal parasite effectors.

## Annotation conclusions

LPG2's core molecular function is Golgi GDP-Man transport. The purified-protein
liposome assay in PMID:15542612 is the decisive IDA evidence for
`GO:0005458 GDP-mannose transmembrane transporter activity`; the microsome and
complementation papers independently show that LPG2 is necessary and sufficient
for the same uptake activity in a cellular membrane context. LPG2 directly
performs `GO:1990570 GDP-mannose transmembrane transport`, and GO currently
lacks an exact `GDP-mannose import into Golgi lumen` child for that process.
LPG2 can also mediate GDP-Fuc uptake in Leishmania microsomes and purified
proteoliposomes, supporting `GO:0005457 GDP-fucose transmembrane transporter
activity` as a secondary biochemical activity rather than as a core function:
GDP-Fuc is genetically required in *L. major* and can enter the secretory
pathway when overproduced, but the native fucosylated acceptor and the native
GDP-Fuc flux through LPG2 remain unresolved. GDP-Ara uptake is supported by the
same assays but currently lacks an exact GO activity term. GDP-Man is the direct
substrate connected to the phosphoglycan-repeat defect.

The generic `GO:0016020 membrane` UniProtKB-SubCell row is true because the
protein has ten predicted transmembrane helices, but it is too general beside
the direct Golgi localization and should not be modified: the UniProt
subcellular-location statement itself only says "Membrane". Add
`GO:0000139 Golgi membrane` as a new inferred component row from direct Golgi
localization and transmembrane topology.

The IMP host-process row from PMID:25063865 should not be a core function of
LPG2. LPG on the parasite surface excludes Syt XI from Leishmania vacuoles, and
LPG2 is required upstream for LPG phosphoglycan synthesis, but LPG2 is a Golgi
nucleotide-sugar transporter rather than a host-vacuole effector.

PANTHER PTHR11132 is a broad and substrate-diverse TPT/sugar-phosphate
transporter family with no local PAINT slice. The experimentally characterized
Leishmania LPG2 branch would be a reasonable candidate for a PAINT placement of
GDP-mannose transmembrane transporter activity once the family is reviewed.
