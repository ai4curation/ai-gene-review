# Aedes aegypti SDR-1 (AaSDR-1, FOHSDR-1)

## Reaction and specificity

Mayoral et al. recovered the transcript from a corpora allata–corpora cardiaca library and characterized the encoded enzyme. In Figure 3 the product of farnesol oxidation was farnesal. NADP+ supported the reaction, whereas NAD+ and FAD did not substitute. The enzyme accepted both (E,E)- and (Z,Z)-farnesol. The (E,E) reaction corresponds to EC 1.1.1.216 and RHEA:14697. Gel filtration supported a homodimer for the purified recombinant protein. [Primary study, Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2795498/)

The paper also reports oxidation of other alcohols, including geraniol, nerol and 2-decanol. These assays establish substrate range. They do not identify an endogenous pathway for those substrates in the mosquito. The authors compared two related proteins under the same assay conditions. AaSDR-2 had similar catalytic properties, whereas AaSDR-6 lacked detectable farnesol activity. This comparison limits how far the substrate assignment can be transferred within the SDR family. [Mayoral et al.](https://pubmed.ncbi.nlm.nih.gov/19940247/)

## Role in the corpora allata

The oxidation of farnesol supplies farnesal during juvenile hormone biosynthesis. Mayoral et al. detected farnesol dehydrogenase activity in gland extracts, and glandular SDR-1 transcript levels rose alongside juvenile hormone synthesis. The substrate-to-product measurement with purified SDR-1 identifies the activity of this gene product. Measurements in extracts alone cannot apportion that activity between SDR-1 and related enzymes. Expression in other tissues does not establish either a local juvenile hormone pathway or a different physiological substrate. [Mayoral et al.](https://pubmed.ncbi.nlm.nih.gov/19940247/)

Mayoral et al. proposed that farnesol oxidation could limit pathway flux. Nouzova et al. later compared expression across the pathway and measured precursor use by isolated glands. They attributed flux limitation under their study conditions principally to precursor supply. Catalysis of the farnesol step is well supported. A universal rate-limiting role for SDR-1 is not established. [Mayoral et al.](https://pubmed.ncbi.nlm.nih.gov/19940247/) and [Nouzova et al.](https://pubmed.ncbi.nlm.nih.gov/21554954/)

## Electronic annotations and PAINT coverage

UniProt ARBA00028442 emits GO:0016616 for the CH–OH donor/NAD(P) acceptor reaction class. The ARBA conclusion does not identify farnesol. The separate EC and Rhea mappings give the specific farnesol reaction. [ARBA rule](https://rest.uniprot.org/arba/ARBA00028442.json) and [Rhea 14697](https://www.rhea-db.org/rhea/14697)

D2WKD9 belongs to PTHR43115:SF4. The family review reports no PAINT node annotations among 138 resolved release-19 nodes and documents different substrate specificities among experimentally characterized members. The v20 reference tree contains 87 leaves, including seven Anopheles gambiae proteins and no Aedes aegypti protein. A QuickGO IBA query returned no IBA for those seven accessions or the human family reference Q6UWP2. In the same query the positive control, Anopheles pxt Q7QH73 from another family, returned its expected GO:0004601 IBA. There is no documented ancestral annotation that would propagate to SDR-1 simply by adding Aedes to the reference set. No candidate PAINT propagation request is justified. [PTHR43115 family review](../../../interpro/panther/PTHR43115/PTHR43115-review.yaml), [PANTHER v20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR43115) and [QuickGO comparator query](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AA0NEE2%2CUniProtKB%3AQ7Q6V7%2CUniProtKB%3AA0NEE1%2CUniProtKB%3AA0ABK8FUU3%2CUniProtKB%3AQ7Q754%2CUniProtKB%3AQ5TRM2%2CUniProtKB%3AQ7Q752%2CUniProtKB%3AQ6UWP2%2CUniProtKB%3AQ7QH73&evidenceCode=ECO%3A0000318)

I assessed the primary studies manually, including the full text and substrate comparison in Mayoral et al. The Falcon and Perplexity research providers were unavailable.
