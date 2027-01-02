# EPHB3 (P54753) review notes

## Search scope

No provider deep-research file was generated for this gene. Literature was gathered by hand:

- PubMed query `EphB3[Title] AND (ephrin OR axon OR palate OR crypt OR spine OR synapse OR thymus
  OR urorectal)` (37 hits, 2026-12-10); relevant papers fetched with `just fetch-pmid`.
- `Bohme B[Author] AND HEK2` and `LERK-2 AND human embryonal kinase 2`, to find the paper that
  identified the HEK2 ligands (see the PMID:8397371 problem below).
- Aliases checked against UniProt (ETK2, HEK2, TYRO6).
- QuickGO look-ups of the mouse Ephb3 (P54754) experimental annotations behind the ISS and
  Ensembl-ortholog rows.
- `EPHB3-phylo.yaml` for every IBA row; precedent reviews EPHA2, EPHA3, EPHA4.

Papers read: PMID:8397371, 8798744, 8947026, 9484836, 9674711, 9990854, 12408869, 14691139,
15223334, 15536074, 17719550, 19032981, 19598115, 22314363, 32296183, 36115835.

## Ligand class

- HEK2 (EPHB3) binds and is activated by LERK-2 (ephrin-B1) and binds LERK-5 (ephrin-B2)
  [source: PMID:8798744 "Within the group of LERKs, LERK-2 and -5 were shown to bind to HEK2"] [source: PMID:8798744 "Membrane-bound and soluble forms of LERK-2 were demonstrated to signal through HEK2 as judged by receptor phosphorylation"].
- Ephrin-B3 binds EphB3 with high affinity [source: PMID:9484836 "binding studies with the five receptors known to bind other transmembrane ligands only revealed a high affinity interaction of ephrin-B3 with EphB3"] (mouse proteins).
- Ephrin-B1 stimulation of EphB3 in 293 cells inhibits integrin-mediated adhesion
  (kinase-dependent) and directional migration (kinase-independent) [source: PMID:15536074 "inhibition of integrin-mediated cell adhesion and induction of cell rounding was kinase-dependent"] [source: PMID:15536074 "both KD- and WT-EphB3 significantly inhibited directional cell migration"].
- So GO:0005005 (transmembrane-ephrin receptor activity) is the right ligand-class term.

## The PMID:8397371 rows

Four UniProt IDA rows (ephrin receptor activity, plasma membrane, regulation of cell-cell
adhesion, ephrin receptor signaling pathway) cite PMID:8397371, a 1993 PCR-cloning paper. Its
abstract describes cloning, chromosomal mapping, Northern blots and an immunoprecipitation
kinase assay ("In a protein kinase assay with HEK 2-specific immunoprecipitates from the human
epidermoid carcinoma cell line A431, a protein of 130 kDa was found phosphorylated"). The
ephrin/LERK ligand family was first described in 1994, after this paper, so it cannot contain
ligand identification or ligand-induced adhesion. The UniProt entry nevertheless attributes
"IDENTIFICATION OF EFNB1 AND EFNB2 AS LIGANDS, AND AUTOPHOSPHORYLATION" to this citation
(RN [1]). The 1996 paper by the same group (PMID:8798744; title "Cell-cell adhesion mediated by
binding of membrane-anchored ligand LERK-2 to the EPH-related receptor human embryonal kinase 2
promotes tyrosine kinase activity") reports exactly those findings and is the candidate
intended reference. Recorded as a WRONG_REFERENCE source defect, PROBABLE, CHECK, for UniProt.
I read abstracts only for both papers.

## Signalling and biology

- Tyr-614 is the major autophosphorylation and docking site for rasGAP, Crk and Fyn
  [source: PMID:9674711 "a single amino acid substitution (Y614F) clearly reduces the phosphotyrosine content of HEK2 and abrogates its ability to bind rasGAP, Crk and Fyn"].
- Forward signalling for palate growth (mouse) [source: PMID:19032981 "We demonstrate that forward signalling is essential for palatogenesis"].
- Corpus callosum (mouse Sek4 = Ephb3) [source: PMID:8947026 "sek4 mutants have defects in corpus callosum formation"].
- Intestinal crypt positioning (mouse) [source: PMID:12408869 "In adult EphB3(-/-) mice, Paneth cells do not follow their downward migratory path, but scatter along crypt and villus"].
- Vascular remodelling (mouse, with EphB2) [PMID:9990854]; urorectal development [PMID:15223334];
  thymic epithelium [PMID:19598115]; spines [PMID:14691139].
- NSCLC: forced activation suppresses migration and metastasis via RACK1/PP2A/Akt
  [source: PMID:22314363 "Forced activation of EphB3 kinase in EphB3-overexpressing non-small-cell lung cancer cells inhibits cell migratory capability in vitro as well as metastatic seeding in vivo"].

## Rows whose source is doubtful

- Regulation of axonogenesis (mouse IDA, PMID:17719550): the abstract is about
  alpha-chimerin mediating ephrinB3/EphA4 forward signalling; EphB3 is not mentioned. Not
  enough to allege an error; the human rows are judged on the biology (UNDECIDED).

## Interactome rows

- PMID:36115835 measured PDZ domain affinities for PDZ-binding motif peptides; EPHB3 carries a
  C-terminal PDZ-binding motif (UniProt MOTIF 996..998), and all 17 partners are PDZ proteins.
  The EPHB3 pairs are in the dataset, not named in the text.
- PMID:32296183 (HuRI, yeast two-hybrid) partners HSF2BP and HPCAL1 have no functional link to
  EPHB3.

## Review round 1 (PR 8230)

- GO:0022407 regulation of cell-cell adhesion (IDA, PMID:8397371): KEEP_AS_NON_CORE changed to MODIFY → GO:0022409 positive regulation of cell-cell adhesion, matching the direction rule used on the other regulation rows and the ligand-class row on the same disputed reference. Like that row, the refinement rests on the candidate replacement paper PMID:8798744, and both reasons now say so. GO:0098742 (mediating adhesion) was considered and not used: the abstract reports adhesion as an effect of ligand binding.
- Reactome GO:0005576 and GO:0005829 rows: UNDECIDED changed to MARK_AS_OVER_ANNOTATED (EPHB2-derived cleavage events applied to the whole EPHB set).
- Added `full_text_request` items on both GO:0050770 rows (PMID:17719550) and on the PMID:8397371 quote in both WRONG_REFERENCE defects.

## Follow-up (after PR 8230 merged)

- The GO:0022407 reason no longer names GO:0098742, which is obsolete; the round-1 note above refers to the same retired term and is kept as a record of what was considered.

## Dependence-receptor function (candidate papers for a future fetch)

EphB3 has been reported to act as a dependence receptor, triggering cell death in the absence of
its ephrin-B ligand after CNS injury. None of these papers is cached yet and none supports an
annotation here; they are listed for a future fetch and review:

- PMID:24810043 — EphrinB3 blocks EphB3 dependence receptor functions to prevent cell death following traumatic brain injury (2014).
- PMID:26469970 — EphB3 receptors function as dependence receptors to mediate oligodendrocyte cell death following contusive spinal cord injury (2015).
- PMID:29311672 — EphB3 signaling induces cortical endothelial cell death and disrupts the blood-brain barrier after traumatic brain injury (2018).
- PMID:33305261 — EphB3 interacts with initiator caspases and FHL-2 to activate dependence receptor cell death in oligodendrocytes after brain injury (2020).
