# PP_3223 and the PP_3220–PP_3223 importer

The four genes form a consecutive reverse-strand locus. In transcriptional order, KEGG assigns PP_3223 to a substrate-binding protein (K02035), PP_3222 and PP_3221 to complementary membrane subunits (K02033 and K02034), and PP_3220 to an ATP-binding protein (K02031 and K02032). The KO names admit peptides and nickel complexes. The locus establishes the architecture of a binding-protein-dependent importer. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_3220+ppu:PP_3221+ppu:PP_3222+ppu:PP_3223)

PP_3223 carries a signal peptide at residues 1–19. The sequence immediately around the cleavage site is LTAC, with cysteine at the start of the predicted mature chain. L17–T18–A19–C20 is a lipobox at the predicted cleavage site, supporting lipidation of Cys20 on the periplasmic side of the cell envelope. Direct evidence for modification or the membrane of attachment is missing. PP_3222 and PP_3221 instead have five and six predicted transmembrane helices, respectively, and a PF00528 transport domain.

The release 20 PANTHER tree places PTN009110297 at a Eubacteria duplication with 66 descendant leaves. Its displayed subfamily name is “NICKEL ABC TRANSPORTER, SOLUTE-BINDING PROTEIN.” The node carries peptide, dipeptide and oligopeptide transport processes. Its molecular-function list gives generic transporter terms. The PP_3223 record has the SF10 oligopeptide-binding-protein-related label and a broad NikA/DppA/OppA-like CDD fold. These assignments use different levels of the tree. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30290)

Descendants include E. coli OppA (P23843, PTN000767696) and MppA (P77348, PTN000767693). Direct binding experiments on OppA favored basic tri- and tetrapeptides. MppA-mediated uptake uses a distinct cell-wall peptide. These results establish ligand recognition by particular E. coli proteins. They leave the substrate of the KT2440 receptor open. [OppA binding measurements](https://pubmed.ncbi.nlm.nih.gov/21983341/) · [MppA uptake study](https://pubmed.ncbi.nlm.nih.gov/9495761/)

Run `python3 inspect_tree.py` to report the node fields and comparator accessions from PANTHER, or supply a saved treeinfo response with `--tree`. The node counts above come from release 20.

## Comparison with ligand-characterized receptors

OppA covers a longer region of PP_3223 than NikA does. The raw alignment scores describe similarity over different spans and cannot distinguish ligands. PP_3223 and OppA share the PTHR30290:SF10 assignment. NikA belongs to SF37. In E. coli, OppA binds peptides and NikA recognizes a nickel–histidine complex. The local alignments support homology to both receptors. The subfamily assignment favors peptides as candidates, but sequence similarity alone does not establish which ligand PP_3223 delivers. [OppA binding study](https://pubmed.ncbi.nlm.nih.gov/21983341/) · [NikA binding and uptake study](https://pubmed.ncbi.nlm.nih.gov/22885853/)

| E. coli protein | Identical residues / aligned columns | PP_3223 span (539 aa) | Comparator span | BLOSUM62 score |
| --- | ---: | ---: | ---: | ---: |
| OppA (P23843) | 121/546 | 7–506 | 9–509 of 543 | 172 |
| NikA (P33590) | 111/444 | 75–505 | 66–489 of 524 | 237 |

In the Ni–histidine-bound NikA structure, chain A His416 coordinates nickel (2.44 Å). Chain A begins at precursor residue 23, placing this histidine at position 438 of P33590. NikA His438 aligns to Ala450 in PP_3223. Alanine lacks the coordinating imidazole side chain. Given the low sequence identity, this weighs against transferring this particular site and leaves the native ligand open. [4I8C crystal structure and primary citation](https://www.rcsb.org/structure/4I8C)

Run `uv run --script compare_receptors.py oppA.txt nikA.txt` with the [OppA](https://rest.uniprot.org/uniprotkb/P23843.txt) and [NikA](https://rest.uniprot.org/uniprotkb/P33590.txt) UniProt flat files. The script aligns the full precursors locally using BLOSUM62 and gap scores of −11 (open) and −1 (extend). The denominator includes gap columns. Coordinates are one-based and inclusive.
