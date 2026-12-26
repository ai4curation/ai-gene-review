# SLC2A10 (GLUT10) curation notes

UniProt: O95528 (GTR10_HUMAN), 541 aa, human. HGNC:13444. MFS / sugar transporter
(TC 2.A.1.1.59), glucose transporter subfamily. PANTHER PTHR48023:SF7.

## Core biology

GLUT10 is a facilitative (uniporter) glucose transporter. UniProt curates it as a
"Facilitative glucose transporter required for the development of the cardiovascular
system" [file:human/SLC2A10/SLC2A10-uniprot.txt CC:FUNCTION, ECO:0000269 PubMed:11592815,
16550171]. Curated catalytic reaction is D-glucose(out) = D-glucose(in) (Rhea:60376),
with no proton coupling [CC:CATALYTIC ACTIVITY]. KM 0.28 mM for 2-deoxy-D-glucose
[CC:BIOPHYSICOCHEMICAL PROPERTIES].

Dawson et al. 2001 [PMID:11592815] expressed human GLUT10 in Xenopus oocytes and measured
2-deoxy-D-glucose transport with apparent Km ~0.3 mM; "D-Glucose and D-galactose competed
with 2-deoxy-D-glucose and transport was inhibited by phloretin." This establishes (i)
facilitative glucose transport at the plasma membrane, (ii) galactose as a competing
(plausible secondary) hexose substrate, and (iii) phloretin sensitivity typical of GLUTs.
The 541-aa protein has 12 predicted TM helices and classic GLUT sequence motifs
[PMID:11247674, PMID:11592815].

## Dehydroascorbic acid (DAA) — genuine secondary substrate

Németh et al. 2016 [PMID:27153185] showed GLUT10 is a DAA transporter: GLUT10 produced by
in vitro translation and reconstituted into liposomes "efficiently transported DAA";
silencing reduced DAA transport in permeabilized human fibroblasts; DAA transport "through
endomembranes was markedly reduced" in ATS patient fibroblasts and was restored by
re-expression. DAA transport is physiologically relevant to the ATORS redox/collagen
pathology (DAA delivery supports ascorbate-dependent prolyl hydroxylation of collagen and
intracellular redox). Treated as a genuine secondary substrate (KEEP_AS_NON_CORE), with
glucose transport the canonical/named core MF.

## Subcellular localization (debated)

UniProt: Endomembrane system; Cytoplasm, perinuclear region; Multi-pass membrane protein
[CC:SUBCELLULAR LOCATION, ECO:0000269 PubMed:16550171]. Coucke et al. 2006 [PMID:16550171]
reported perinuclear/endomembrane localization. Dawson's functional oocyte assay implies
plasma-membrane activity. DAA transport (Németh) is through endomembranes. So GLUT10 acts
at both the plasma membrane (functional glucose import) and the endomembrane system; the
perinuclear/cytosol signals are location detail / debated and kept non-core. Cytosol
(GO:0005829, HPA IDA) is implausible as a residence for a 12-TM protein and is treated as
over-annotation (diffuse IF not resolving membrane residence).

## Arterial tortuosity syndrome (ATORS, MIM 208050)

Autosomal recessive; tortuosity/elongation/stenosis/aneurysm of major arteries,
fragmentation of elastic fibers in the tunica media, soft skin and joint laxity
[PMID:16550171, PMID:17935213, UniProt DISEASE]. GLUT10 deficiency → upregulation of the
TGFβ pathway in the arterial wall [PMID:16550171]. Zoppi et al. 2015 [PMID:26376865]:
ATS fibroblasts show ROS-induced lipid peroxidation, altered PPARγ, non-canonical TGFβ
signalling via TGFBRI disorganization and αvβ3 integrin transduction (p125FAK/p60Src/p38),
upregulated CTGF; stable GLUT10 re-expression normalized redox homeostasis and PPARγ and
rescued canonical TGFβ signalling. These are downstream, pleiotropic consequences of the
transport defect — the IMP (acts_upstream_of_or_within / acts_upstream_of) developmental
and signalling annotations (artery/circulatory/skin/joint/organ development, TGFβ, CTGF,
proteoglycan, ECM, integrin, redox homeostasis, gene expression) are kept as NON_CORE,
not core molecular function.

## Annotation decisions of note

- **GO:0005351 carbohydrate:proton symporter activity (NAS, PMID:11247674)** — REMOVE.
  GLUT10 is a *facilitative* transporter (uniport, energy-independent): UniProt FUNCTION,
  the Rhea reaction (no proton), and Dawson's facilitative oocyte assay all establish
  facilitated diffusion, not active proton-coupled symport. The NAS cloning paper only
  describes a "putative sugar transporter" resembling the facilitative GLUT family; it
  does not assert symport. Mechanistically wrong → source_defect (should be
  GO:0055056). Many MFS sugar transporters (bacterial/plant) are H+ symporters, but the
  mammalian GLUTs including GLUT10 are not.
- **GO:1902600 proton transmembrane transport (IEA, GO_REF:0000108, supported_by
  GO:0005351)** — REMOVE. Logically inferred solely from the (incorrect) symporter MF;
  falls with it. GLUT10 does not transport protons.
- **GO:0150104 transport across blood-brain barrier (NAS, PMID:30280653)** —
  MARK_AS_OVER_ANNOTATED. The cited BBB review (full text available) does not mention
  SLC2A10/GLUT10; GLUT1 (SLC2A1) is the glucose transporter of the blood-brain barrier.
  No evidence GLUT10 mediates BBB transport.
- **Root membrane terms (GO:0016020)** and **GO:0022857 transmembrane transporter
  activity**, **GO:0055085 transmembrane transport** — TOO_GENERAL (more specific
  location/activity/process terms asserted elsewhere).
- **IBA rows** (GO:0055056, GO:1904659 glucose transport; GO:0072359 circulatory system
  development; GO:0016020 membrane). Phylo (PTHR48023, PANTHER 19.0): SLC2A10 is itself a
  seed of every IBA node; glucose-transport nodes sit at Eukaryota (PTN002512237),
  circulatory-system-development at the Chordata/Euteleostomi duplication (PTN000628043).
  No IBA is overruled (ACCEPT glucose transport; KEEP_AS_NON_CORE circulatory development;
  TOO_GENERAL membrane), so no adverse phylo quote is required.
