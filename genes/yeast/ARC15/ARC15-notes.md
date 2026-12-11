# Curation Notes for *Saccharomyces cerevisiae* `ARC15` (`UniProtKB:P40518`)

## 1. Identity, Phylogeny, and Sequence Conservation
- **Gene / Protein**: *Saccharomyces cerevisiae* S288C `ARC15` (*Actin-related protein 2/3 complex subunit 5*, systematic name `YIL062C`; `SGD:S000001324`, `UniProtKB:P40518`, 154 aa, sequence version 1). Experimental PAINT seed (`SGD:S000001324`) for `GO:0005885` (`Arp2/3 protein complex`) and `GO:0030674` (`protein-macromolecule adaptor activity`) at Eukaryota root `PANTHER:PTN000291131`.
- **PANTHER Subfamily**: `PANTHER:PTHR12644:SF0` (single-copy budding yeast ortholog). Note that walled budding yeast cells lack crawling whole-cell migration (`GO:0016477`, which PAINT rightly restricts to Eumetazoa `PANTHER:PTN000974138`), and instead deploy Arp2/3-nucleated branched actin networks at endocytic cortical actin patches and for actin-driven mitochondrial motility.
- **Residue Coordinates** (verified on canonical `UniProtKB:P40518` 154 aa):
  - Retains the conserved C-terminal ARPC4/Arc19p-docking alpha-helical bundle aromatic residues **Tyr111** (homologous to human `ARPC5` Tyr109) and **Trp131** (homologous to human `ARPC5` Trp128), plus C-terminal **Thr142** (`MOD_RES 142 Phosphothreonine` in `UniProtKB:P40518`).

## 2. Primary *S. cerevisiae* Experimental Literature
- **Purification of Yeast Arp2/3 Complex & Cortical Actin Patch Motility (`PMID:9210376`)**:
  - Winter et al. 1997 [PMID:9210376] purified the native *S. cerevisiae* Arp2/3 complex, identified `Arc15p` alongside `Arp2p`, `Arp3p`, `Arc35p`, `Arc19p`, and `Arc18p` by mass peptide mapping (`IDA` for `GO:0005885`), and showed that the complex localizes to cortical actin patches and is required in vivo for their motility and structural integrity.
- **Genetic Dissection & Subunit-Tethering Role of `Arc15p` (`PMID:10377407`)**:
  - Winter, Choe & Li 1999 [PMID:10377407] deleted individual yeast Arp2/3 subunit genes and dissected complex assembly by immunoprecipitation and gel filtration, demonstrating two foundational properties of `ARC15`: (1) `arc15` null mutants suffer severe spore lethality, poor colony growth, and loss/depolarization of cortical actin patches (`IMP` for `GO:0044396`); and (2) structurally, whereas `Arc35p` (`ARPC2`) and `Arc19p` (`ARPC4`) form the central scaffold, **`Arc15p` is specifically required to tether `Arp2p` and `Arc40p` (`ARPC1`), but not other subunits, to the complex** (`IMP` for `GO:0030674`, which seeds PAINT `PTN000291131`).
- **WASP/Las17p VCA Activation via `Arc40p` in Intact Yeast Arp2/3 (`PMID:15485833`)**:
  - Pan et al. 2004 [PMID:15485833] purified intact seven-subunit yeast Arp2/3 complexes (containing `Arc15p` and `Arc40p`) and showed that `Arc40p` mediates VCA activator binding to stimulate Arp2/3-mediated cortical actin filament nucleation.
- **Actin-Based Mitochondrial Motility and Inheritance (`PMID:11248049`)**:
  - Boldogh et al. 2001 [PMID:11248049] demonstrated that `Arp2p` and `Arc15p` associate tightly with isolated yeast mitochondria and that `arc15` mutant cells show decreased mitochondrial movement velocities, loss of directed movement toward the bud, and mitochondrial morphology/inheritance defects (`IMP` for `GO:0000001`).
