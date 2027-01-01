# ECE1 notes

## Manual literature synthesis

`ECE1` encodes a secreted hypha-associated precursor with no PANTHER family in
the reviewed UniProt record and no PAINT IBA rows in the GOA seed. Kex2/Kex1
processing releases eight peptides; Ece1-III is the 31-residue amphipathic
peptide candidalysin, the dominant ECE1-encoded toxin supported by direct
genetic, synthetic-peptide and mass-spectrometry evidence
[source: PMID:27027296 "This secreted toxin directly damages epithelial membranes"].

Moyes et al. is the anchor paper for the core GO annotations. The study showed
that `ece1` null strains retain adhesion and invasion phenotypes but lose
epithelial damage and p-MKP1/c-Fos danger signaling, and that Ece1-III is the
secreted peptide that permeabilizes membranes and restores mucosal infection.
The same paper supports the extracellular and host-plasma-membrane locations for
the mature toxin [source: PMID:27027296 "Ece1-III was the only peptide detected in the presence of epithelial cells"].

Richardson et al. extended candidalysin from a single C. albicans toxin to a
small Candida peptide-toxin family. It remains useful for C. albicans because
the paper used C. albicans candidalysin as the reference peptide and directly
compared membrane binding, epithelial damage, calcium influx and signaling
against the C. dubliniensis and C. tropicalis orthologous toxins
[source: PMID:35073742 "all three toxins are alpha-helical and amphipathic"].

Lin et al. identified sulfated glycosaminoglycans as host epithelial cell
targets. The host CRISPR screen found that GAG biosynthetic genes control
susceptibility to candidalysin, and direct biophysical assays showed that
candidalysin binds sulfated GAGs [source: PMID:39285260 "candidalysin binds to sulfated GAGs"].

The hemolysis, brain-immune and gut-commensalism annotations are real but sit
downstream of the same membrane-active peptide. Mogavero et al. showed that
deleting all of `ECE1` or just the P3/candidalysin coding segment abolishes
RBC lysis; Wu et al. placed candidalysin in a microglial CD11b recognition
pathway during mouse cerebral mycosis; and Liang et al. showed that
candidalysin improves C. albicans gut colonization fitness in hosts with live
gut bacteria [source: PMID:36548771 "Both ece1 mutant strains"], [source: PMID:37819761 "disruption of candidalysin recognition through CD11b markedly prolongs"],
[source: PMID:38448595 "promotes the establishment of colonization"].

The 2015 live-cell shaving and 2021 hyphal-secretome rows appear to come from
proteomics tables not exposed in the cached full text. I accepted the
extracellular-region rows but left the 2015 hyphal-cell-wall row undecided
because CGD curated it from a primary paper whose cached text lacks the
supplemental ECE1 peptide table; the claim remains plausible for a secreted
hyphal precursor.

The IntAct `GO:0005515` row from Zhang et al. is an otherwise reasonable
interaction record: the paper screened all eight Ece1 peptides against a human
ORFeome and validated CCNH/cyclin H interactions for Ece1-II, candidalysin,
Ece1-IV and Ece1-V. It should still be removed because bare protein binding is
uninformative in GO review unless a narrower molecular function can be curated
[source: PMID:38413612 "a high-throughput enhanced yeast two-hybrid (HT-eY2H) screen"].

UniProt also records precursor-level biofilm stimulation from Nobile et al.
PMID:16839200 and candidalysin polymerization into membrane pores from
PMID:36173096. I did not add a biofilm GO term without reading the primary
biofilm paper, and left `GO:0140911` pore-forming activity as a suggested
question because the current CGD row already captures candidalysin as a membrane
destabilizing toxin.
