# TGFB2 notes

Deep research providers unavailable (no API keys, per task brief). Notes from UniProt P61812 and
cached literature in `publications/`. Mirrors the TGFB1 review approach (LIGANDS_IN_SIGNALING decision 4
plus the proposed betaglycan co-receptor carve-out).

## PubMed queries run (2026-12-18, PubMed MCP)
- `TGF-beta2 betaglycan type III receptor high affinity binding type II receptor requirement` -> PMID:14996829
  (plus the cached PMID:8167376 and PMID:10092230 already in the corpus, which are sufficient and verbatim-quotable).
All cited publications for the existing annotations were already cached under `publications/`; no new
caching was required.

## Identity / localization
- Transforming growth factor beta-2 (P61812). Synthesized as a proprotein cleaved in the Golgi into the
  Latency-associated peptide (LAP) and the mature TGF-beta-2 cytokine, which remain non-covalently associated
  as the small latent complex, stored in the extracellular matrix and tethered at the cell surface via LTBP1
  and LRRC32/GARP.
  [source: file:human/TGFB2/TGFB2-uniprot.txt "The precursor proprotein is cleaved in the Golgi apparatus to form Transforming growth factor beta-2 (TGF-beta-2) and Latency-associated peptide (LAP) chains, which remain non-covalently linked, rendering TGF-beta-2 inactive."] (CC:PTM)
- Mature TGF-beta-2 is "Secreted" [source: file:human/TGFB2/TGFB2-uniprot.txt "SUBCELLULAR LOCATION: [Transforming growth factor beta-2]: Secreted"] (CC); LAP is "Secreted, extracellular space, extracellular matrix".
- **TGFB2-specific**: unlike TGFB1, TGFB2 lacks the RGD integrin-attachment motif, so its latent complex is
  not released by alphaV integrins the way TGFB1 is
  [source: file:human/TGFB2/TGFB2-uniprot.txt "In contrast to other members of the family, does not contain a R-G-D cell attachment site motif that mediates binding to integrins and promotes release of Latency-associated peptide (LAP) chain from TGF-beta-2."] (CC:CAUTION)
- Localization conclusion: secreted, extracellular region/space/matrix and tethered at the cell surface in
  the latent complex; signals by binding cell-surface TGF-beta receptors. Minor/indirect pools (endosome,
  axon, neuronal cell body, platelet alpha granule lumen) are non-core.

## Function
- [source: file:human/TGFB2/TGFB2-uniprot.txt "Multifunctional protein that regulates various processes such as angiogenesis and heart development"] (CC:FUNCTION).
- Activation: "Once activated following release of LAP, TGF-beta-2 acts by binding to TGF-beta receptors (TGFBR1 and TGFBR2), which transduce signal"
  [file:human/TGFB2/TGFB2-uniprot.txt, CC:FUNCTION].
- Core molecular function: secreted cytokine / receptor ligand. The mature disulfide-linked homodimer binds
  the type I/II TGF-beta receptor serine/threonine kinase complex to activate SMAD signaling. Highly
  pleiotropic in development (heart/outflow tract, craniofacial, eye, hair follicle, skeleton), ECM/fibrosis,
  EMT, proliferation control and immune regulation. Most process annotations are legitimate downstream roles
  of this one signaling ligand and are marked non-core.

## Betaglycan (TGFBR3) co-receptor dependence — especially strong for TGFB2
TGFB2 binds the type II receptor poorly on its own and requires the type III receptor (betaglycan/TGFBR3) to
present it for high-affinity type II binding and signalling:
- [source: PMID:8167376 "co-expression of both the Type II and Type III TGF beta receptors is required for high affinity binding of TGF beta 2 by the Type II receptor"]
- [source: PMID:10092230 "The type III receptor (TBRIII) lacks a recognizable signaling domain and has no clearly defined role in TGF-beta signaling."] and TBRIII "plays an essential, nonredundant role in TGF-beta signaling" for TGFB2-driven endocardial transformation.
- An alternatively spliced type II receptor (TbetaRII-B) can bind TGFB2 independently of betaglycan, in cells of bone origin
  [source: PMID:11157754 "TbetaRII-B, an alternatively spliced variant of the TGF-beta type II receptor, is a TGF-beta2 binding receptor, which mediates signalling via the Smad pathway in the absence of any TGF-beta type III receptor (TbetaRIII)."]
