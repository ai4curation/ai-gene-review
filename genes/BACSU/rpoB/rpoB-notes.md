# rpoB (B. subtilis 168) notes

## 2026-11-13 annotation review

Reviewed every GOA row against the UniProt record (experimental CC statements,
ECO:0000269) and the cached publications for each cited PMID. No deep-research
provider report was generated for this gene; claims rest on UniProt and the
cached papers.

Cross-subunit policy, applied identically to rpoA, rpoB, rpoC and rpoZ in
E. coli K-12 and P. putida KT2440 (see projects/PROTEIN_COMPLEX_FUNCTIONS.md):

- DNA-directed RNA polymerase activity (GO:0003899) is a core function only of
  the beta and beta-prime active-centre subunits, recorded with contribution
  semantics because neither is active alone. On alpha and omega the
  complex-level activity is MARK_AS_OVER_ANNOTATED. GO:0034062 on beta/beta' is
  MODIFY to the specific GO:0003899.
- Alpha's core function is protein dimerization (assembly platform); omega's is
  bacterial-type RNA polymerase core enzyme binding (latching beta-prime).
- ComplexPortal holoenzyme rows: complex membership (GO:0000345) and
  transcription initiation are accepted (omega initiation kept as non-core).
  Regulon-level physiology (iron homeostasis, heat response, nitrate
  assimilation, motility, flagellum assembly, biofilm, envelope stress) and
  regulation of initiation are MARK_AS_OVER_ANNOTATED: the specificity in each
  cited paper belongs to a sigma factor or regulator
  [source: PMID:28666008 "The promoter selectivity of Escherichia coli RNA polymerase (RNAP) is determined by the sigma subunit."].
  GO:0008023 (a factor complex that acts on RNAP) is over-annotated for an RNAP
  subunit. Antitermination is kept as non-core: RNAP is part of the processive
  antitermination complex [source: PMID:28452979 "render elongating RNA polymerase termination-resistant"].
- Bare protein binding rows are removed under the protein-binding policy.
- Membrane (HDA, blue-native complexome) is over-annotated; RNAP has no
  membrane anchor.

B. subtilis specifics: the GOA set is smaller (no ComplexPortal block), but
UniProt contributes EXP rows for 5'-3' RNA polymerase activity from whole-enzyme
assays (PMID:18289874, PMID:33339820). These follow the same policy: MODIFY to
GO:0003899 on beta/beta-prime, MARK_AS_OVER_ANNOTATED on alpha/omega. Omega is
dispensable for activity in B. subtilis
[source: PMID:18289874 "In transcription time-course assays all of the recombinant enzymes exhibited identical activity to native RNAP."].
The B. subtilis core also carries the Firmicutes-specific delta (rpoE) and
epsilon (rpoY/ykzG) subunits, which lie outside the conserved bacterial core
module.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)
- Generated `rpoB-phylo.yaml`: `BACSU/rpoB` (`PTN000466096`, `PTHR20856:SF20`, 1193 aa) sits 8 speciation steps below family-root `PTN000465875` (`SPECIATION` at `LUCA`, 498 leaves in 141 species across 11 subfamilies, path length 0.928) and 7 speciation steps below `PTN000466095` (`SPECIATION` at `Eubacteria`, 34 leaves, path length 0.662) across 0 duplications. All 4 IBD rows are assessed `SOUND` in `PTHR20856-review.yaml`.
- `GO:0000345` (`cytosolic DNA-directed RNA polymerase complex`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000466095`) and `GO:0006352` (`DNA-templated transcription initiation`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000466095`): both seeded by 1:1 bacterial ortholog `UniProtKB:P0A8V2` (`ECOLI rpoB`, tree distance 0.981, 54% identity over 804 aligned cols, 67% target coverage).
- `GO:0003899` (`DNA-directed RNA polymerase activity` with `contributes_to`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000465875`) and `GO:0006354` (`DNA-templated transcription elongation`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000465875`): seeded by eukaryotic Pol I/II/III orthologs across 2 later eukaryotic duplications (`PTN000465876`, outside which bacterial `rpoB` sits; nearest `PomBase:SPAC23G3.01` 27% identity and `UniProtKB:P30876` 28% identity over 864–865 aligned cols, 72% target coverage).
