# LIFR (human, UniProt P42702) — review notes

Reviewed 2026-12-23. Status DRAFT. All 70 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

LIFR (gp190, LIFRbeta), the signalling chain that pairs with gp130 in several gp130-family receptors
[source: file:human/LIFR/LIFR-uniprot.txt "Functions as a membrane-bound signal-transducing subunit either in complex with IL6ST/gp130 or as part of the ciliary neurotrophic factor receptor (CNTFR) complex composed by CNTFR, IL6ST/gp130 and LIFR"].
It binds LIF, OSM and CT-1 directly, and CNTF, CLCF1 and CRLF1-CLCF1 through CNTFR
[source: file:human/LIFR/LIFR-uniprot.txt "Signal transmission is initiated either by binding directly to cytokines, such as OSM or LIF or CTF1, or through the binding of other cytokines, like CNTF, CLCF1 or the heterodimeric complex CRLF1-CLCF1 to the non-signaling receptor CNTFR"],
engaging site 3 of each ligand
[source: file:human/LIFR/LIFR-uniprot.txt "Engages sites 3 of ligands cytokines"].

- LIF receptor and type I OSM receptor: the same LIFR-gp130 heterodimer
  [source: PMID:8999038 "A biologically active OSM receptor has been previously described that consists of a heterodimer of leukemia inhibitory factor receptor (LIFR) and gp130."]
  [source: PMID:8999038 "This LIFR.gp130 complex is also a functional receptor for LIF."]
  [source: PMID:39532904 "While type I OSM receptor complex is formed by glycoprotein 130 (gp130) heterodimerization with Leukemia Inhibitory Factor receptor (LIFR), type II OSM receptor complex is composed of gp130 and OSM receptor (OSMR)."].
- CNTF receptor: CNTFR presents the ligand and does not signal; gp130 and LIFR carry the signal
  [source: PMID:12643274 "Human CNTF elicits cellular responses by induction of a receptor complex consisting of the CNTF alpha-receptor (CNTFR), which is not involved in signal transduction, and the beta-receptors gp130 and leukemia inhibitory factor receptor (LIFR)."].
  CLCF1 uses the same CNTFR-gp130-LIFR receptor (UniProt quote above).
- CT-1 receptor
  [source: PMID:9030543 "In the present study we show that CT-1 activates its receptor expressed at the surface of a human neural cell line by recruiting gp130 and gp190/leukemia inhibitory factor receptor beta, as shown by analyzing their tyrosine phosphorylation level."].

## Sources and limits

- `LIFR-uniprot.txt`: FUNCTION (both isoforms), SUBUNIT, INTERACTION, SUBCELLULAR LOCATION,
  ALTERNATIVE PRODUCTS, the WSXWS and box 1 DOMAIN notes, and the DISEASE block (Stuve-Wiedemann
  syndrome 1).
- Cached publications for the GOA PMIDs; full text is cached for PMID:18775332, PMID:23533145,
  PMID:36930708 and PMID:39532904, the rest are abstract-only, which each `reference_review` states.
- reactome.org was blocked, so the Reactome plasma-membrane rows were judged on their event ids and
  the UniProt location, not on the event pages.
- No PANTHER/phylo extract (PANTHER data unreachable), so no IBA row is overruled.
- No provider deep research.

## Decisions

- Core: LIF receptor activity and OSM receptor activity in the LIFR-gp130 complex, CNTF receptor
  activity (contributes_to) in the CNTF receptor complex, the LIF, OSM and CNTF signalling pathways,
  and the plasma membrane.
- `GO:0140370` (IDA, PMID:39532904) ACCEPT. GO defines GO:0140370 as the gp130-LIFR complex, so the
  term fits LIFR as defined, but labels it "type II oncostatin-M receptor complex", the reverse of
  the literature (gp130-LIFR is the type I receptor; quote above). GO:0005900 has the mirror problem
  (defined as gp130-OSMR, labelled type I). The row is accepted by definition rather than repointed by
  label, and the label swap is raised with GOC (filed in the gp130 GO-CAM reviews, and a suggested
  question here).
- `GO:0005125` cytokine activity (IDA, PMID:11294841) REMOVE, recorded as a UniProt source defect
  (WRONG_TERM, requested change CHECK). LIFR is a receptor
  [source: file:human/LIFR/LIFR-uniprot.txt "Cell membrane {ECO:0000305|PubMed:1915266}; Single-pass type I membrane protein."],
  and the cited paper, on the CLCF1 composite cytokine signalling through gp130 and LIFR, already
  supports this gene's coreceptor activity and cytokine-mediated signalling rows. The full text was not
  read, so GO:0015026 coreceptor activity is named only as the candidate intended term.
- Secreted isoform 2: not a cytokine either; by similarity to mouse it is thought to act as an
  inhibitor
  [source: file:human/LIFR/LIFR-uniprot.txt "Could inhibit the biological activity of LIF by blocking its binding to receptors on target cells."].
  The untagged extracellular region row is kept as non-core for this isoform, with a suggested question
  on tagging it.
- Bare `GO:0005515` protein binding rows REMOVE under the protein-binding policy, partners named.
- Membrane, signaling receptor complex, cell surface receptor signalling and response to cytokine
  TOO_GENERAL against the specific terms accepted here. Extracellular exosome (HDA, prostatic
  secretion proteomics) MARK_AS_OVER_ANNOTATED.
