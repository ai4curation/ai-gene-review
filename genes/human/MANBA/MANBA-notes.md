# MANBA

## Human substrate and cellular role

Van Pelt et al. identified Manβ1–4GlcNAc by NMR in fibroblasts from two brothers with beta-mannosidosis. Controls had no detectable disaccharide. The stored material identifies the physiological substrate after earlier lysosomal hydrolases have trimmed the N-glycan. Alkhayat et al. linked a splice-site variant in MANBA to two aberrant transcripts in affected siblings. These experiments link the encoded enzyme to the last glycosidic bond of the released glycan. [Substrate identification, PMID:2317928](https://pubmed.ncbi.nlm.nih.gov/2317928/) · [Human genetics, PMID:9384606](https://pubmed.ncbi.nlm.nih.gov/9384606/)

Figure 5B compares recombinant wild-type human MANBA with patient variants using a chromogenic beta-mannoside at pH 5. The crystal structures in the same study are mouse Manba (PDB 6DDT and 6DDU). Mouse Manba disruption abolishes beta-mannosidase activity and causes disaccharide accumulation in brain and epididymis. The human fibroblast findings independently support the same pathway. [Human assay and mouse structures, PMID:30552791](https://doi.org/10.1111/febs.14731) · [Mouse deficiency, PMID:16377659](https://pubmed.ncbi.nlm.nih.gov/16377659/)

## Reactome compartments

Reactome R-HSA-8853710, catalystActivity 8853695: beta-mannosidase activity of MANBA [lysosomal lumen]. The reaction releases mannose and N-acetylglucosamine there. [Catalyst field in the source record](https://reactome.org/ContentService/data/query/R-HSA-8853710) The repository's lysosomal glycoprotein degradation module already places MANBA immediately downstream of alpha-mannosidase trimming. [Human reaction](https://reactome.org/content/detail/R-HSA-8853710) · [Module](../../../modules/lysosomal_glycoprotein_degradation.yaml)

The exocytosis input set R-HSA-6798738 explicitly includes MANBA on the azurophil granule membrane (R-HSA-6799128). The output set R-HSA-6806267 includes MANBA on the plasma membrane (R-HSA-6806257). Both are participant assignments in the same neutrophil model. The event cites an HL-60 sorting study of NGAL. The protein records also identify the cleaved MANBA signal peptide. These sources leave membrane attachment and surface retention of endogenous MANBA unresolved. [Event](https://reactome.org/content/detail/R-HSA-6798739) · [Granule participant](https://reactome.org/content/detail/R-HSA-6799128) · [Surface participant](https://reactome.org/content/detail/R-HSA-6806257)

## Research sources

Manual searches covered human MANBA biochemistry, patient disaccharide measurements, mouse Manba disruption, and the individual Reactome participant records. The Gytz full text distinguishes the species used for kinetics and crystallography. For the family comparison, Reddy et al. assayed both fungal paralogs and Tailford et al. characterized bacterial BtMan2A. Falcon and its Perplexity fallback returned credential errors. [Fungal substrate assays, PMID:24021641](https://pubmed.ncbi.nlm.nih.gov/24021641/) · [Bacterial substrate assays, PMID:17287210](https://pubmed.ncbi.nlm.nih.gov/17287210/)

## PANTHER 19.0 alignment

The mouse structure identifies E457 as the acid/base and E554 as the catalytic nucleophile. Human MANBA has the two UniProt active-site features at the same positions. The 19.0 alignment places human E457 and E554 at one-based model columns 481 and 576. Both are glutamate in 57 of 59 SF1 leaves and all seven SF5 leaves. At those columns Monosiga brevicollis A9UZ74 has E/G and Streptomyces coelicolor O87849 has R/gap. These observations flag individual sequences for examination. A gap at a model column does not by itself establish loss of enzyme activity. Bacterial BtMan2A (Q8AAK6), both assayed fungal representatives and mouse Manba retain both glutamates. [Structural analysis, Fig. 3 and 4, PMID:30552791](https://doi.org/10.1111/febs.14731) · [PANTHER 19.0 source archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

The following reproduces the comparison using the release database used for the gene and family tree extracts. Full-length human coordinates are mapped through the aligned sequence before examining all leaves.

```python
from collections import Counter
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB, PantherRelease, column_of_position, embed_row,
)

release = PantherRelease(DEFAULT_DB)
family = "PTHR43730"
tree = release.tree(family)
btman2a = tree.find_leaf("UniProtKB:Q8AAK6")
assert (btman2a, tree.subfamily_of[btman2a]) == ("AN121", "PTHR43730:SF1")
alignment = release.alignment(family)
human = tree.find_leaf("UniProtKB:O00462")
sequence = release.sequences(family)[tree.nodes[human].long_id]
coordinates = embed_row(alignment[human], sequence)
columns = [column_of_position(coordinates, pos) for pos in (457, 554)]
counts = Counter()
for leaf in tree.leaves_below(tree.root):
    residues = "".join(alignment[leaf][col] for col in columns)
    counts[tree.subfamily_of[leaf], residues] += 1
    if residues != "EE":
        print(tree.leaf(leaf), residues)
print([col + 1 for col in columns], counts)
```

The mature MANBA chain spans residues 18–879 after signal peptide cleavage. UniProt annotates no transmembrane or lipid anchor. The compartment fields on the Reactome input and output entities specify membranes, but the event reports no MANBA-specific membrane-binding assay. A peripheral association remains possible. Neither compartment assignment establishes azurophil granule lumen localization. [UniProt O00462](https://www.uniprot.org/uniprotkb/O00462/entry) · [Granule entity](https://reactome.org/content/detail/R-HSA-6799128) · [Plasma membrane entity](https://reactome.org/content/detail/R-HSA-6806257)
