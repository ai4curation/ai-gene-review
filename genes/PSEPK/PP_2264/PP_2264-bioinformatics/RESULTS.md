# PP_2260–PP_2264 ABC importer in KT2440

PP_2260 and PP_2261 encode candidate ATPases, PP_2262 and PP_2263 encode permeases, and PP_2264 encodes the solute-binding protein. The five genes are consecutive and oriented on the plus strand. KEGG assigns them respectively to K17324, K17325, K17322, K17323 and K17321. There are 324 nucleotides between PP_2263 and PP_2264. Adjacency supports a shared system but does not establish cotranscription. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2260+ppu:PP_2261+ppu:PP_2262+ppu:PP_2263+ppu:PP_2264)

## Comparison with experimentally studied importers

Ding et al. mapped glycerol utilization to plasmid pRleVF39c in *Rhizobium leguminosarum* bv. *viciae*. Mutations in the ABC transporter abolished radiolabelled glycerol uptake. The sequence deposited for strain VF39SM contains the two ATPases GlpS and GlpT, the permeases GlpP and GlpQ, GlpU, the receptor GlpV, and flanking glycerol metabolism genes. KT2440 conserves the order of the five ABC components but lacks an intervening GlpU counterpart and the flanking glpD and glpK at this locus. [Ding et al.](https://pubmed.ncbi.nlm.nih.gov/22343359/) · [VF39SM sequence JN390944](https://www.ebi.ac.uk/ena/browser/view/JN390944)

Global protein alignments use BLOSUM62 with gap-opening and extension scores of −10 and −0.5. The denominator counts positions occupied by residues in both sequences. Protein lengths show how much of each pair was compared. Run `python compare_importers.py` with Biopython. The script reads the native UniProt records in the three gene directories and the versioned reference sequences in `comparators.fasta`.

| KT2440 protein (length) | Comparator (length) | Identical / aligned residue pairs |
| --- | --- | ---: |
| PP_2262, Q88KM8 (288) | VF39SM GlpP, G3LHZ0 (288) | 193 / 287 |
| PP_2262, Q88KM8 (288) | VF39SM GlpQ, G3LHZ1 (273) | 65 / 225 |
| PP_2263, Q88KM7 (266) | VF39SM GlpQ, G3LHZ1 (273) | 211 / 266 |
| PP_2263, Q88KM7 (266) | VF39SM GlpP, G3LHZ0 (288) | 64 / 237 |
| PP_2264, Q88KM6 (579) | VF39SM GlpV, G3LHZ3 (569) | 378 / 563 |
| PP_2264, Q88KM6 (579) | *B. subtilis* YtcQ, Q795R2 (498) | 124 / 447 |
| PP_2264, Q88KM6 (579) | *E. coli* UgpB, P0AG80 (438) | 108 / 363 |

PP_2262 matches GlpP at 193 of 287 aligned residue pairs. PP_2263 matches GlpQ at 211 of 266 aligned residue pairs. PP_2264 matches GlpV at 378 of 563 aligned residue pairs. Each permease preferentially matches a different partner, and the receptor matches GlpV more closely than either substrate comparator. The glycerol assignment derives from these sequence comparisons, the locus organization and the uptake experiment in *Rhizobium*.

Ferreira et al. measured growth of *B. subtilis* ytcQ mutants on pectic polysaccharides. The proposed substrates of YtcQP-YteP are degradation products. This growth assay does not identify the ligand of purified YtcQ. Wuttge et al. measured binding of sn-glycerol 3-phosphate by *E. coli* UgpB. These are distinct alternatives to free glycerol. [Ferreira et al., Table 5](https://doi.org/10.1371/journal.pone.0189483) · [Wuttge et al.](https://pubmed.ncbi.nlm.nih.gov/23013274/)

Che et al. detected PP_2264 in KT2440 and observed increased abundance upon CrcY or CrcZ overexpression under glucose- and octanoate-supplied conditions. They measured protein abundance. Nikel et al. describe glycerol uptake through the separate KT2440 GlpF facilitator. Neither study measures the contribution of PP_2260–PP_2264 to glycerol uptake or the ligand specificity of PP_2264. [Che et al., Table S3](https://doi.org/10.1186/s13068-025-02707-5) · [Nikel et al.](https://pubmed.ncbi.nlm.nih.gov/25827416/)

The Borchert et al. KT2440 fitness dataset has 332 sample records. Neither condition column names glycerol, glycerol phosphate or a pectic polysaccharide. The table does include D-galacturonic acid monohydrate, a monomer. The screen therefore did not test whether this locus contributes to uptake at low glycerol concentrations, where a contribution alongside GlpF could become detectable. These conditions cannot distinguish free glycerol from glycerol phosphate or pectin-derived oligomers as the substrate. [Sample table, revision f68ee00](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/updated_sample_table.csv)

## Permease localization

ProRule PRU00441 is UniRule UR000414660. In version 13 its bacterial two-membrane condition assigns KW-0997, “Cell inner membrane.” The main rule also assigns membership in an ABC transporter complex. The two KT2440 UniProt records attribute the inner-membrane keyword to PRU00441 and predict six transmembrane helices each. The periplasmic receptor and cytoplasmic ATPases support this orientation independently of the keyword. [UniRule source](https://rest.uniprot.org/unirule/UR000414660) · [Version 13 snapshot](UR000414660-v13.json)

## Alternative assignments in the native records

PP_2262 is deposited as a sugar ABC permease. IPR052730 names a sugar ABC transporter and PTHR43759:SF1 names a glucose permease. [UniProtKB Q88KM8](https://www.uniprot.org/uniprotkb/Q88KM8/entry)

PP_2263 is deposited as a sugar ABC permease. IPR050901 names a binding-protein-dependent permease and PTHR32243 names a maltose permease family. [UniProtKB Q88KM7](https://www.uniprot.org/uniprotkb/Q88KM7/entry)

PP_2264 is deposited as a periplasmic sugar-binding protein. IPR050490 names a solute-binding family and PTHR43649:SF33 names the YtcQ polysaccharide-binding subfamily. [UniProtKB Q88KM6](https://www.uniprot.org/uniprotkb/Q88KM6/entry)

The classifier names motivate a sugar alternative. The GlpV, YtcQ and UgpB comparisons above distinguish the experimentally supported glycerol-system match from family membership.

The glycerol assignment transfers at the level of the assembled importer: both permeases and the receptor match the corresponding VF39SM proteins in conserved order, and the donor system has measured glycerol uptake. These are whole-protein comparisons. Neither the GlpV ligand pocket nor binding by isolated KT2440 PP_2264 was tested. In KT2440, GlpF already supports glycerol uptake, and the neighboring glycerol catabolic genes of the donor are absent. The contribution of this locus across glycerol concentrations remains unknown. [Ding et al.](https://pubmed.ncbi.nlm.nih.gov/22343359/)
