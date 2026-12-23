# IspD in Plasmodium falciparum 3D7

PF3D7_0106900 (UniProtKB Q8I273, entry version 112) encodes the cytidylyltransferase that uses CTP and methylerythritol 4-phosphate (MEP) to produce CDP-ME and diphosphate. It carries out reaction 3 of the MEP pathway to the isoprenoid precursors IPP and DMAPP. IspD has seven QuickGO records, including an IBA for the substrate-specific activity. [MEP module, reaction 3](../../../modules/mep_isoprenoid_precursor_biosynthesis.yaml) · [Rhea 13429](https://www.rhea-db.org/rhea/13429)

## Catalytic and process evidence

The IPR018294 conserved-site record identifies IspD and describes “the third step of the deoxyxylulose-5-phosphate pathway (DXP) of isoprenoid biosynthesis”. It names both CTP and MEP as substrates. Its two general GO mappings can therefore be refined to the IspD reaction and the MEP process, respectively. IPR034683 covers IspD and TarI and supports cytidylyltransferase activity without identifying the acceptor. [IPR018294](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR018294/) · [IPR034683](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR034683/)

The biochemical studies distinguish the enzyme's physiological reaction from its sensitivity to a foreign compound. Wu et al. measured PfIspD activity and direct inhibition using enzyme derived from the W2 isolate. The subsequent PfIspD study explicitly identifies the reactants, products and recombinant enzyme. These are species-level observations alongside the 3D7 locus and family mapping. Inhibition of an enzyme does not by itself identify it as a mediator of the cellular response to a xenobiotic. [Wu et al.](https://doi.org/10.1128/AAC.03342-14) · [PfIspD substrate and product assignments](https://doi.org/10.1021/acsinfecdis.7b00159)

## Organelle evidence and strain identity

GeneDB cites the PATS prediction study for the RCA apicoplast row. The chromosome-wide predictions in its abstract cover chromosomes 2 and 3, while IspD is on chromosome 1. I could not verify a locus-specific PATS result in the paper. Boucher et al. measured apicoplast versus ER proximity labeling in Dd2-derived parasites, with results indexed to the 3D7 gene models. Both sheets of their S1 workbook contain this locus. [PATS](https://doi.org/10.1016/S0378-1119(01)00776-4) · [Boucher et al.](https://doi.org/10.1371/journal.pbio.2005895) · [S1 workbook](https://doi.org/10.1371/journal.pbio.2005895.s009)

| S1 Table worksheet | Excel row | Reference | Apicoplast replicates | ER replicates | Apicoplast:ER abundance ratio |
| --- | ---: | --- | ---: | ---: | ---: |
| ProteinAbundances | 163 | PF3D7_0106900.1 | 4 | 4 | 40.385741004076635 |

PF3D7_0106900.1 also appears at row 163 of BioIDApicoplastProteome. Its enrichment exceeds the authors' fivefold cutoff despite detection in both compartments. This supports whole-organelle localization for the species. Neither the ratio nor the worksheet's soluble-protein classification resolves a subcompartment in 3D7. To reproduce the lookup, filter the Reference column in both sheets on the exact identifier. The workbook SHA-256 is dd1a9fd34f4a4f5efa3884aadd64336560c77ff298bca2a55c3b44b8ea684c05.

## PAINT

The PANTHER 19.0 tree places Q8I273 at PTN001594058 in SF4. The substrate-specific IBD is at PTN000781812. One of its three SF4 seeds, Arabidopsis ISPD, shares the target's branch below that root. The two bacterial seeds lie on the other branch. The family review recommends pruning the separate Bacilli SF8 TarI branch because its enzymes use ribitol 5-phosphate. The specific IBA already reaches 3D7, so this gene requires no new ancestral assertion. The existing family-level pruning request preserves its coverage. [Gene phylogeny](IspD-phylo.yaml) · [PTHR32125 assessment](../../../interpro/panther/PTHR32125/PTHR32125-review.yaml)

## Evidence limits

The PANTHER alignment has 241 columns. PfIspD occupies 231 of them despite its 734-residue length. The three seed proteins are 231–302 residues long and align across 30–31% of the full parasite sequence. This supports a conserved catalytic core. UniProt predicts disorder at residues 365–402 and compositional bias at 365–390. These features account for only part of the additional sequence. [Gene alignment](IspD-phylo.yaml) · [UniProt record](IspD-uniprot.txt)

PATS evaluates the features of bipartite apicoplast targeting signals. A locus-specific prediction for the chromosome 1 precursor remains unverified. The Boucher proteome is the independent experimental basis for the organelle assignment. [PATS study](https://pubmed.ncbi.nlm.nih.gov/11738814/) · [Apicoplast proteome](https://pubmed.ncbi.nlm.nih.gov/30212465/)

For the biochemical evidence, I checked the complete PubMed abstracts of Wu et al. and Ghavami et al. The former reports an assay on PfIspD itself. The latter identifies the donor, acceptor and reaction products. Inhibition supports target engagement. A role mediating a cellular xenobiotic response would need separate evidence. [Wu et al.](https://pubmed.ncbi.nlm.nih.gov/25367906/) · [Ghavami et al.](https://pubmed.ncbi.nlm.nih.gov/29072835/)

The GeneDB evidence row retains the Wu PMID with an open request for an attested enzyme-inhibition passage. No bundle for this PMID was available in the signed-excerpt store on 20 December 2026. Ghavami et al. independently identify the recombinant parasite enzyme in the cached abstract.
