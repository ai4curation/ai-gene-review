# NasS, the nitrate-responsive partner of NasT

The current QuickGO search for [Q88L41](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ88L41) returned zero hits. The fetched GOA file has only a header. The imported metadata on the project worklist predates this snapshot. The two proposed rows cover a molecular activity and a biological process.

## Target identity and primary evidence

PP_2094 and PP_RS10870 encode Q88L41. The pooled KT2440 mutant screen names the locus, its regulator partner PP_2093 and the distinct nitrate transporter PP_2092. [source: PMID:35285712 "In the nitrate condition, the specific growth phenotypes for nasT (PP_2093) and nasS (PP_2094) are represented by the significant fitness values of −3.2 and −1.4, respectively."]

The supplementary Table S2 two-hybrid construct matches both CDS ends of PP_2094. See the accession check and figure comparison in the bioinformatics directory. The primary paper identifies both tagged proteins and the two-hybrid host. [source: PMID:38000372 "For example, NasS and NasT were cloned in-frame with the T18 and T25 fragments of adenylate cyclase in vectors pUT18C and pKT25."] [source: PMID:38000372 "The resulting vectors were then co-transformed into E. coli strain BTH101."]

In Figure S5D of that paper, nitrate reduces recovery of His-NasS with GST-NasT. This is evidence for ligand-sensitive complex formation. A binding constant for isolated KT2440 NasS and a KT2440 nitrite titration remain open. The paper assigns c-di-GMP binding to NasT. The published KT2440 run on glucose establishes translation at this locus. [source: PMID:40413180 "P. putida was grown in glucose-containing M9 minimal medium in three biological replicates, and paired RNA-Seq and Ribo-Seq were performed."]

## Comparators and family scope

P. denitrificans PD1222 NasS is the same-role comparator. Purification and the nasS mutant independently connect complex dissociation to control of nitrate assimilation. [source: PMID:24005668 "This protein-protein interaction is sensitive to nitrate and nitrite, which cause dissociation of the NasS-NasT complex into monomeric NasS and an oligomeric form of NasT."] QuickGO returned no annotations for Pden_4454 (A1BAH4), and a query by either NasS interaction paper returned no curated rows. The two target claims rest on KT2440 studies.

The QuickGO search for GO:0140311 in Bacteria returned E. coli CpxP with an IDA. The search for GO:0090352 in Bacteria returned two hits, PA1785 and NarK2. These are term-use comparators with other roles. Same-role comparisons and the target-specific experiments carry more weight. Queries used the [molecular function](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0140311&taxonId=2&taxonUsage=descendants) and [process](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0090352&taxonId=2&taxonUsage=descendants) with all evidence codes.

GO:0140311 is a molecular sequestering activity. GO:0090352 regulates nitrate assimilation. The GO-CAM index has no entry for Q88L41. NasS performs the regulatory step by reversibly binding the antiterminator. NasT binds RNA, and PP_2092 transports nitrate. The two proposed rows describe distinct aspects of NasS.

The PTHR30024 family review assigns contribution to ABC-type nitrate transport to the NrtA importer members of SF7. The KT2440 NasS sequence falls in SF7, but its demonstrated partner is NasT. A shared binding-protein fold does not establish transport or export. The biochemical comparator explicitly discusses this distinction. The Q88L41 keywords for membrane, signal and transport trace to ARBA. No native compartment-specific measurement was found. No transport, membrane or cyclic-di-GMP-binding term is proposed.

## Interpreting the insertion phenotype

Loss of NasS-mediated repression predicts that NasT-dependent genes can be expressed without inducer. The Paracoccus nasS mutant showed constitutive expression. The KT2440 BarSeq score measures competitive growth on nitrate and cannot resolve the sign of transcriptional regulation. PP_2093 (nasT) is immediately downstream of PP_2094 on the same strand. An insertion that reduces nasT expression could therefore contribute to the negative nasS score. Polarity was not tested. The process inference rests on the KT2440 nitrate-sensitive pull-down and the requirement for NasT in nirBD expression. The sequestration statement in the Introduction of Nie et al. cites Azotobacter and Bradyrhizobium studies (references 24 and 25).