- **Critical Evaluation of High-Throughput RIP-Chip `mRNA binding` Claim (`PMID:20844764`)**:
  - Tsvetanova et al. 2010 [PMID:20844764] screened TAP-tagged yeast proteins by RNA co-immunoprecipitation / microarray (`RIP-Chip`) and reported that `Arc15p` co-purified with *LAS17* mRNA and 10 other actin-patch mRNAs (`IDA` for `GO:0003729` `mRNA binding`). Because `Arc15p` is a 16 kDa alpha-helical Arp2/3 subunit lacking any RNA-binding motif, co-purification with mRNAs encoding fellow actin-patch proteins (*LAS17*) in detergent lysates likely reflects indirect cotranslational/polysomal or cortical-patch ribonucleoprotein association rather than direct mRNA binding by `Arc15p` itself; marked `MARK_AS_OVER_ANNOTATED`.

## 3. Audit of SGD Curated Gene Description (`ARC15-deep-research-sgd.md`)
- **Text Audited** (`SGD:S000001324`, `MOD_provided_gene_description`):
  > "Subunit of the ARP2/3 complex; ARP2/3 is required for the motility and integrity of cortical actin patches; has mRNA binding activity"
- **Defects Recorded (`DISPUTED`)**:
  1. `WRONG_STATEMENT` (`requested_change: CHECK`, `asserted_value: "has mRNA binding activity"`): Elevates an unvalidated proteome-wide RIP-Chip co-purification hit [PMID:20844764] to a headline molecular function of a non-RBD cytoskeletal subunit.
  2. `MISSING_STATEMENT` (`requested_change: ADD`, `asserted_value: SGD:S000001324`): Omits `Arc15p`'s defining subunit-specific structural role tethering `Arp2p` and `Arc40p` to the yeast Arp2/3 complex [PMID:10377407] as well as its experimentally established role in actin-driven mitochondrial motility and inheritance [PMID:11248049].

## 4. Harmonization of Annotation Decisions
- **Accepted Core Terms**: `GO:0005885` (`Arp2/3 protein complex`, IBA/2x IDA/IEA/IPI), `GO:0034314` (`Arp2/3 complex-mediated actin nucleation`, IBA/IEA/NAS), `GO:0030479` (`actin cortical patch`, IEA), `GO:0015629` (`actin cytoskeleton`, IEA/NAS), plus `NEW` `GO:0005200` (`structural constituent of cytoskeleton`, `enables`, IMP [PMID:10377407]) and `NEW` `GO:0051015` (`actin filament binding`, `contributes_to`, `IC` from `GO:0005885` and `GO:0034314` supported by `delta-arc15` complex purification [PMID:10377407] and holo-complex subunit reconstitution [PMID:11741539]).
- **Modified (`MODIFY`)**: `GO:0045010` (`actin nucleation`, NAS [PMID:15485833]) -> `MODIFY` to `GO:0034314` (`Arp2/3 complex-mediated actin nucleation`), because Pan et al. 2004 [PMID:15485833] specifically characterizes nucleation by the yeast Arp2/3 complex (and `GO:0034314` is already asserted from the same paper).
- **Kept as Non-Core**: `GO:0030674` (`protein-macromolecule adaptor activity`, IBA & IMP [PMID:10377407]), `GO:0030863` (`cortical cytoskeleton`, IBA), `GO:0044396` (`actin cortical patch organization`, IMP [PMID:10377407]), `GO:0000001` (`mitochondrion inheritance`, IMP [PMID:11248049]), and `GO:0030833` (`regulation of actin filament polymerization`, IEA).
- **Marked `TOO_GENERAL`**: `GO:0030036` (`actin cytoskeleton organization`, IEA, entailed by accepted `GO:0034314` `Arp2/3 complex-mediated actin nucleation` and `GO:0044396` `actin cortical patch organization`).
- **Over-Annotated**: `GO:0003729` (`mRNA binding`, IDA [PMID:20844764]) -> `MARK_AS_OVER_ANNOTATED`.
