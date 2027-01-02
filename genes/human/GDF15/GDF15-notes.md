# GDF15 (Q99988) curation notes

Human **GDF15** / growth-differentiation factor 15 (a.k.a. MIC-1, NAG-1, NRG-1,
placental TGF-beta, PLAB, PDF). Batch 9 of the LIGANDS_IN_SIGNALING project
(TGF-beta superfamily ligands). PANTHER family **PTHR11848** (TGF-BETA FAMILY),
subfamily SF78 (GDF15); Pfam PF00019 (TGF_beta), InterPro IPR001839 / IPR015615 /
IPR029034 (cystine-knot cytokine). UniProt flags it a **Precursor**: signal
1-29, propeptide 30-194, mature **CHAIN 195-308** (secreted, disulfide-linked
homodimer; PDB 5VT2/5VZ3/5VZ4 mature domain, 6Q2J EM).

## Why GDF15 is special among TGF-beta superfamily ligands

Unlike canonical TGF-beta superfamily ligands (which signal through type I/II
serine/threonine-kinase receptors and SMADs), GDF15's validated physiological
receptor is **GFRAL** (a GDNF-family receptor alpha-like), which is
catalytically inert on its own and signals via the **co-receptor RET, a receptor
tyrosine kinase**. GDF15 is therefore a divergent family member whose signalling
mechanism is GDNF-like (GFRAL/RET), not TGF-beta-receptor-like.

- "GFRAL is the receptor for GDF15 and the ligand promotes weight loss in mice and nonhuman primates" (PMID:28846097) (title) and [source: PMID:28846097 "GDF15 binds with high affinity to GDNF family receptor α-like (GFRAL)"]; [source: PMID:28846097 "GDF15-induced cell signaling requires the interaction of GFRAL with the coreceptor RET"].
- [source: PMID:28846099 "GDF15 binds specifically to GDNF family receptor α-like (GFRAL) with high affinity, and that GFRAL requires association with the coreceptor RET to elicit intracellular signaling in response to GDF15 stimulation"].
- [source: PMID:28953886 "we identify glial cell-derived neurotrophic factor (GDNF) receptor alpha-like (GFRAL) as a brainstem-restricted receptor for growth and differentiation factor 15 (GDF15)"].
- Cryo-EM of the ternary complex: [source: PMID:31535977 "RET is a receptor tyrosine kinase (RTK)"]; the structures are of "the extracellular region ternary complexes of GDF15/GFRAL/RET", placing GDF15 alongside GDNF/NRTN/ARTN as a RET-activating ligand rather than a TGF-beta-receptor ligand.
- UniProt SUBUNIT: [source: file:human/GDF15/GDF15-uniprot.txt "ligand of GFRAL, which mediates GDF15 internalization and cellular signaling through interaction with RET via the formation of a 2:2:2 ternary complex composed of GDF15, GFRAL and RET"].

