# Leishmania donovani eL33 (A0A3Q8II82)

## Protein identity

The two CL reference translations, AYU76612.1 (LdCL_100005700) and AYU82579.1 (LdCL_340030100), each match A0A3Q8II82 across all 144 residues. A density assignment to that sequence cannot distinguish the encoding locus. Both locus names are aliases of the protein in this review. [AYU76612.1](https://www.ncbi.nlm.nih.gov/protein/AYU76612.1) · [AYU82579.1](https://www.ncbi.nlm.nih.gov/protein/AYU82579.1) · [UniProtKB A0A3Q8II82](https://www.uniprot.org/uniprotkb/A0A3Q8II82/entry)

## Structural evidence

**5T2A, chain j.** The full deposited eL33 sequence (entity 36) matches residues 1–144. Zhang et al. identify the source of the native particle. “Cells of L. donovani, strain 1S LdBob (MHOM/SD/62/1S-CI2D) obtained from S. Beverley at Washington University in St Louis, were authenticated by sequencing of minicircles and maxicircles of kinetoplast-mitochondrial DNA (ref. 34).” They distinguish the observed srRNA3 backbone contact from the proposed effect on its 3′ end. “A previously unmodeled trypanosome-specific extension of eL33 interacts with the backbone of srRNA3 at the base of the KSD (Fig. 5c,g, Supplementary Fig. 4e). We propose that this extension may also help secure the 3′ end of srRNA3.” [PMID:27752045, Methods and Figure 5g](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/) · [5T2A entity 36](https://data.rcsb.org/rest/v1/core/polymer_entity/5T2A/36)

**3JCS, chain g.** The deposited sequence (entity 41) matches residues 1–144. “Here we describe a high resolution structure of the large ribosomal subunit from L. donovani promastigotes recently isolated from a spleen biopsy of a visceral leishmaniasis patient in northern Ethiopia.” The reconstruction independently locates eL33 near the RNA ends. “One focal point (point I) is localized in close proximity to the highly conserved LSU proteins uL3, uL13, uL22 and eL33.” [PMID:27373148, Introduction and Figure 3B](https://pubmed.ncbi.nlm.nih.gov/27373148/) · [3JCS entity 41](https://data.rcsb.org/rest/v1/core/polymer_entity/3JCS/41)

**6AZ3, chain g.** The deposited sequence (entity 33) matches residues 20–144. The authors identify the preparation and its compartment. “L. donovani (MHOM/ET/2009/GR356 clone IV) promastigote growth and 91S ribosome purification has been performed as previously described12.” “To delineate the PAR mechanism of action in Leishmania we employed cryo-EM to obtain the structure of intact cytosolic ribosomes derived from L. donovani in complex with the compound (Fig. 2).” The cell-free translation assay used a different Leishmania species. “In order to assess cytosolic ribosome susceptibility and selectivity to putative anti-leishmanial compounds, we performed three different cell-free transcription-translation assays in S30 extracts of E. coli (Promega), rabbit reticulocytes (Promega) and L. tarentolae (Jena Bioscience).” The compartment assignment comes from the structure. [PMID:29150609, Methods and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5693986/) · [6AZ3 entity 33](https://data.rcsb.org/rest/v1/core/polymer_entity/6AZ3/33)

I searched Europe PMC by accession, both locus tags and Leishmania with eL33 or L35a, then checked the three structure papers in full. The mature-particle contact establishes rRNA binding. It does not test a role in rRNA processing. The research provider was unavailable, so the literature assessment is recorded here.

## Candidate PAINT request

The local GOA snapshot has three InterPro2GO annotations and no IBA rows. UniProt places the protein in PTHR10902. The project’s zero-IBA diagnosis identifies L. major Friedlin as the nearest PAINT reference taxon. In QuickGO, L. major eL33 Q4QHL3 receives four IBA annotations from PTN000096770. I checked all four against the IBD records in the project’s PAINT 19.0 snapshot (2026-08-28).

| PTN000096770 gain | L. major qualifier |
|---|---|
| GO:0003735 structural constituent of ribosome | enables |
| GO:0022625 cytosolic large ribosomal subunit | part_of |
| GO:0002181 cytoplasmic translation | involved_in |
| GO:0042273 ribosomal large subunit biogenesis | involved_in |

The mature L. donovani structures independently support the first three roles. The biogenesis gain has yeast and human seeds (SGD:S000006064 and UniProtKB:P18077). A structure of the mature particle does not establish an assembly phenotype for parasite eL33. Ask PAINT to check terminal placement and coverage, and to assess biogenesis separately. The srRNA3 contact has direct evidence in L. donovani and does not depend on transfer. [PAINT 19.0 ancestral assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [QuickGO annotations for Q4QHL3](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q4QHL3)
