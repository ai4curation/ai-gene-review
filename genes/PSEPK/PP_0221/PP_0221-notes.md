# PP_0221 evidence notes

## KT2440 locus and substrate

PP_0221 is the predicted binding subunit of the PP_0219–PP_0221 importer. Its ligand pocket is divergent. BiGG iJN1463 lists both triplets in METabcpp and METDabcpp. The L-methionine reaction also includes an alternative Yhd transporter. These are gene–reaction rules, so they establish the model assignment but leave locus-specific flux and ligand preference open. Searches for `PP_0221`, `KT2440` and methionine uptake or binding found model assignments and homolog studies. I found no direct ligand or stereospecific transport assay on this KT2440 protein. [BiGG L-methionine reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/METabcpp) · [BiGG D-methionine reaction](https://biggdata.ucsd.edu/models/iJN1463/reactions/METDabcpp)

Nguyen et al. resolve the ligand contacts in E. coli MetQ (4YAH). The E. coli system provides a biochemical comparator for the two predicted KT2440 systems. Its measured affinity and D/L preference are specific to the assayed protein. [Structural comparison](../metQ/metQ-bioinformatics/RESULTS.md) · [E. coli transport structure](https://pubmed.ncbi.nlm.nih.gov/30352853/) · [Binding and transport selectivity](https://doi.org/10.1016/j.jbc.2025.110493)

The ARBA-based location implies lipid anchoring. Cys19 lies in a hydrophobic signal region, but SignalP places the mature chain at Ala25, downstream of that cysteine. A periplasm-facing receptor can be soluble or tethered. Evidence for the mature N terminus or acylation is needed to decide membrane residence. [E. coli methionine-bound receptor](https://www.rcsb.org/structure/4YAH)

The bacterial methionine cycle describes intracellular metabolism downstream of uptake. Transport supplies free methionine from outside the cell. [Module boundary](../../../modules/bacterial_methionine_cycle.yaml)

In wild-type E. coli 4YAH, Asn229 contacts the amino and carboxyl groups of bound L-methionine. KT2440 MetQ retains ten of twelve pocket residues, including Asn214. PP_0221 retains seven, with Ile221 at the aligned position. These comparisons inform the ligand hypothesis. Neither the single substitution nor overall pocket identity establishes D/L transport selectivity. [4YAH primary study](https://pubmed.ncbi.nlm.nih.gov/25803078/)

The Falcon and Perplexity research providers were unavailable in this runtime. The primary papers and database records were checked manually.

The KT2440 FEBA lookup returned no accessible data source for this locus.
