# GDF3 (Q9NR23) — curation notes

LIGANDS_IN_SIGNALING campaign, batch 11. Human Growth/differentiation factor 3, HGNC:4218.
No provider deep-research file available in this environment; research below is from the cached
publications, the UniProt record, and the GOA file.

## Summary of function

GDF3 is a secreted TGF-beta-superfamily ligand, the closest paralog of GDF1, and is structurally
atypical: it lacks the fourth of the seven canonical cysteines, so it cannot form the inter-chain
disulfide bond that stabilises most family dimers, and the protein persists largely in the
unprocessed precursor form [source: file:human/GDF3/GDF3-uniprot.txt "In contrast to other members of this family, cannot be disulfide-linked due to an atypical cysteine knot configuration, where the fourth cysteine is missing"] (UniProt Q9NR23 MISCELLANEOUS).

**GDF3 is NOT a simple agonist ligand — it is context-dependent/dual-function.** This is the key
flag for the campaign's decision 4 (which assumed a straightforward Nodal-like agonist):

- **BMP antagonist (dominant physiological role).** Levine et al. show GDF3 "inhibits signaling by
  its co-family members, the BMPs" and is "a Smad1/5/8 inhibitor throughout its dose range"
  [PMID:18823971]. Within its physiological dose range "function of GDF3 ... is solely to inhibit BMP
  signaling" [PMID:18823971]. Both the unprocessed (predominant) and mature forms carry the
  BMP-inhibitory activity, redundantly. In hESCs GDF3 "acts to maintain an inner cell mass/epiblast
  pluripotent cell type, while inhibiting differentiation to classic extra-embryonic tissues"
  [PMID:18823971].
- **Nodal/activin-type agonist (context/dose-dependent).** GDF3 "could activate downstream signaling
  through associating with ALK7 (Activin receptor-like kinase 7) in a Cripto-dependent fashion"
  [PMID:21805089]. UniProt describes signalling through ACVR1B/CRIPTO (embryogenesis) and ACVR1C
  (adipose homeostasis) [UniProt CC:FUNCTION]. Levine argues the Nodal-like activity is only seen at
  high/over-expression doses and may be partly artifactual.

So GDF3 has a well-documented BMP-antagonist role (captured by GO:0030514 negative regulation of BMP
signaling pathway, IDA) alongside a Cripto/ALK7-dependent Nodal-like agonist role. I kept cytokine
activity (GO:0005125) as the core MF (it is a secreted signalling ligand either way) and the
negative-regulation-of-BMP process as the core BP.

## Localisation

Secreted [source: file:human/GDF3/GDF3-uniprot.txt "Secreted"] (UniProt CC:SUBCELLULAR LOCATION) [source: PMID:21805089 "GDF3 protein could be secreted into the medium from CHO cells"], but "Mainly accumulated in the cytoplasm" [UniProt] — immunofluorescence
shows GDF3 "mainly distributed in cytoplasm" [PMID:21805089]. For a secretory precursor largely retained
unprocessed, the cytoplasmic pool is the secretory-pathway/precursor fraction; per the eukaryote
cytoplasm policy this is non-core and not resolved to cytosol.

## Disease

GDF3 missense variants cause Klippel-Feil syndrome 3 (vertebral fusion; KFS3), microphthalmia (MCOP7)
and microphthalmia/coloboma (MCOPCB6) [source: PMID:19864492 "patients with ocular and/or skeletal (Klippel-Feil) anomalies"] (UniProt DISEASE). Zebrafish co-orthologue knockdown recapitulates the phenotypes
[PMID:19864492].

## Annotation decisions (highlights)

- Core MF: GO:0005125 cytokine activity (ACCEPT). GO:0019901 protein kinase binding (partner
  Q8NER5 = ACVR1C/ALK7) MODIFY -> GO:0048018 receptor ligand activity (decision 4).
- GO:0008083 growth factor activity (IEA, generic InterPro): MARK_AS_OVER_ANNOTATED — GDF3 is a
  differentiation/patterning ligand and BMP antagonist, not a mitogen.
- GO:0030514 negative regulation of BMP signaling pathway (IDA): ACCEPT (core BP).
- GO:0030509 BMP signaling pathway (IBA): KEEP_AS_NON_CORE (GDF3's documented BMP interface is
  inhibitory; kept consistent with the negative-regulation row, no phylo overrule needed).
- Cytoplasm rows (EXP/IDA/IEA): KEEP_AS_NON_CORE (cytoplasm policy; expected cytoplasm_policy warning).
- Developmental process rows (skeletal, eye, fat cell, epidermal, cell-fate): KEEP_AS_NON_CORE.
- GO:0048513 animal organ development (ARBA IEA): TOO_GENERAL (entailed by eye development).
