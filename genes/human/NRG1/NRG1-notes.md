# NRG1 notes

## 2026-12-10 NRG family review

`just deep-research human NRG1 --provider perplexity` could not run in this
checkout because the wrapper reported that only `claude_code` was configured.
No `NRG1-deep-research-*` file was written, so this review used the cached
GOA/UniProt/PAINT context and the cached publications seeded from existing
GOA references.

NRG1 is the best-characterized vertebrate neuregulin in PTHR11100. UniProt
summarizes the biochemical core as direct ligand activity for ERBB3 and ERBB4,
and the discovery papers support an EGF-domain ligand that activates ERBB
receptor tyrosine kinases. Later papers add specialized facets: direct integrin
binding of the EGF-like domain modulates ERBB3 phosphorylation [source: PMID:20682778 "Mutating all three Lys residues to Glu (the 3KE mutation) did not affect the ability of NRG1 to bind to ErbB3 but markedly reduced the ability of NRG1 to induce ErbB3 phosphorylation and AKT and Erk1/2 activation"], apically secreted
heregulin can be segregated from basolateral ErbB2/3/4 receptors in airway
epithelia until injury [source: PMID:12646923 "heregulin-alpha is present exclusively in the apical membrane and the overlying airway surface liquid, physically separated from erbB2-4"], and NRG1beta reverses CA1
long-term potentiation by internalizing surface GluA1-containing AMPA receptors
[source: PMID:16221846 "NRG-1beta stimulates the internalization of surface glutamate receptor 1-containing AMPA receptors"].

The broad developmental rows were kept as non-core when their cached paper
supports a developmental output of NRG1/ErbB signaling rather than a direct
molecular activity of the ligand. The cached full text for PMID:17336907
places NRG1 downstream of Notch and EphrinB2 during trabecular development
[source: PMID:17336907 "NRG1 expression and activity was markedly reduced in Notch1 and RBPJk embryos, indicating that Notch and NRG1/ErbB signaling interact during trabecular development"]. The `GO:0003712` row from PMID:15073182 was left
unresolved because the abstract assigns E2F-promoter binding and transcriptional
coregulation to Ebp1, whereas the `GO:0045892` row was kept because heregulin acts
upstream of Ebp1-mediated transcriptional repression.
