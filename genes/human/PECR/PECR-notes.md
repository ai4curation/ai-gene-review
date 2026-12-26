# Human PECR

Recombinant human and guinea-pig trans-2-enoyl-CoA reductases reduce enoyl-CoAs with NADPH. The purified human protein also reduces trans-phytenoyl-CoA, a branched intermediate of phytol degradation. The earlier paper proposes a peroxisomal fatty-acid elongation pathway from the chain-length series assayed in vitro. The later study demonstrates a distinct substrate-specific step in phytol breakdown. [Mammalian enzyme](https://pubmed.ncbi.nlm.nih.gov/10811639/) · [Phytenoyl-CoA assay](https://pubmed.ncbi.nlm.nih.gov/16546181/)

The C-terminal AKL signal mediates binding of human PECR to the matrix import receptor PEX5. Deleting the last residue prevents binding. Fluorescent human fusion protein localizes to peroxisomes. Current Human Protein Atlas imaging likewise reports the following main localization. [Human PEX5 and targeting study](https://pubmed.ncbi.nlm.nih.gov/11669066/) · [HPA gene record](https://www.proteinatlas.org/ENSG00000115425.json)

    "Subcellular main location": ["Peroxisomes"]

The Reactome import model moves PEX5-bound cargo from the cytosol through a docking complex at the peroxisomal membrane into the matrix. Its phytol reaction models the mature PECR catalyst at the membrane, acting on compounds in the matrix. The following are the catalyst and cargo entity display names. [PECR reaction](https://reactome.org/ContentService/data/query/R-HSA-6809810) · [Docking](https://reactome.org/ContentService/data/query/R-HSA-9033236) · [Import](https://reactome.org/ContentService/data/query/R-HSA-9033235)

    trans-2-enoyl-CoA reductase (NADPH) activity of PECR tetramer [peroxisomal membrane]
    PEX5S,L:Cargo protein [cytosol]
    Cargo proteins containing PTS1 [peroxisomal matrix]

The two guinea-pig WITH/FROM entries in the human peroxisomal membrane rows represent different proteins. Q9JIF5 is PECR, whereas Q64405 is catalase, a different enzyme. The same PMID generated membrane annotations on both guinea-pig proteins, which were subsequently transferred to human PECR. UniProt identifies them as follows. [Guinea-pig PECR](https://www.uniprot.org/uniprotkb/Q9JIF5/entry) · [Guinea-pig catalase](https://www.uniprot.org/uniprotkb/Q64405/entry) · [QuickGO reference rows](https://www.ebi.ac.uk/QuickGO/annotations?reference=PMID%3A10811639&goId=GO%3A0005778)

    Q9JIF5 | PECR_CAVPO | Peroxisomal trans-2-enoyl-CoA reductase
    Q64405 | CATA_CAVPO | Catalase

The mouse mitochondrial donor Q99MZ7 is the mouse Pecr ortholog. Its GO:0005739 rows cite Mootha et al.'s tissue mitochondrial fractionation/proteomics survey. The reviewed mouse UniProt record instead places PECR in peroxisomes. A mitochondrial fraction in the donor species does not resolve dual targeting of human PECR. [Mouse record](https://www.uniprot.org/uniprotkb/Q99MZ7/entry) · [Mouse mitochondrial proteome](https://pubmed.ncbi.nlm.nih.gov/14651853/)

Release 19.0 includes fungi and stramenopiles below the PAINT node PTN001213257. The last three residues of the canonical sequences in UniProt are transcribed below. H3G759 is an unreviewed predicted dienoyl-CoA reductase. These divergent sequences do not verify substrate preference or yeast/diatom import. [Fungal sequence](https://www.uniprot.org/uniprotkb/Q5A1C0/entry) · [Diatom sequence](https://www.uniprot.org/uniprotkb/B8BZU4/entry) · [Stramenopile sequence](https://www.uniprot.org/uniprotkb/H3G759/entry)

    Q5A1C0 | MGN
    B8BZU4 | DGG
    H3G759 | NNP

Das et al. report membrane fractionation after osmotic shock of guinea-pig peroxisomes. The reductase remained with the membrane fraction. The authors interpreted the weak mitochondrial signal in Figure 6 in light of a peroxisomal marker present in that fraction. They also identify the catalase band separately from the enzyme. Their primary report gives this observation in Results, page 24336. [Full text, partial purification and Figure 6](https://www.academia.edu/51209780/Molecular_Cloning_and_Expression_of_Mammalian_Peroxisomal_trans_2_Enoyl_coenzyme_A_Reductase_cDNAs)

    after osmotic shock of peroxisomes the enzyme activity remained associated with the membrane fraction
The primary studies and source datasets were examined manually. The Perplexity provider was unavailable.

The release-19 eukaryotic node contains 33 leaves. Of 29 current canonical sequences recovered, the following nonmammalian members retain SKL. ORYLA A0A3B3HAD6 SKL; DANRE Q567C7 SKL; CIOIN F6WJS0 SKL; NEMVE A7S1C8 SKL. Divergent termini include CHICK A0A8V0ZIT7 VLS and STRPU A0A7M7G9H7 TVQ. Four accessions did not resolve. The survey does not support narrowing the gain to mammals or a specific loss in the stramenopile branch.

R-HSA-6809810 cites Das et al. for membrane association. This is the same guinea-pig fractionation used for the ortholog transfer. The import event places cargo in the matrix. No cited measurement establishes where within a human peroxisome the reductase reaction occurs.

BOVIN G3X6L7 AKL. Of 29 resolved termini, 19 ended in AKL, SKL or ARL, one ended in PKL, and nine had other tripeptides. [Bovine PECR sequence](https://www.uniprot.org/uniprotkb/G3X6L7/entry)

PANTHER 19.0 coordinate check using the PTHR24317 release alignment and full leaf sequences. FamilyAlignment.embedding maps each match column onto its full sequence. column_of_position maps the human ranges 25–31 and 179–183 to one-based columns 25–31 and 179–183. This numerical coincidence holds for the human anchor. Each line below gives the native coordinates in its own release sequence. All reported mappings were unambiguous.

    Q9BY49 | GGATGIG at 25,26,27,28,29,30,31 | YNLTK at 179,180,181,182,183
    Q5A1C0 | GGLTGIG at 14,15,16,17,18,19,20 | QSLTQ at 173,174,175,176,177
    B8BZU4 | GGGTGIG at 12,15,16,17,18,19,20 | ENMSI at 166,167,168,169,170
    H3G759 | GGGTGIG at 5,6,7,8,9,10,11 | ENLGK at 162,163,164,165,166

The column corresponding to Q9BY49 Tyr179 contains Tyr in 11 of 33 eukaryotic leaves. All 11 belong to Eutheria (PTN000672865), which also contains a pig sequence with Cys at that position. The diatom has two unaligned native residues between positions 12 and 15. UniProt assigns the human proton-acceptor role by similarity (ECO:0000250). Substitution at this site does not establish inactivity or a functional gain boundary. Direct reads and the complete 33-leaf table are in [the coordinate analysis](PECR-bioinformatics/RESULTS.md).
