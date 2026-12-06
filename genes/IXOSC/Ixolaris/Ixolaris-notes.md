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
  [PMID:11986214, "shown to inhibit factor VIIa (FVIIa)/tissue factor
  (TF)-induced factor X (FX) activation"].

- Scaffold/exosite mechanism: Ixolaris binds factor X and factor Xa as
  scaffolds for FVIIa/TF inhibition rather than mimicking the canonical TFPI
  active-site-cleft mechanism [PMID:11986214, "FX and FXa are scaffolds for
  Ixolaris in the inhibition of FVIIa/TF"]. Nazareth et al. report that the
  FXa-bound complex is mediated by the heparin-binding exosite rather than the
  FXa active-site cleft [PMID:16807644, "ixolaris does not bind to the active
  site cleft of FXa"].

- Factor X/FVIIIa mechanism: Monteiro et al. showed by calorimetry, SPR, ELISA
  and mutagenesis that Ixolaris binds both FX and FXa through the
  heparin-binding exosite/proexosite at approximately nanomolar affinity and
  blocks FVIIIa-dependent FX activation [PMID:18042685, "Ixolaris strongly
  inhibited FX activation by factor IXa in the presence but not in the absence
  of factor VIIIa"].

- Structural support: De Paula et al. solved the NMR structure of Ixolaris and
  described a dynamic second Kunitz domain that participates in the
  noncanonical, electrostatically guided interaction with the FX(a)
  heparin-binding exosite/proexosite [PMID:31133602, "Ixolaris consists of 2
  Kunitz domains (K1 and K2)"].

- PANTHER/TreeGrafter issue: UniProt places Ixolaris in `PTHR45938:SF7`, a
  subfamily named for WFIKKN2, and the local fetch found TreeGrafter
  `PANTHER:PTN009189638` rows for `GO:0048019` receptor antagonist activity
  and `GO:0050431` transforming growth factor beta binding. Those activities
  fit mammalian WFIKKN/myostatin antagonism, not the experimentally
  characterized tick FX/FXa-binding anticoagulant. Treat both as likely
  PANTHER over-propagation and raise a candidate split or narrowing request for
  PTN009189638.

- Following the Penthalaris and Salp14 reviews, the host-process assertion uses
  `GO:1900047` negative regulation of hemostasis rather than `GO:0030195`
  negative regulation of blood coagulation for this I. scapularis salivary
  anticoagulant. `GO:1900047` captures the direct host-hemostasis process, and
  the inter-organism fallback term `GO:0035821` modulation of process of
  another organism can wait for GO consensus on how to handle vector salivary
  anticoagulants.
