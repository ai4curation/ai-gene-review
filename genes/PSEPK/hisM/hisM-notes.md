# HisM in KT2440 arginine uptake

In KT2440, ArgT (PP_4486), HisQ (PP_4485), HisM (PP_4484) and HisP (PP_4483) occupy one reverse-strand neighborhood in that order. Their KEGG orthologs are K10022, K10024, K10023 and K10025. The homologous PAO1 set contains AotJ, AotQ, AotM and AotP, with the additional AotO between AotM and AotP. The ABC-membrane domain of HisM is distinct from the nucleotide-binding domain supplied by HisP. [KT2440 locus](https://rest.kegg.jp/get/ppu:PP_4483+ppu:PP_4484+ppu:PP_4485+ppu:PP_4486) and [PAO1 locus](https://rest.kegg.jp/get/pae:PA0888+pae:PA0889+pae:PA0890+pae:PA0891+pae:PA0892)

The KT2440 GO:0006865 TreeGrafter row points to PTN002411752. The PANTHER v20 family record identifies that leaf as PAO1 AotM (PA0890, G3XCZ5) in PTHR30450:SF2. This identifies the donor used for comparison. The evidence for its substrate range comes from uptake experiments. [PANTHER family record](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30450) and [extracted leaf fields](hisM-bioinformatics/tree-leaf.txt)

To reproduce the leaf record from the family JSON, run:

```sh
curl -fsSL 'https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30450' |
  jq -r '.search as $s | .. | objects | select(.persistent_id? == "PTN002411752") | [$s.product.source, ($s.product.version | tostring), .prop_sf_id, .persistent_id, .gene_symbol, .node_name] | join(" ")'
```

In KT2440, deletion of argT impaired growth with L-arginine as the nitrogen source (Figure 7a). Removing artJ as well accentuated that defect. These experiments concern the receptor. They do not isolate HisM or measure transport kinetics. [Native growth experiment](https://pubmed.ncbi.nlm.nih.gov/32788689/)

Nishijyo et al. compared uptake in P. aeruginosa derivatives with and without the aot genes. The system supplied arginine-inducible uptake of arginine and ornithine, without a corresponding contribution to lysine uptake. [PAO1 transport study](https://pubmed.ncbi.nlm.nih.gov/9791103/)

The rei2-7 insertion disrupted ArgT (PP_4486). Whole-cell radiolabeled lysine uptake fell to about 30% of the parental rei2 rate in the two transporter mutants. Revelles et al. mapped the ArgT insertion and reported uptake in the Results under “Efficient lysine transport is required for full expression of the davDT operon”. HisM is encoded in the same cluster. The effect of this insertion can include downstream genes. [Native uptake study](https://doi.org/10.1128/JB.186.11.3439-3446.2004)

The KT2440 ArgT insertion implicates the native locus in lysine uptake. Lysine specificity cannot be transferred from the PAO1 Aot assay. Fernández et al. measured binding by purified PAO1 AotJ in Figure 5. AotJ bound L-arginine and showed no detectable affinity for L-ornithine despite the whole-system ornithine uptake result. Receptor binding alone therefore does not explain that substrate range. [Fernández et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6829864/)

Schmidt et al. compared growth of KT2440 insertion mutants on nitrogen sources. The PP_4483–PP_4486 transporter genes showed a marked arginine phenotype and only a mild ornithine fitness defect (−0.44). A fitness effect cannot establish direct ornithine transport through HisM. The physiological contributions to ornithine and histidine uptake remain open. [Schmidt et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9004399/)

Schmidt et al. tested lysine in the BarSeq study and reported a significant phenotype for PP_4483–PP_4486 only on arginine. Barrientos-Moreno et al. likewise found little change in ΔargT growth on other basic amino acids. The strong L-lysine carbon-source phenotype in their Supplementary Figure S6 was in ΔoccT. Their mention of lysine uptake by the ArgT system cites Revelles et al. [Schmidt et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9004399/) and [Barrientos-Moreno et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7423604/)

The Revelles experiment measured whole-cell lysine influx directly. In addition to rei2-7 at PP4486, the authors mapped rei2-6 to PP0283 in a second ABC system, and both mutants retained measurable uptake. A second route could support growth when flux through one route falls. The two systems are shown in Figure 5. These data support a lysine role for the ArgT locus more directly than growth measures do. The inference to HisM rests on its place in that complex and remains subject to polarity of the insertion. [Revelles et al., Results and Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC415776/)
