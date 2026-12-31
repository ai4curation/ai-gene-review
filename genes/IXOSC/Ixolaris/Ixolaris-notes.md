# Ixolaris notes

## Review notes 2026-12-06

- UniProt resolution: the reviewed entry is `Q964Q0`/`IXOSP_IXOSC`, a
  165-residue precursor whose mature chain is a two-Kunitz secreted salivary
  anticoagulant. `just fetch-gene IXOSC Q964Q0 --alias Ixolaris` was used
  because the reviewed UniProt entry has no `GN` gene-symbol line.

- Deep research: `just deep-research-falcon IXOSC Q964Q0 --alias Ixolaris
  --fallback perplexity-lite` failed before creating any provider file. Falcon
  could not find `templates/gene_research_go_focused.md`; the fallback
  `deep-research-client` runtime exposed only the `claude_code` provider and
  rejected `perplexity`.

- Publication caching: `PMID:11986214`, `PMID:16807644` and `PMID:31133602`
  were cached locally. PubMed throttled `PMID:28734839`; that
  recombinant-expression methods paper was not needed for annotation support
  and was left uncited. `PMID:18042685` was already present on `main` and was
  not re-fetched.

- Primary molecular function: Francischetti et al. identified Ixolaris from an
  *Ixodes scapularis* salivary-gland cDNA library as a mature two-Kunitz
  protein and showed that recombinant Ixolaris inhibits tissue
  factor/FVIIa-induced activation of factor X with a picomolar `IC50`
  [source: PMID:11986214 "shown to inhibit factor VIIa (FVIIa)/tissue factor (TF)-induced factor X (FX) activation"].

- Scaffold/exosite mechanism: Ixolaris binds factor X and factor Xa as
  scaffolds for FVIIa/TF inhibition rather than mimicking the canonical TFPI
  active-site-cleft mechanism [source: PMID:11986214 "FX and FXa are scaffolds for Ixolaris in the inhibition of FVIIa/TF"]. Nazareth et al. report that the
  FXa-bound complex is mediated by the heparin-binding exosite rather than the
  FXa active-site cleft [source: PMID:16807644 "ixolaris does not bind to the active site cleft of FXa"].

- Factor X/FVIIIa mechanism: Monteiro et al. showed by calorimetry, SPR, ELISA
  and mutagenesis that Ixolaris binds both FX and FXa through the
  heparin-binding exosite/proexosite at approximately nanomolar affinity and
  blocks FVIIIa-dependent FX activation [source: PMID:18042685 "Ixolaris strongly inhibited FX activation by factor IXa in the presence but not in the absence of factor VIIIa"].

- Structural support: De Paula et al. solved the NMR structure of Ixolaris and
  described a dynamic second Kunitz domain that participates in the
  noncanonical, electrostatically guided interaction with the FX(a)
  heparin-binding exosite/proexosite [source: PMID:31133602 "Ixolaris consists of 2 Kunitz domains (K1 and K2)"].

- PANTHER/TreeGrafter issue: UniProt places Ixolaris in `PTHR45938:SF7`, a
  subfamily named for WFIKKN2, and the local fetch found TreeGrafter
  `PANTHER:PTN009189638` rows for `GO:0048019` receptor antagonist activity
  and `GO:0050431` transforming growth factor beta binding. Those activities
  fit mammalian WFIKKN/myostatin antagonism, not the experimentally
  characterized tick FX/FXa-binding anticoagulant. Treat both as likely
  PANTHER over-propagation and raise a candidate split or narrowing request for
  PTN009189638.

- The direct IDA evidence measures Ixolaris inhibition of host factor X
  activation by TF/FVIIa and FVIIIa-dependent FIXa, so the host-process
  assertion uses `GO:0030195` negative regulation of blood coagulation. The
  inter-organism fallback term `GO:0035821` modulation of process of another
  organism can wait for GO consensus on how to handle vector salivary
  anticoagulants.

## Process term and qualifier, 2026-12-15

The proposed IDA row and the core function now use GO:1900047, negative regulation of hemostasis. On 2026-12-15 QuickGO returned the live term record without a `taxonConstraints` field. The same endpoint returned `only_in_taxon Vertebrata` for the previous choice, GO:0030195. This revises the 2026-12-06 term choice above. [GO:1900047 constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:1900047/constraints) · [GO:0030195 constraints](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0030195/constraints)

The tick protein participates directly in regulation through its measured extracellular inhibitor activity. The host supplies the coagulation factors. The qualifier `involved_in` therefore applies to the regulatory process. GO:0035821, modulation of process of another organism, captures the cross-species relationship but leaves the physiological process and direction unspecified. [Ixolaris primary study](https://pubmed.ncbi.nlm.nih.gov/11986214/) · [GO annotation relations](https://geneontology.org/docs/go-annotations/)

## 2026-12-15 — Alignment with the Ixodes anticoagulant module

The proposed IDA rows and the core function now pair GO:0035821 (the affected
process belongs to another organism) with GO:1900047 (host hemostasis is inhibited).
The tick supplies Ixolaris and the vertebrate host supplies the coagulation
factors. Francischetti et al. found that recombinant Ixolaris reduced factor X
activation and blocked factor Xa generation by endothelial cells expressing
tissue factor. These assays support the tick protein's role in modulation of
another organism's process. [Primary study](https://pubmed.ncbi.nlm.nih.gov/11986214/)

Francischetti et al. also found similar inhibitory activity in tick saliva
fractions and recombinant Ixolaris fractions. The salivary-gland origin and
these assays support an inferred role during tick feeding. GO:0044003,
symbiont-mediated perturbation of host process, would ascribe the effect to
Ixolaris during the tick–host interaction itself. GO:0035821 matches the
module and the direct observation of a tick protein acting on vertebrate
factors in vitro. [Francischetti et al., Results](https://doi.org/10.1182/blood-2001-12-0237)
and [GO:0044003](https://amigo.geneontology.org/amigo/term/GO:0044003).

The Ixolaris connection in the module records which reaction is affected and in
which direction. It links the tick protein's inhibitory activity to reduced
initiation of the host extrinsic coagulation pathway.
[Ixodes anticoagulant module](../../../modules/ixodes_salivary_tissue_factor_pathway_inhibition.yaml)

After the Ixolaris and Penthalaris follow-ups merge, update the module notes
to reflect the process terms each gene review actually carries. For Ixolaris
the gene review pairs GO:0035821 and GO:1900047.
