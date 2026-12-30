# INHBC (inhibin beta C chain / activin beta-C, P55103) — curation notes

## Identity / architecture
- UniProt P55103, 352 aa precursor; signal peptide (1-18), propeptide (19-236), mature **inhibin beta C chain** (237-352). TGF-beta family cystine-knot cytokine (IPR001318 Inhibin_betaC, IPR029034, Pfam PF00019) [source: file:human/INHBC/INHBC-uniprot.txt "Belongs to the TGF-beta family"].
- PANTHER PTHR11848:SF130 INHIBIN BETA C CHAIN.
- Cloned from human **liver**; ~53% identity to activin beta-B, 51% to beta-A [source: PMID:7826378 "53% amino acid identity to the activin beta B and 51% identity to the activin beta A chain"]. Tissue-enriched in liver (HPA); also expressed in benign prostatic hyperplasia [source: file:human/INHBC/INHBC-uniprot.txt "Expressed in benign prostatic hyperplasia"].

## Core biology — poorly characterised
INHBC is a **beta subunit**: homodimer = **activin C**; can heterodimerise (e.g. activin AC, BC) [source: file:human/INHBC/INHBC-uniprot.txt "Activins are homo- or heterodimers of beta subunits only"]. Its signalling role is **poorly defined and partly antagonistic to activin A**. Homodimeric activin C has weak/unclear receptor-activating activity; activin AC heterodimer can signal through ALK4 and ALK7 [source: PMID:38533769 "ActAC, can signal through both ALK4 and ALK7"], and the related ActC/ActE homodimers are resistant to follistatin [source: PMID:38533769 "we established that ActC and ActE are resistant to antagonism by follistatin family antagonists"].
- We have **no dedicated functional paper** establishing a receptor-activating (agonist) role for homodimeric activin C in humans; only a cloning paper [PMID:7826378] and tissue-expression data [file:human/INHBC/INHBC-uniprot.txt]. Per campaign guidance, do NOT assert cytokine/receptor-ligand activity as a CORE function.

## Annotation decisions
- **GO:0005125 cytokine activity (IBA)** — TGF-beta-family-node propagation; kept non-core (INHBC is a secreted TGF-beta ligand, but its agonist signalling is not established). No core cytokine claim.
- **GO:0008083 growth factor activity (IEA InterPro)** — family classification; kept non-core.
- **GO:0005179 hormone activity (IEA InterPro IPR001318)** — "hormone activity" is an endocrine (inhibin/alpha) concept; a beta-C subunit is not an endocrine hormone → MARK_AS_OVER_ANNOTATED (generic InterPro2GO mapping).
- **GO:0005160 transforming growth factor beta receptor binding (TAS PMID:7826378)** — the cited paper is a *cloning* paper (degenerate PCR + sequence homology); it does NOT assay receptor binding. Activin-C receptor engagement is poorly characterised → MARK_AS_OVER_ANNOTATED (TAS not backed by a receptor-binding assay).
- **GO:0007178 cell surface receptor protein ser/thr kinase signaling pathway (IBA)** — kept non-core (if activin C signals it is via this pathway, but homodimer activity is unestablished).
- **GO:0005576 extracellular region** (IBA, IEA, TAS) — Secreted, well supported → ACCEPT.

## No core MF with a confident GO id
Because no receptor-activating or endocrine activity is established, the core-function MF is left as the broad TGF-beta-family secreted-ligand classification (cytokine activity) marked as the best-available but low-confidence; the signalling output is a genuine knowledge gap (needs wet-lab characterisation of homodimeric activin C receptor use and downstream SMAD response).
