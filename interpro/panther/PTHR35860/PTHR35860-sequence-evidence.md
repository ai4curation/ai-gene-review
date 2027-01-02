# FAM24 sequence and location evidence

PANTHER 19.0 places 17 mammalian leaves below PTN002185195. SF1 contains 12 leaves, SF4 contains two rodent leaves, and SF5 contains three great-ape leaves.

The final column shows alignment columns 1–38 with gaps retained. To reproduce it, use PantherRelease.tree("PTHR35860") and PantherRelease.alignment("PTHR35860") from ai_gene_review.etl.panther_release. Iterate tree.leaves_below(tree.root) and take the first 38 characters of each aligned row. These columns cover the hydrophobic amino termini in the human members.

| Node | Organism | UniProt | Subfamily | Aligned amino terminus |
|---|---|---|---|---|
| PTN002532485 | HUMAN | Q8N5W8 | PTHR35860:SF5 | -----------MPVIAGGILAALLLLIVVVLCLYFKIH |
| PTN002185221 | PANTR | H2R216 | PTHR35860:SF5 | -----------MLVIAGGILAALLLLIVVVLCLYFKIH |
| PTN002861434 | GORGO | G3QW84 | PTHR35860:SF5 | -----------MLVIAGGILAALLLLIVVVLCLYFKIH |
| PTN002532484 | HUMAN | A6NFZ4 | PTHR35860:SF1 | MAKMFDLRTKIMIGIGSSLLVAAMVLLSVVFCLYFKVA |
| PTN002185218 | PANTR | H2Q2Q1 | PTHR35860:SF1 | MAKMFDLRTKIMIGIGSSLLVAAMVLLSVVFCLYFKVA |
| PTN002861432 | GORGO | G3QW89 | PTHR35860:SF1 | MAKMFDLRTKIMIGIGSSLLVATMVLLSVVFCLYLKVA |
| PTN008444422 | MACMU | A0A5F7ZKR9 | PTHR35860:SF1 | --KMFDLRTKIMIGIGSSLLVAAMVLLIVVLCLYVKVA |
| PTN002185214 | MOUSE | Q9DAL9 | PTHR35860:SF4 | MYKPFDLRTIITIIIGCGILTAMFLLIGLVLCLYSKIS |
| PTN002185213 | RAT | D3ZFJ9 | PTHR35860:SF4 | MFSSFDLRTIIMIVIGSGILAAMFLLTGVVLCLYSKIA |
| PTN002185211 | MOUSE | Q8CF27 | PTHR35860:SF1 | ---MFDLRTKVMIGIASTLLIAAIMLITLVFCLYQKIS |
| PTN002185210 | RAT | B1WBS9 | PTHR35860:SF1 | ---MFDLRTKVMIGIASTLLIAAIVLITVVFCLYLKIS |
| PTN008444425 | PIG | A0A5G2QWC4 | PTHR35860:SF1 | -----------MYCIGGGILLAMLVLMAVVICLYYKVA |
| PTN009157529 | HORSE | A0A5F5PND3 | PTHR35860:SF1 | ----------------VALCVTAALLSLDLAEVTLSWL |
| PTN008444427 | HORSE | A0A5F5PYE4 | PTHR35860:SF1 | -CKMFDF--TIMIAIGCGLLIVAFVLMGVIISLCCTIA |
| PTN008058871 | FELCA | A0A337S4Q3 | PTHR35860:SF1 | -----------MFSIAGGILVAMLVLMAVVICLYYKVA |
| PTN002185206 | CANLF | A0A8I3PLS3 | PTHR35860:SF1 | -----------MFCIGGGILMAILVLMGVVIGLYHKIS |
| PTN009157530 | PIG | A0A8W4FJZ7 | PTHR35860:SF1 | VCEMFDL--EIMIAIGGSLLMTAFVLMAVVVCLYYKMA |

## Vocabulary mapping

UniProt Subcellular Location to GO mapping (uniprot-sl2go, 2026-07-06), distributed at https://current.geneontology.org/ontology/external2go/uniprot-sl2go.

UniProtKB-SubCell:SL-0243 Secreted > GO:extracellular region ; GO:0005576

## Mouse and human Fam24b

Human FAM24B (Q8N5W8) and mouse Fam24b (Q9DAL9) meet at PTN002185207, a Euarchontoglires speciation. Separate descendant duplications occur at PTN002185215 in the great-ape branch and PTN002185208 in the rodent branch. Global alignment of the complete release sequences for human Q8N5W8 (94 residues) and mouse Q9DAL9 (119 residues) gives 47/121 identical columns, counting gaps in the denominator. The within-mouse homology reported in Figure S12A of PMID:40572022 is a comparison of the two mouse paralogs.

The source is PANTHER release 19.0. Read the full sequences with PantherRelease().sequences("PTHR35860"), selecting the keys ending in the indicated accessions. Align human first to mouse with Bio.Align.PairwiseAligner in global mode, BLOSUM62, gap opening −10 and extension −0.5. Count exact matches over all columns of the first optimum. Trace both leaf parent paths in the release tree to their first shared node.
