# SUN2 review notes

## 2026-09-27 (claude-code)

- Identity: human SUN2 / UNC84B / RAB5IP (Q9UH99), type II inner nuclear membrane protein, SUN-domain family.
- Core: SUN-KASH binding across the perinuclear space (LINC complex) [source: PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2"]; trimeric SUN2 binds three KASH peptides [source: PMID:22632968 "The SUN2 domain is rigidly attached to a trimeric coiled coil that prepositions it to bind three KASH peptides."].
- Nucleoplasmic side: lamin A binding [source: PMID:19933576 "SUN1 and SUN2 interact with lamin A, but lamin A is only required for NE localization of SUN2"].
- Neuronal nucleokinesis (mouse; redundant with SUN1) [source: PMID:19874786 "These results indicate that SUN1 and SUN2 are essential and mutually redundant for the normal radial neuronal migration in the cerebral cortex."].
- Decisions: GO:0034993 (meiotic LINC) rows MODIFY to non-meiotic parent GO:0106094 (evidence is mostly somatic nesprin-1/2/3 complexes); protein binding rows with nesprin partners MODIFY to GO:0140444, lamin rows to GO:0005521, HTP/viral/targeting-machinery rows REMOVE; TAS microtubule binding and mitotic spindle organization (from worm UNC-84 paper) REMOVE; endosome membrane (overexpressed rab5ip, PMID:10818110) MARK_AS_OVER_ANNOTATED.
- Deep research (falcon) consistent: SUN2 as non-catalytic LINC structural adaptor; 2023-2024 work on luminal disulfide regulation and nuclear actin/RNAPII coupling noted but not used for annotation.
- Module check (modules/nucleokinesis.yaml): GO:0140444 in nuclear inner membrane for SUN1/SUN2 and GO:0106094 LINC complex agree with this review.

## 2026-12-12 MECHANOBIOLOGY Batch C alignment

- SUN2 belongs in the nuclear force-transmission layer of the mechanobiology project. Its direct mechanical
  role is GO:0140444 cytoskeleton-nuclear membrane anchor activity: SUN2 trimers bind nesprin KASH peptides
  across the perinuclear space and hold actin-, motor- and intermediate-filament-coupled outer-nuclear-membrane
  nesprins in the LINC bridge.
- PMID:18396275 supports SUN1/2-KASH1/2/3 binding and shared LINC-dependent fibroblast stiffness; it perturbs
  all SUN/KASH LINC bridges rather than isolating SUN2-specific mechanical sensing. SUN2 should be treated
  as a LINC force transmitter and nuclear-positioning adaptor; current evidence does not establish that
  SUN2 itself performs a GO:0009612 response-to-mechanical-stimulus process, and no GO:0050982 detection
  of mechanical stimulus row should be added from the current evidence.

## 2026-12-18 Actin-driven nuclear movement and lamin binding

Luxton et al. followed nuclear-envelope arrays of SUN2 and nesprin-2G as they moved with dorsal
actin cables in polarizing mouse fibroblasts [source: PMID:20724637 "Inhibition of nesprin2G, SUN2, or actin prevented nuclear movement and centrosome reorientation."]. Zhu et al. displaced nuclei by centrifugation
and depleted each mouse paralog. Human SUN2 rescued the rearward, actomyosin-dependent movement.
Forward movement required SUN1, microtubules and dynein [source: PMID:28988861 "Rearward recentering was actomyosin, nesprin-2G, and SUN2 dependent, whereas forward recentering was microtubule, dynein, nesprin-2G, and SUN1 dependent."]. These experiments support both transfers of nuclear migration
along microfilament from mouse Sun2 (Q8BJS4).

Haque et al. mapped the lamin A interaction by pulldown [source: PMID:19933576 "In vitro pulldown studies mapped the lamin A binding site to residues 1–138 of SUN1 and 1–129 of SUN2"]. The IntAct and
UniProt IPI records name the same lamin partner, P02545, and each supports lamin binding. The
emerin and short nesprin-2α interactions in the same paper have their own partners and assays.
