# Source records for CIMIP2C

## Human respiratory doublet structure

Table S2 of PMID:36191189 identifies human FAM166C at A13–A01: “FAM166C* A6NJV1 C2orf70 - 23,421 (201) 16 nm A13-A01 2-61, 100-140”. The RCSB entry field `rcsb_primary_citation.pdbx_database_id_PubMed` gives 36191189 for 7UNG and 37258679 for 8J07. [7UNG citation](https://data.rcsb.org/rest/v1/core/entry/7UNG) · [8J07 citation](https://data.rcsb.org/rest/v1/core/entry/8J07)

PDBe SIFTS maps the following author chains to UniProt. The entity identifiers distinguish polymer sequences from their copies in the repeat. [7UNG mappings](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/7ung) · [8J07 mappings](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/8j07)

| PDB | Author chain | Entity | UniProt | Protein |
| --- | --- | --- | --- | --- |
| 7UNG | M1 | 23 | A6NJV1 | CIMIP2C |
| 7UNG | AA | 8 | Q71U36 | Alpha-tubulin |
| 8J07 | 7A | 36 | A6NJV1 | CIMIP2C |
| 8J07 | AZ | 42 | Q71U36 | Alpha-tubulin |
| 8J07 | 8A | 38 | Q969V4 | TEKT1 |

UniProt A6NJV1 also lists “PDB; 7UNG; EM; 3.60 A; M1/M2/M3/M4=1-201.” and “PDB; 8J07; EM; 4.10 A; 7A/7B/7C/7D/7E/7F/7G=1-201.” These ranges refer to the deposited sequences. Table S2 specifies which residues were built in 7UNG. The following model distances describe proximity of heavy atoms at the interfaces. [Reproduction commands](CIMIP2C-bioinformatics/RESULTS.md)

    7UNG | A6NJV1 M1 ALA34 O | Q71U36 AA ARG221 NH2 | 2.40 Å
    8J07 | A6NJV1 7A GLU12 OE2 | Q969V4 8A ARG367 NH2 | 2.39 Å
    8J07 | A6NJV1 7A ALA34 O | Q71U36 AZ ARG221 NH2 | 2.78 Å

## Subcellular-location mapping

GO external2go, uniprotkb_sl2go.

    UniProtKB-SubCell:SL-0304 Cilium axoneme > GO:axoneme ; GO:0005930

## PANTHER 19.0

Release tree and alignment. The PTN, subfamily assignment and sequence identifier on each leaf follow the root. The final lines identify the speciation ancestors and aligned positions. PAINT extraction matched 51 nodes with zero node-level annotations.

    TreeNode(an='AN0', parent=None, children=('AN1', 'AN47'), branch_length=None, event='SPECIATION', taxon='Eumetazoa', long_id='') PTN002167300
    PTN002532063 PTHR34924:SF1 HUMAN|HGNC=27938|UniProtKB=A6NJV1
    PTN002167325 PTHR34924:SF1 PANTR|Ensembl=ENSPTRG00000022566.4|UniProtKB=A0A2I3TEZ2
    PTN002858526 PTHR34924:SF1 GORGO|Ensembl=ENSGGOG00000010712.3|UniProtKB=G3R576
    PTN002167326 PTHR34924:SF1 MACMU|Ensembl=ENSMMUG00000014296.4|UniProtKB=F7BSP8
    PTN002167321 PTHR34924:SF1 MOUSE|MGI=MGI=1922684|UniProtKB=Q9DAS2
    PTN002167320 PTHR34924:SF1 RAT|RGD=1559683|UniProtKB=D3ZW52
    PTN002167313 PTHR34924:SF1 BOVIN|Ensembl=ENSBTAG00000031150|UniProtKB=Q3SZR5
    PTN001858719 PTHR34924:SF1 PIG|Ensembl=ENSSSCG00000008565.5|UniProtKB=F1SDN7
    PTN002167316 PTHR34924:SF1 FELCA|Ensembl=ENSFCAG00000000036.5|UniProtKB=M3VTZ5
    PTN002167317 PTHR34924:SF1 CANLF|Ensembl=ENSCAFG00845028780.1|UniProtKB=A0A8I3PXG4
    PTN002167327 PTHR34924:SF1 MONDO|Ensembl=ENSMODG00000015776.3|UniProtKB=F6Z4I5
    PTN002167328 PTHR34924:SF1 ORNAN|Ensembl=ENSOANG00000000519.3|UniProtKB=F7CVB6
    PTN009154179 PTHR34924:SF1 CHICK|Ensembl=ENSGALG00010010400.1|UniProtKB=A0A8V0YDT1
    PTN002167330 PTHR34924:SF1 ANOCA|Ensembl=ENSACAG00000015998.4|UniProtKB=A0A803TZ57
    PTN009154182 PTHR34924:SF1 XENLA|Gene=fam166ca|UniProtKB=Q5M7F8
    PTN009154183 PTHR34924:SF1 XENLA|Gene=fam166c.S|UniProtKB=A0A1L8G655
    PTN009154184 PTHR34924:SF1 XENLA|Gene=fam166cb|UniProtKB=Q5M7D8
    PTN002167334 PTHR34924:SF1 XENTR|Xenbase=XB-GENE-956073|UniProtKB=A4II40
    PTN002167305 PTHR34924:SF1 DANRE|ZFIN=ZDB-GENE-121119-1|UniProtKB=E7FGC3
    PTN001858721 PTHR34924:SF1 CIOIN|Ensembl=ENSCING00000007712.3|UniProtKB=F7A2F3
    PTN001858720 PTHR34924:SF1 BRAFL|Gene_ORFName=BRAFLDRAFT_125226|UniProtKB=C3ZD33
    PTN001858722 PTHR34924:SF1 STRPU|EnsemblGenome=LOC574667|UniProtKB=A0A7M7RHZ2
    PTN002858530 PTHR34924:SF1 TRICA|EnsemblGenome=TC015905|UniProtKB=D6WTX8
    PTN002858531 PTHR34924:SF1 HELRO|EnsemblGenome=HelroG76841|UniProtKB=T1G2Q0
    PTN002167302 PTHR34924:SF1 NEMVE|EnsemblGenome=NEMVEDRAFT_v1g197140|UniProtKB=A7RHB2
    PTN001858715 PTHR34924:SF1 NEMVE|EnsemblGenome=NEMVEDRAFT_v1g217678|UniProtKB=A7SUG6
    PTN002167303 PTHR34924:SF1 NEMVE|EnsemblGenome=NEMVEDRAFT_v1g95867|UniProtKB=A7RWG9
    A6NJV1 Q9DAS2 PTN002167318 SPECIATION Euarchontoglires AlignmentStats(aligned=200, identical=136, self_length=201, other_length=200, self_regions_missing_in_other=[], other_regions_missing_in_self=[])
    A6NJV1 Q3SZR5 PTN002167310 SPECIATION Eutheria AlignmentStats(aligned=201, identical=158, self_length=201, other_length=201, self_regions_missing_in_other=[], other_regions_missing_in_self=[])