**Receptor-handling consequence (flagged to coordinator).** The non-signalling
co-receptor carve-out does NOT apply to GFRAL. That carve-out is reserved for an
accessory presenter that is a non-signalling co-receptor and does not itself
define a named signalling pathway (betaglycan/TGFBR3, the RGMs, endoglin); a
partner simply lacking a kinase domain is not sufficient to trigger it. GFRAL is
instead the ligand-binding specificity subunit of the signalling receptor
complex — it has no kinase of its own (RET supplies the tyrosine kinase), but GO
names the pathway after the GDF15-GFRAL pair (GO:0160144 GDF15-GFRAL signaling
pathway), so GFRAL is the receptor. The protein-binding IPI rows whose partner
is GFRAL (human Q6UXV0 and its mouse ortholog Q6SJE0, both "GDNF family receptor
alpha-like") are therefore treated like decision-4 receptor-binding rows:
**MODIFY to GO:0048018 receptor ligand activity**, with the specific child
(cytokine / hormone activity) asserted on its own rows.

## Core molecular function

GDF15 is a secreted TGF-beta-superfamily ligand. It was discovered independently
as a cytokine (MIC-1, macrophage inhibitory cytokine 1) and now functions
physiologically as a circulating **stress hormone**:

- cytokine: "MIC-1, a novel macrophage inhibitory cytokine, is a divergent member of the TGF-beta superfamily" (PMID:9326641) (title; TAS GO:0005125). Cytokine activity also has an IDA row (PMID:38092039).
- hormone: UniProt FUNCTION opens [source: file:human/GDF15/GDF15-uniprot.txt "Hormone produced in response to various stresses"] — produced peripherally, circulates in plasma, and acts on the distant brainstem GFRAL receptor; hormone activity has IDA rows (PMID:31535977, PMID:38092039).

I treat BOTH **GO:0005125 cytokine activity** and **GO:0005179 hormone activity**
as core MF (receptor-ligand activities), reflecting GDF15's dual cytokine/hormone
identity; the project convention for the superfamily is cytokine activity as the
anchor (as in TGFB1), which I keep as the first core function.
**GO:0008083 growth factor activity** (IEA, InterPro IPR001839) is the generic
family mapping; GDF15 is an anorexigenic cytokine/hormone, not a growth-promoting
factor, so I MODIFY it to the generic parent GO:0048018 receptor ligand activity.

## Physiology / core processes

- Anorexia/weight loss via GFRAL in area postrema + nucleus tractus solitarius:
  [source: PMID:28953886 "GDF15 regulates food intake, energy expenditure and body weight in response to metabolic and toxin-induced stresses"]; "It then triggers the activation of neurons localized within the parabrachial nucleus and central amygdala" (emergency/aversion circuit).
- Reduction of food intake: [source: PMID:28846097 "recombinant GDF15 induces weight loss in mice fed a high-fat diet and in nonhuman primates with spontaneous obesity"]; [source: PMID:29046435 "recombinant GDF15 treatments reduced food intake and body weight"]. Negative regulation of appetite is a core process.
- GDF15-GFRAL signaling pathway (GO:0160144) is the dedicated GO pathway term; IDA rows PMID:28953886/31535977/35177851. [source: PMID:35177851 "GDNF-family receptor a-like (GFRAL) has been identified as the cognate receptor of growth/differentiation factor 15 (GDF15/MIC-1)"].
- Downstream of GFRAL/RET: ERK/MAPK and PI3K/AKT activation (RET is an RTK). These are KEEP_AS_NON_CORE downstream branches of the core GDF15-GFRAL pathway (PMID:28953886, PMID:28846099, PMID:28846097).
- Metformin: GDF15 is induced by metformin and mediates part of its appetite/weight effect: "GDF15 mediates the effects of metformin on body weight and energy balance" (PMID:31875646) (title); "Metformin-induced increases in GDF15 are important for suppressing appetite and promoting weight loss" (PMID:32694673) (title). "response to metformin" rows are kept non-core (induction context).
- Nausea/vomiting of pregnancy: fetal GDF15 drives maternal nausea; hyperemesis gravidarum susceptibility: PMID:38092039 (cytokine/hormone IDA).

## Intracellular / moonlighting pool (non-canonical)

[source: PMID:25893289 "full-length NAG-1 is expressed in not only the cytoplasm and ECM, but also in the nucleus"] and [source: PMID:25893289 "nuclear NAG-1 contributes to inhibition of the Smad pathway by interrupting the Smad complex"]. This full-text IDA study (Min et al., Oncogene 2016) reports a full-length, unprocessed intracellular GDF15 pool in nucleus/cytoplasm that inhibits TGF-beta/SMAD signalling. I keep the nucleus, cytoplasm, negative-regulation-of-TGF-beta-receptor-signaling and negative-regulation-of-SMAD rows as KEEP_AS_NON_CORE (experimental, not overruled; peripheral to the core secreted-ligand function). Cytoplasm is kept non-core per the cytoplasm policy (nuclear/cytoplasmic fractionation does not resolve to cytosol).

## Localisation

Secreted into plasma (UniProt SUBCELLULAR LOCATION: Secreted). Extracellular
region rows ACCEPT (core location). Golgi (HPA IDA) is secretory **transit**, not
residence → MARK_AS_OVER_ANNOTATED (ligand brief: ER/Golgi transit rows are
over-annotations for secreted ligands). Extracellular matrix (colocalizes_with,
HDA) and extracellular exosome (HDA) are proteomic colocalisations → non-core.

## Receptor / pathway rows that are outdated or over-propagated

- **GO:0007179 transforming growth factor beta receptor signaling pathway** (TAS,
  PMID:9348093, 1997): the cited paper ([PMID:9348093] "Human cDNA encoding a
  novel TGF-beta superfamily protein highly expressed in placenta") only
  establishes family membership by sequence; it does not demonstrate TGF-beta
  receptor signalling. GDF15's validated receptor is GFRAL/RET, not TGF-beta
  receptors, so this early family-based assignment is superseded →
  MARK_AS_OVER_ANNOTATED.
- **GO:0007178 cell surface receptor protein serine/threonine kinase signaling
  pathway** (IBA, GO_REF:0000033, seeds include the TGF-beta family node
  PTN000218063): this is propagated from the TGF-beta family ancestral node, most
  of whose members do use ser/thr-kinase receptors. For GDF15 the receptor is
  GFRAL/RET (RET is a tyrosine kinase), so the ser/thr-kinase-receptor-signalling
  claim likely does not hold for this divergent member. Overruling an IBA requires
  `just phylo`, but PANTHER release 19.0 is not downloaded in this environment
  (`just fetch-panther-release` not run), so per project policy I do NOT overrule
  the IBA: I mark it **UNDECIDED** and flag it for a phylogenetic check.
  (Open question to coordinator.)

## IPI partners resolved (UniProt accession lookups)

- Q6UXV0 and Q6SJE0 = **GFRAL** (GDNF family receptor alpha-like) → signalling
  receptor → MODIFY to receptor ligand activity.
- Q99750 = MDFI (MyoD family inhibitor, intracellular); O14980 = XPO1/Exportin-1;
  P49639 = HOXA1; P59991 = KRTAP12-2; Q13185 = CBX3 (HP1-gamma); Q9Y6A5 = TACC3.
  All intracellular / uninformative for a secreted ligand → bare GO:0005515
  REMOVE per the protein-binding policy (does not dispute the interactions).

## Queries run

- PubMed MCP / UniProt REST accession lookups (`rest.uniprot.org/uniprotkb/<acc>.txt`)
  to resolve the six IPI partners above (confirmed GFRAL = Q6UXV0/Q6SJE0).
- Read cached publications: 9326641, 9348093, 25893289, 28846097, 28846098,
  28846099, 28953886, 29046435, 31535977, 35177851, 31875646, 32694673, 38092039,
  28327460, 28572090, 23533145, 19060904, 32296183.
- `just phylo human GDF15` attempted — failed (PANTHER19.0.sqlite not present).

## Row action summary (73 rows)

- ACCEPT: cytokine activity, hormone activity, extracellular region, reduction of
  food intake, negative regulation of appetite, GDF15-GFRAL signaling pathway.
- MODIFY -> GO:0048018: the four GFRAL protein-binding IPI rows + growth factor
  activity (InterPro generic mapping).
- REMOVE: seven bare GO:0005515 rows with intracellular/uninformative partners.
- MARK_AS_OVER_ANNOTATED: Golgi (transit); GO:0007179 TGF-beta receptor signaling
  (outdated TAS).
- UNDECIDED: GO:0007178 ser/thr-kinase-receptor IBA (phylo unavailable).
- TOO_GENERAL: GO:0007165 signal transduction.
- KEEP_AS_NON_CORE: everything else (intracellular/SMAD moonlighting, MAPK/PI3K
  downstream, homodimerization, ECM/exosome, cell-cell signaling, metformin
  response, mouse-ortholog metabolic/growth/stress rows).
