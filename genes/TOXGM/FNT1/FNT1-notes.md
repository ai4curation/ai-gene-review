# FNT1 evidence notes

The ME49 locus TGME49_209800 encodes the protein called TgFNT1 in the transport literature. TgFNT2 and TgFNT3 are distinct proteins. The GOA export identifies the gene by locus tag, and PANTHER assigns accession A0A125YSC7 to PTHR30520:SF6. [UniProt](https://www.uniprot.org/uniprotkb/A0A125YSC7/entry)

## Measured substrates and location

Erler and colleagues measured pH-dependent lactate and formate transport by each of the three Toxoplasma FNT proteins in a heterologous system. They describe them as “monocarboxylate/proton symporters”. This establishes substrate capacity for TgFNT1. The measurements do not determine how much formate crosses the parasite plasma membrane through endogenous TgFNT1. [Erler et al., 2018](https://pubmed.ncbi.nlm.nih.gov/30237165/)

The 2021 study measured L-lactate transport by TgFNT1 individually, localized the FNT proteins to the parasite plasma membrane and identified TgFNT1 as the main contributor to lactate transport in tachyzoites under the conditions tested. This supplies a gene-specific basis for assigning both the molecular activity and the cellular transport process. [2021 transport study](https://pubmed.ncbi.nlm.nih.gov/33762657/)

A 2026 preprint also discusses FNT1 and FNT2 together. A respiratory measurement involving both proteins cannot by itself assign a pyruvate transport activity to TgFNT1 individually. [2026 preprint](https://pubmed.ncbi.nlm.nih.gov/42124602/)

## Where the nitrogen-substrate annotations came from

The GOA file assigns the nitrite molecular function and process through TreeGrafter node PTN001253897. In the PANTHER 19.0 PAINT release dated 2026-08-28, the family node PTN000775604 carries a nitrite-activity IBD supported by Q5AST3. The nitrite-process IBD at PTN000775604 has two donors, Q5AST3 and P0AC26. The same node has a separate plasma-membrane IBD. Elsewhere in this family, PTN000775620 explicitly loses both nitrite terms and gains formate terms. The latter node illustrates substrate diversity in the family. Its loss records are not evidence of a loss on the TgFNT1 branch. The two TgFNT1 transport papers establish monocarboxylate activity and provide no TgFNT1 nitrite-affinity measurement. The plasma-membrane evidence supports considering that location for PAINT in the Toxoplasma branch. [PANTHER PAINT release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [Family membership](../../../interpro/panther/PTHR30520/PTHR30520-entries.csv)

The GOA nitrate-process row names the nitrite activity GO:0015513 in WITH/FROM. QuickGO lists GO:0015513 as an is_a child of GO:0015112, nitrate transmembrane transporter activity. Nitrite and nitrate are distinct substrates. Consequently this transfer cannot establish nitrate transport, even if the original nitrite assignment is retained. The nitrate row has no independent substrate evidence. [QuickGO nitrate activity and children](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015112) · [QuickGO nitrite activity](https://www.ebi.ac.uk/QuickGO/term/GO:0015513)
