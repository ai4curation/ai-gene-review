# SYNE2 (nesprin-2) review notes

## Session 2026-09-27 (claude-code)

Sources: UniProt Q8WXH0, cached GOA publications, PMID:19874786, PMID:32619477,
PMID:39115447 (newly cached; PubMed-verified via eutils), SYNE2-deep-research-falcon.md.

Key biology:
- Giant isoform: CH-domain actin binding [PMID:12118075 "Domain analysis shows that the actin-binding domain binds to Factin in vitro"].
- KASH binds SUN1/SUN2 promiscuously [PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2."].
- TAN lines with SUN2 couple nucleus to retrograde actin flow [PMID:20724637].
- Motor coupling for neuronal nuclear migration: BICD2-dynein [PMID:32619477]; 2024 work
  [PMID:39115447 "Nesprin-2 recruits dynein-dynactin-BicD2 independently of the nearby kinesin-binding LEWD motif."]
  and "Both motor binding sites are required to rescue nuclear migration defects caused by the loss of function of Nesprin-2."

Decisions of note:
- Meiotic LINC complex (GO:0034993) rows MODIFIED to non-meiotic parent GO:0106094.
- Protein binding: LMNA row MODIFIED to lamin binding; the rest REMOVED (SUN binding is captured
  by GO:0140444 and LINC complex membership).
- NEW GO:0021817 nucleokinesis (ISS from rat/mouse data, PMID:32619477, PMID:19874786, PMID:39115447).
- HPA intermediate filament cytoskeleton row UNDECIDED (image not evaluable; no mechanism).

Points for the nucleokinesis module:
- Module says BICD2 binds the nesprin-2 LEWD motif. PMID:32619477 interpreted the LEWD (LEAA)
  mutation as mainly affecting dynein recruitment, but PMID:39115447 shows LEWD is the
  kinesin-1 (KLC) site and dynein-dynactin-BicD2 binds independently via Spindly/CC1-like motifs.
- Module says kinesin-1 restrains nuclear movement (inhibition accelerates migration; cortex,
  PMID:32619477). In cerebellar granule neurons PMID:39115447 finds both motor-binding sites are
  required and kinesin contributes productively; the relationship appears cell-type dependent.

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

- Rows: GO:0005739 IDA (PMID:15671068) and IEA (GO_REF:0000044, SL-0173), located_in. Both stay KEEP_AS_NON_CORE; reasons extended.
- PMID:15671068 is abstract-only in the cache and Europe PMC has no full text. Immunogold EM with three epitope antibodies [PMID:15671068 "detected nesprin-2 isoforms at multiple locations including intranuclear foci, both membranes of the NE, mitochondria, sarcomeric structures and plasma membrane foci"]. The curator's organelle call is deferred to (rule 2).
- UniProt lists "Mitochondrion." without an evidence tag, beside locations tagged with PMID:15671068; the SL-0173 mapping is sound.
- Outcome: root only. The KASH tail anchor is placed by UniProt in the outer nuclear and SR membranes, not mitochondria; nothing resolves a mitochondrial sub-compartment or the isoform involved.

## 2026-12-12 MECHANOBIOLOGY Batch C alignment

- SYNE2 is the best defined actin/TAN-line KASH anchor in the Batch C LINC layer. Keep the direct molecular
  function as GO:0140444 cytoskeleton-nuclear membrane anchor activity at GO:0005640 nuclear outer membrane,
  with GO:0106094 LINC complex membership and the existing nuclear-migration process rows.
- PMID:20724637 used mouse NIH3T3 fibroblasts to show nesprin-2G and SUN2 TAN lines linking the nucleus to
  retrograde dorsal actin cables; the paper explicitly interprets those arrays as transmitting retrograde
  actin-flow force to the nucleus. This supports LINC force transmission and GO:0031022 nuclear migration
  along microfilament, not first-step GO:0050982 detection of mechanical stimulus.
- PMID:18396275 supports the shared LINC bridge through KASH2 binding to SUN1/SUN2 and through bulk LINC
  disruption weakening fibroblast mechanical stiffness. Treat ESCRT-mediated counteraction of nesprin-2G
  mechanical force during nuclear-envelope repair (PMID:34818527) as a peripheral interaction context unless
  a row specifically addresses nuclear-envelope repair.

## Load across nesprin-2G during nuclear force transmission

Arsenovic et al. placed a FRET tension reporter in an engineered mini-nesprin-2G
and compared it with a headless control at the nuclear envelope in NIH3T3
fibroblasts. The reporter registered load across the tether that depended on
actomyosin contractility. It also registered lower tension in fibroblasts from
patients with Hutchinson-Gilford progeria syndrome. The human comparison
measured the introduced reporter. It does not establish a force value for
endogenous full-length nesprin-2G or for shorter SYNE2 isoforms. [Arsenovic et al., Figures 1–2 and the patient fibroblast comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC4805861/)

Luxton et al. tested the functional consequence of uncoupling the nucleus
from retrograde actin flow. After nesprin-2G depletion in mouse NIH3T3 cells,
dorsal actin cables still moved at control speed while the nucleus barely
moved. A mini-nesprin with functional actin-binding domains restored nuclear
positioning. Together the two studies support the existing anchor function
(GO:0140444) and the mouse-to-human transfer of nuclear migration along
microfilament (GO:0031022). Neither assay tests initiation of a sensory
response by nesprin-2G. [Luxton et al., Figures 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3938394/)
