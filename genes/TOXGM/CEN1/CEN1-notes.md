# CEN1 (Toxoplasma gondii ME49; UniProt A0A125YHX7; TGME49_247230) - curation notes

**Note:** automated deep research was unavailable in this environment. These notes are a
manual literature review built from the UniProt record and primary papers cached in
`publications/`. No `*-deep-research-*.md` file exists for this gene.

## 2026-12-12 - initial review

### Identity and molecular properties

- CEN1 is TgCentrin1, UniProt reviewed accession A0A125YHX7, a 169 aa EF-hand protein
  with four predicted EF-hands.
- Direct in vitro NMR and ITC assays showed that only the N-terminal pair binds calcium:
  [source: PMID:32759683 "TgCEN1 binds two Ca2+ ions through its N-terminal domain composed of EF-1 and EF-2 with high/medium affinity"].
- Biophysical assays showed calcium-dependent self-association:
  [source: PMID:34114596 "the self-assembly process of TgCEN1 depends on different physicochemical factors, including Ca2+ concentration, temperature, and protein concentration"].
- TgCEN1 binds synthetic repeats from the outer-core centrosomal partner TgSFI1:
  [source: PMID:36009009 "Overall, our data indicate that the repeats in TgSFI1 constitute binding sites for TgCEN1"].

### Localization and biological role

- The T. gondii centrosome is bipartite. TgCentrin1 labels the distal outer core, while
  an inner core with CEP250-like proteins sits closer to the nucleus. TgSFI1 is an
  outer-core partner: [source: PMID:25734885 "TgSfi1 (red), exclusively co-localized with TgCentrin1 (green) in the outer centrosomal core"].
- Loss of the outer core through a temperature-sensitive TgSFI1 mutant blocks budding
  and yields amplified inner cores, but the paper perturbed SFI1 rather than CEN1
  directly. That is enough for the centrosome component annotation and for the CEN1-SFI1
  context, not enough for a CEN1-specific biological-process annotation.

### Curation decisions

- `GO:0005509 calcium ion binding`: ACCEPT for both the direct IDA row and the InterPro
  EF-hand IEA row, because direct assays showed that EF-hands 1 and 2 bind calcium.
- `GO:0005813 centrosome`: ACCEPT. The row stops at a broad but correct location for the
  parasite outer centrosome core.
- `GO:0016460 myosin II complex`: REMOVE. PANTHER PTHR23048 is a broad EF-hand family
  spanning calmodulins, centrins and metazoan myosin light chains; TgCEN1 is a centrin in
  the outer centrosome core, not a myosin II complex subunit.
- No BP annotation is proposed until CEN1 itself is perturbed or a direct TgCEN1
  effector is identified in vivo.
- The paired knowledge gap and suggested experiment ask for a direct CEN1 perturbation
  to test whether calcium-dependent CEN1/SFI1 binding controls outer-core assembly or
  daughter-cell budding.
