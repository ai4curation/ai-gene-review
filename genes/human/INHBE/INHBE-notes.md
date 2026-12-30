# INHBE (inhibin beta E chain / activin beta-E, P58166) — curation notes

## Identity / architecture
- UniProt P58166, 350 aa precursor; signal peptide (1-19), propeptide (20-236), mature **inhibin beta E chain** (237-350). TGF-beta family cystine-knot cytokine (IPR001318 Inhibin_betaC, IPR029034, Pfam PF00019) [source: file:human/INHBE/INHBE-uniprot.txt "Belongs to the TGF-beta family"].
- PANTHER PTHR11848:SF6 INHIBIN BETA E CHAIN. Tissue-enriched in **liver** (HPA).

## Core biology — a genuine ALK7 agonist (hepatokine)
INHBE is a **beta subunit**; its homodimer = **activin E**, a liver-secreted metabolic ligand. Unlike INHBC, activin E signalling IS now characterised:
- **Activin E signals specifically through ALK7 (ACVR1C)**, using the canonical type II activin receptors ActRIIA/ActRIIB, and activates SMAD2/3 — i.e. a bona fide receptor-activating (agonist) cytokine [source: PMID:38533769 "ActE signaled specifically through ALK7, utilized the canonical activin type II receptors, ActRIIA and ActRIIB, and was resistant to the extracellular antagonists follistatin and WFIKKN"] [source: PMID:38533769 "ActE invoked a SMAD2/3 response via ALK7, like ActC"] [source: PMID:38533769 "our results establish ActE as a specific signaling ligand which activates the type I receptor, ALK7"].
- Metabolic role (liver-adipose axis): [source: file:human/INHBE/INHBE-uniprot.txt "Activin E is a homodimer of INHBE secreted by the liver that plays a crucial role in regulating metabolic homeostasis particularly in lipid metabolism and energy homeostasis"] [source: file:human/INHBE/INHBE-uniprot.txt "Plays a central role in the regulation of adipose tissue lipolysis by preventing the influx of fatty acids from adipose tissue into the liver"] [source: file:human/INHBE/INHBE-uniprot.txt "signals via ACVR1C to activate SMAD2/3 signaling, suppressing PPARG target genes in adipose tissue"].
- Because activin E IS a receptor-activating ligand, GO:0005125 cytokine activity is an appropriate CORE MF here (contrast with INHBC).

## Chosen core MF (OLS-grounded)
- **GO:0005125 cytokine activity** (OLS: soluble extracellular product that interacts with a receptor to change receptor activity controlling survival/growth/differentiation) — core; activin E activates ALK7/SMAD2/3.
- Core process: GO:0007178 cell surface receptor protein ser/thr kinase signaling pathway; GO:1904178 negative regulation of adipose tissue development (metabolic role).

## Annotation decisions
- **GO:0005125 cytokine activity** (IBA, IEA from mouse O08717, ISS) — ACCEPT (core; agonist established by PMID:38533769).
- **GO:0005179 hormone activity (IEA InterPro IPR001318)** — generic InterPro2GO; activin E is a metabolic cytokine/hepatokine acting via a receptor, not a classic endocrine "hormone activity" molecule → MARK_AS_OVER_ANNOTATED (cytokine activity is the better MF).
- **GO:0008083 growth factor activity (IEA InterPro)** — family classification; kept non-core.
- **GO:0005576 extracellular region** (IBA, IEA, ISS) — Secreted → ACCEPT.
- **GO:0031012 extracellular matrix (HDA PMID:25037231)** — single high-throughput ECM-proteomics detection in colon-cancer/liver samples; consistent with a secreted protein but peripheral → KEEP_AS_NON_CORE (supported by UniProt "Secreted"; the proteomics paper does not name INHBE in its abstract).
- **GO:0007178 cell surface receptor protein ser/thr kinase signaling pathway (IBA)** — ACCEPT (core; activin E uses this pathway via ALK7).
- **GO:1904178 negative regulation of adipose tissue development** (IEA + ISS from mouse O08717) — ACCEPT; supported by the characterised liver-adipose metabolic role (mouse Inhbe functional data + UniProt FUNCTION).

## Not an antagonist (contrast with INHA/INHBC)
Activin E is an agonist, not an antagonist; it is resistant to follistatin/WFIKKN. So the agonist cytokine framing is correct here — this is where the inhibin-antagonist caution does NOT apply.