- Betaglycan presents ligand: [source: PMID:23826237 "Many TGF-β family members bind to TGFR-3 first, and this interaction subsequently facilitates the formation of a ternary signaling complex between the growth factor and the receptors TGFR-1 and TGFR-2."]

Because TGFBR3/betaglycan is a non-signalling co-receptor (lacks a signaling domain) that presents the
ligand, the GO:0034714 type III receptor binding rows are KEEP_AS_NON_CORE, NOT modified to receptor ligand
activity. This is the proposed co-receptor carve-out (a new axis beside decision 4; it keys on the partner
being a non-signalling co-receptor, not on the annotated protein), pending curator sign-off, exactly as in
TGFB1. The requirement data above make the co-receptor role especially well supported for TGFB2.

## Moonlighting: APP / amyloid-beta binding (TGFB2-specific, not TGFB1)
- [source: PMID:16227582 "transforming growth factor beta2 (TGFbeta2), but not TGFbeta1, binds to APP. The binding affinity of TGFbeta2 to APP is lower than the binding affinity of TGFbeta2 to the TGFbeta receptor."]
  TGFB2 binding to APP activates an APP-mediated neuronal death pathway. This supports the GO:0001540
  amyloid-beta binding (IDA) and the neuronal-apoptosis rows; it is a genuine but non-core moonlighting
  activity distinct from the core receptor-ligand function. The generic GO:0005515 protein-binding rows for
  APP (P05067/P12023) are removed under the protein-binding policy; the informative binding is captured by
  the specific GO:0001540 term.

## Disease
- Loeys-Dietz syndrome 4 (aortic aneurysm, arterial tortuosity, craniofacial), Camurati-Engelmann disease 2
  (hyperostosis), Peters anomaly. Consistent with a pleiotropic developmental signaling ligand; the
  developmental process rows are KEEP_AS_NON_CORE, not REMOVE.

## Action summary rationale
- Receptor-binding MF rows (GO:0005114 type II, GO:0005160 TGF-beta receptor binding) and the GO:0005515 row
  whose partner is the type II receptor splice form (P37173-2) -> MODIFY to GO:0048018 receptor ligand activity.
- GO:0034714 type III receptor (betaglycan) rows -> KEEP_AS_NON_CORE (co-receptor carve-out).
- GO:0005125 cytokine activity and GO:0008083 growth factor activity -> ACCEPT (core MF; cytokine activity is
  the core_functions MF).
- Generic GO:0005515 protein binding (LTBP1/LTBP3, GARP, ASPN, APP, UNG) -> REMOVE (protein-binding policy).
- GO:0007179 TGF-beta receptor signaling and GO:0060391 positive regulation of SMAD signaling -> ACCEPT
  (core directly_involved_in).
- Extracellular region rows -> ACCEPT (core location); endosome/axon/neuronal cell body/ECM/platelet granule
  -> KEEP_AS_NON_CORE (minor/storage/indirect pools).
- Developmental, proliferation, migration, apoptosis, differentiation and other downstream process rows ->
  KEEP_AS_NON_CORE (pleiotropic downstream consequences of receptor-ligand signaling).
- No IBA row is removed or over-annotated (phylo not run; per brief, do not overrule IBA without phylo), so
  no phylo evidence is required.

## Ras and endocardial cushion development

The human Ensembl IEA and BHF-UCL ISS rows for GO:0046580 both name mouse Tgfb2 (P27090). QuickGO links the mouse IMP for this term and the two signed cushion EMT terms to PMID:19161227.

- The developmental sign changes with stage. The mutant explants support GO:1905007 at onset and GO:1905006 later. [source: PMID:19161227 "However, analysis of Tgfb2(-/-) AV explants at E9.5 and E10.5 indicated that EMT, but not cushion cell proliferation, was initially delayed but later remained persistent."] (abstract)
- The Ras readout accompanies prolonged EMT. Its measurement in embryonic mouse heart does not establish that Ras mediates the explant phenotype. [source: PMID:19161227 "Protein lysates from individual hearts of E14.5 wild-type (N = 3) and Tgfb2−/− (N =3) mice were made."] (Methods) [source: PMID:19161227 "G,H: Representative western blots showing increased activated RAS (G) and unaltered total RAS (H) in Tgfb2−/− hearts."] (Figure 5)
