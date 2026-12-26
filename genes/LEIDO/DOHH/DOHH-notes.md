# DOHH curation notes

- `just fetch-gene LEIDO DOHH` created the D9IFD5 review seed, UniProt record and GOA rows. The GOA snapshot contains six rows: direct and electronic annotations to deoxyhypusine monooxygenase activity, peptidyl-hypusine biosynthetic process, direct iron ion binding, and a broad TreeGrafter oxidoreductase row.
- The existing publication cache already held PMID:22438895, so `just fetch-gene-pmids LEIDO DOHH` did not need to write or refresh a publication file.
- `just deep-research-falcon LEIDO DOHH --fallback perplexity-lite` could not generate a provider deep-research report in this checkout because the Falcon and Perplexity providers were unavailable. I recorded the manual synthesis in `DOHH-deep-research-manual.md` instead of creating a fabricated provider file.
- `just mod-description-deep-research LEIDO DOHH` had no LEIDO model-organism provider to run.
- Chawla et al. 2012 is the direct L. donovani DOHH characterization paper. It shows that recombinant LdDOHH hydroxylates eIF5A-deoxyhypusine, that the enzyme binds iron and needs iron for full activity, and that deleting the parasite-enriched insertion between the two HEAT-repeat domains strongly reduces activity.
- D9IFD5 is a PTHR12697:SF5 deoxyhypusine hydroxylase member. This checkout has a PTHR12697 reviewed-entry inventory and metadata, but no cached PAINT TSV from which to name an IBD node; I therefore treated the PANTHER-derived oxidoreductase row as a TreeGrafter specificity issue, not a GO-Central IBA propagation defect.

## Enzyme, assay substrate and PAINT placement

The paper identifies the enzyme as *L. donovani* DOHH. “We present here the molecular and structural basis of the function of DOHH from the protozoan parasite, Leishmania donovani, which causes visceral leishmaniasis.” The recombinant protein carried a His tag. “A ~42 kDa recombinant protein with a His-tag was obtained by heterologous expression of DOHH in Escherichia coli.” [Chawla et al., PMID:22438895](https://doi.org/10.1371/journal.pone.0033138)

The substrate in Figure 3D was human eIF5A. “The activity assay for DOHH was performed using human eIF5A ([3H]Dhp), obtained by carrying out the deoxyhypusine synthase reaction using human DHS in vitro, as the substrate. Figure 3D shows the [3H]hypusine formation with increasing concentration of recombinant DOHH.” This establishes the hydroxylation reaction. The module places D9IFD5 in its second step, `dohh_hydroxylation`. [Chawla et al., PMID:22438895, Fig. 3D](https://doi.org/10.1371/journal.pone.0033138) · [Pathway module](../../../modules/leido_hypusine_biosynthesis.yaml)

The six D9IFD5 annotations match live QuickGO by term, qualifier, evidence code, reference and supporting entities. PANTHER v20 identifies the TreeGrafter node PTN000294583 as the *L. major* Q4Q901 leaf in SF5. The PAINT v19 snapshot has a GO:0016491 gain at PTN000294524. Q4Q901 receives its IBA, whereas D9IFD5 has a TreeGrafter IEA for that term. This identifies a candidate terminal export check for the broad activity. The substrate-specific reaction has direct experimental support in *L. donovani*. [Tree, PAINT and External2GO records](DOHH-source-evidence.yaml)
