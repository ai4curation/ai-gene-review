# PP_2262 in the KT2440 Glp-like ABC importer

PP_2262 is a predicted inner-membrane permease in Pseudomonas putida KT2440. It is expected to form the translocation pathway with PP_2263, receive solute from the periplasmic protein PP_2264 and couple transport to the neighboring ATPases PP_2260 and PP_2261. Its similarity to Rhizobium GlpP supports glycerol as a candidate substrate.

Ding et al. identified a glycerol uptake system in *Rhizobium leguminosarum* bv. *viciae*. The VF39SM sequence deposit JN390944 includes both membrane components and the binding protein. PP_2262 matches GlpP (G3LHZ0) at 193 of 287 aligned residue pairs. The comparisons include both permeases in crossed pairs, plus the *Bacillus subtilis* pectin-utilization receptor YtcQ and the *Escherichia coli* glycerol-3-phosphate receptor UgpB. The paired permease matches identify distinct GlpP and GlpQ counterparts in this locus. [Ding et al.](https://pubmed.ncbi.nlm.nih.gov/22343359/) · [Sequence comparisons and locus](../PP_2264/PP_2264-bioinformatics/RESULTS.md)

Che et al. detected PP_2264 by proteomics and reported increased abundance in CrcY- or CrcZ-overexpressing KT2440 cells. Searching the three locus tags with glycerol, sugar, binding and uptake located this abundance study and the characterized *Rhizobium* system. The KT2440 paper provides no substrate-binding or transport measurement for these proteins. Nikel et al. describe a separate GlpF-mediated glycerol uptake route in KT2440. That facilitator supplies the uptake step of the existing glycerol catabolism module. [Che et al., Table S3](https://doi.org/10.1186/s13068-025-02707-5) · [Nikel et al.](https://pubmed.ncbi.nlm.nih.gov/25827416/) · [GlpF–GlpK–GlpD module](../../../modules/bacterial_glycerol_uptake_catabolism.yaml)

Glycerol is the leading substrate prediction. The contribution of the native ABC system to glycerol uptake and the ligand specificity of PP_2264 have not been measured.

The [PP_2264 review](../PP_2264/PP_2264-ai-review.yaml) proposes “ABC-type glycerol transporter activity” for the assembled importer to which this permease contributes.
