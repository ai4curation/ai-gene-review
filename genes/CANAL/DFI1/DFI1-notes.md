# DFI1 curation notes

## Literature synthesis

- Zucchi, Davis and Kumamoto 2010 renamed orf19.7084 as DFI1 and showed that
  Dfi1 is a glycosylated integral plasma-membrane protein with a wall-linked
  subpopulation. Functional C-terminal GFP/HA/TAP tags localized to the cell
  perimeter and septum, fractionated as integral membrane proteins, and were
  released from purified cell walls by beta-1,3-glucanase or PNGase F. The dfi1
  null and the G273L/G277L transmembrane-motif mutant had reduced Cek1
  phosphorylation and agar invasion.
- The same Zucchi paper reports a dfi1 null defect in agar adherence but also
  states that the null mutant adhered to polystyrene and germinated normally in
  biofilm-forming conditions. That supports treating the GO:0007155 cell
  adhesion row as an over-annotation of an agar-invasion phenotype rather than
  as a broad cell-adhesion function.
- Zucchi et al. also found that dfi1 null mutants are hypersensitive to
  caspofungin, Congo Red and Calcofluor White, while the signaling-dead
  dfi1G273,277L mutant remained drug-resistant and the pcz6 CPP1/cpp1 bypass
  restored invasion without rescuing cell-wall-drug sensitivity. This separates
  the wall-maintenance output from the matrix-dependent Cek1/invasion output.
- Davis, Zucchi and Kumamoto 2013 showed that the Dfi1 C-terminal tail binds
  calmodulin in vitro. RKAA and WWQQ changes in the predicted 1-5-8-14
  calmodulin-binding motif reduced or abolished calmodulin binding, and
  full-length alleles carrying those changes reduced invasive filamentation and
  Cek1 activation on agar. Calcium ionophore A23187 also activated Cek1 in a
  Dfi1-dependent manner.
- Herwald et al. 2017 used deletion and replacement constructs to show that
  mature Dfi1 contains N- and C-terminal transmembrane domains. Deleting either
  transmembrane segment still allowed some membrane-integrated Dfi1, whereas
  deleting both yielded a soluble diffusely intracellular protein.
- Cabezon et al. 2009 is cached as abstract-only. CGD cites it for a DFI1
  plasma-membrane IDA row, presumably from the proteomics table; the cached
  abstract describes the plasma-membrane subproteomics workflow and the number
  of identified proteins but does not itself name DFI1.

## GO implications

- `GO:0000165 MAPK cascade` should be refined to
  `GO:0043410 positive regulation of MAPK cascade`: Dfi1 promotes Cek1
  phosphorylation but is not itself a MAPK-cascade kinase.
- `GO:0005516 calmodulin binding`, `GO:0019722 calcium-mediated signaling` and
  `GO:0036267 invasive filamentous growth` are the core functional rows from
  Davis et al. 2013.
- `GO:0005886 plasma membrane` is the core component. The observed cell-septum
  signal is real but no septum-specific Dfi1 mechanism is known.
- Add `GO:0009277 fungal-type cell wall` as a proposed direct localization
  because a Dfi1 subpopulation remains wall-linked after detergent extraction
  and is released from isolated cell walls by enzymatic digestion.
- Do not add `GO:0031505 fungal-type cell wall organization` from the
  caspofungin, Congo Red and Calcofluor White hypersensitivity phenotypes
  alone. The phenotypes show that Dfi1 is required for cell-wall integrity, but
  not that it directly builds or reorganizes the wall.
