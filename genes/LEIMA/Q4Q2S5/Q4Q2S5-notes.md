# eIF3g in Leishmania major

## Identity and experimental species

Rezende et al. identify LmjF.34.2700 (255 residues) and the *T. brucei* protein Tb927.4.1930 as eIF3g in Table 2. Their sequence alignment places the most conserved region in the C-terminal RNA recognition motif (RRM). Figure 7A images the e subunit in *L. major*. Figure 7B–C shows immunoprecipitation of the native complex from *L. infantum* cytoplasmic extract using antibodies against e. The IPI rows on the Friedlin g subunit therefore merit a species-provenance check. [Rezende et al., Table 2 and Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC4320536/)

Meleppattu et al. purified eIF3 from *L. amazonensis*. Table 1 lists subunit g, LmjF.34.2700 and an RRM. The method establishes association with the complex. It does not identify a direct interaction between g and the affinity bait. [Meleppattu et al., Methods and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4513851/)

## RNA binding and cellular location

The Friedlin RRM spans residues 176–253. Hanachi et al. assayed the yeast g ortholog Tif35/p33. It bound both mRNA and rRNA fragments, and removing its C-terminal region abolished RNA binding. This supports the generic RNA-binding assignment for Leishmania g. The assays leave the endogenous ligand in Leishmania open. IPR035979, the source of the broad nucleic acid-binding row, includes some single-stranded DNA-binding proteins. The separate RRM and eIF3g evidence identifies RNA as the supported ligand class here. [Yeast binding study](https://pubmed.ncbi.nlm.nih.gov/10085088/) · [IPR035979](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR035979/)

All three cytoplasm rows are compatible with the complex assignment. GO places eIF3 (GO:0005852) under cytoplasm through its is_a/part_of ancestry. For the ISO row, the *T. brucei* donor Q583K0 carries a cytoplasm IDA annotated to GO_REF:0000109 as well as a reciprocal ISO. [GO ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005852/ancestors?relations=is_a%2Cpart_of) · [Donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q583K0)

## Candidate PAINT request

UniProt links Q4Q2S5 to PTHR24012. The *L. major* classification files instead place this accession in PTHR10352:SF40 in release 19 and PTHR10352:SF86 in release 20. In the pinned 19.0 tree, AN548 is the Friedlin leaf PTN002570518. The Trypanosomatidae node PTN002570517 is on its path. The Unikonts node PTN008943764, carrying IBDs for eIF3 membership and translational initiation, is outside this lineage. Its downstream loss PTN002769471 is outside as well. The two Leishmania composition studies justify asking PAINT to assess an eIF3-specific gain for the trypanosomatid branch. [Release 19 classifications](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/PTHR19.0_leishmania) · [Release 20 classifications](https://data.pantherdb.org/ftp/sequence_classifications/20.0/PANTHER_Sequence_Classification_files/PTHR20.0_leishmania)

Three other IBDs in the August 2026 snapshot lie on the Friedlin path. PTN008943682 carries mRNA 3′-UTR AU-rich region binding and protein–RNA adaptor activity. PTN007435161 carries nucleus. The nine current QuickGO rows include none by IBA. The papers reviewed here establish eIF3 membership and support general RNA binding but do not establish these three specific assignments. The candidate request covers placement and terminal export together so that these terms receive separate scrutiny. [Pinned PAINT IBDs](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

Manual research covered both Leishmania composition studies and the primary yeast RNA-binding assay after the Falcon and Perplexity providers were unavailable.

## Cytoplasmic translational initiation

The cytoplasmic process (GO:0002183) is inferred from the accepted membership of g in eIF3 (GO:0005852), which has cytoplasm in its GO ancestry. The mass-spectrometry assignments include both Friedlin loci (“f (LmjF25.1610), g and k (LmjF34.2700 and LmjF32.2180), as identified by LC-MS/MS”). In *L. major* promastigotes, the imaged eIF3e protein was “found to strictly localize to the cellular cytoplasm”. This observation corroborates the compartment inference for g. [PMID:26092695, Fig. 1](https://pubmed.ncbi.nlm.nih.gov/26092695/) · [PMID:25539953, Fig. 7A](https://pubmed.ncbi.nlm.nih.gov/25539953/)

As a check on GO annotation practice, the human EIF3E (P60228), EIF3F (O00303) and EIF3G (O75821) records each have an `involved_in` IEA for GO:0002183. The respective UniRules are UR000106293, UR000106280 and UR000106306. [EIF3E](../../human/EIF3E/EIF3E-goa.tsv) · [EIF3F](../../human/EIF3F/EIF3F-goa.tsv) · [EIF3G](../../human/EIF3G/EIF3G-goa.tsv)
