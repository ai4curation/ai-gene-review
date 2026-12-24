# atg18 Atg18 / PTHR11227 notes

Reviewed on 2026-11-21 as part of the fungal PAINT family pass for
PTHR11227, the WIPI/PROPPIN Atg18/Atg21/Hsv2 family.

This ortholog has direct cached Atg18 literature; I accepted the experimentally grounded autophagy and vacuole/endosome rows while keeping narrow secondary budding-yeast observations out of the core summary.

Key family decision:

- PTN000132136 is the WIPI/PROPPIN root. Its PI3P binding,
  PI(3,5)P2 binding and protein-macromolecule adaptor activity rows fit
  Atg18 orthologs.
- The same root node is too broad for pexophagy, mitophagy, nucleophagy
  and glycophagy because those processes are seeded from individual
  paralogs and should not automatically descend to every fungal Atg18.
- GO:0034045 is obsolete and is better represented as GO:7770114
  phagophore membrane when the biological claim is just PAS
  recruitment.
- The fungal PTN000881190 node for GO:0000329 fungal-type vacuole
  membrane is sound for the reviewed ascomycete Atg18 proteins.

I also searched PubMed and the web on 2026-11-21 for `S. pombe
Atg18`, `atg18 autophagy`, and `PTHR11227 Atg18 PROPPIN`.
The search found the cached 2023-2024 C. albicans DNA-damage autophagy
papers and the 2026 S. cerevisiae Atg18-AIM paper, but no direct newer
Atg18-specific paper for C. glabrata, N. crassa, or A. fumigatus.

## Correction, 2026-12-24: selective autophagy rows

The second bullet under "Key family decision" says that PTN000132136 is too broad for four kinds of
selective autophagy. An audit of the over-annotation calls upheld this for one of them only.

- GO:0044804 nucleophagy (IBA) is now KEEP_AS_NON_CORE. In a 2026 study of S. pombe nucleophagy,
  cells lacking atg18 (atg18a in the paper) had nuclear envelope defects after nitrogen starvation
  [PMID:41917004 "Other autophagy mutants, including atg1Δ, atg13Δ, atg9Δ, atg14Δ, atg2Δ, atg18aΔ,
  and atg18bΔ, also exhibited NE aberrations after nitrogen starvation (Supplementary Fig. 5a, b)."].
- GO:0061723 glycophagy (IBA) stays MARK_AS_OVER_ANNOTATED. The only seed is Drosophila Atg18a, and
  no study of glycogen autophagy in fission yeast was found. It is also disputed whether this yeast
  makes glycogen: a genome comparison reports that the fission yeasts lost the pathway
  (PMID:21511999), while a study of spores reports that glycogen accumulates (PMID:38889144).
- In the tree, the seeds of the nucleophagy row sit in both branches below the node, and two of the
  three are orthologs of atg18. The argument that these processes come only from paralogs therefore
  does not hold for S. pombe Atg18.
