# mL46 at the mitochondrial ribosomal central protuberance

In the human 7QI4 model, the tRNA A76 O3′ and the valine carbonyl carbon lie 1.323 Å apart. mL46 Gln175 NE2 approaches A76 N1 at 3.03 Å. Phe165 and Phe215 each contact A76, and Pro218 approaches the attached valine oxygen at 2.85 Å. Gln219 approaches the C74 phosphate at 2.84 Å. The article identifies the same acceptor-end pocket. [Human cryo-EM study](https://pubmed.ncbi.nlm.nih.gov/38769321/) · [Atom pairs](structure.tsv)

| Deposit | Species and ligand | Closest heavy atoms | Distance | Residue pairs within 4 Å |
| --- | --- | --- | ---: | ---: |
| 3J7Y | Human, structural tRNA-Val | mL46 Phe171 CZ to C1667 OP1 | 3.12 Å | 2 |
| 6ZM5 | Human, structural tRNA-Val | mL46 Lys216 O to C1672 O2′ | 2.50 Å | 11 |
| 7QI4 | Human, structural tRNA-Val | mL46 Gln219 NE2 to C74 OP1 | 2.84 Å | 15 |
| 6XYW | Cauliflower, mitochondrial 5S rRNA | mL46 Trp57 NE1 to U37 O3′ | 2.68 Å | 5 |
| 3J6B | Yeast, mitochondrial 21S rRNA | mL46 Lys89 O to U2419 O2′ | 2.87 Å | 34 |

Positions in the table use author numbering. In 3J7Y, Phe171 maps to human Q9H2W6 Phe215. The cauliflower structure models chain AI with Arabidopsis Q8L7U3. The 118-nt RNA chain 3 aligns to the Brassica oleracea mitochondrial 5S gene (NC_016118.1) with 117 identities, one mismatch and one gap. [Chain assignments](chains.tsv) · [5S alignment](plant_rna.tsv)

Human mL46 Asp110 contacts mS29 Lys189 at 2.98 Å. The GDP modeled on mS29 lies 2.84 Å from mS29 and 12.05 Å from mL46. In the membrane-tethered 6ZM5 complex the shortest distance from mL46 to OXA1L is 137.26 Å. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

## Reproduce

Run from the repository root with the project Python environment. The scripts use Biopython, NumPy, SciPy and requests. PDBe provides chain assignments and author numbering, RCSB provides primary citations and RefSeq provides the plant mitochondrial sequence. The coordinate script reports the compressed wwPDB file digest. It uses model 1 heavy atoms, unlabelled or A alternate conformers, and the two specified non-polymer ligands in 7QI4. Each contact count is the number of unique residue pairs with any heavy atoms within 4 Å.

```bash
dir=genes/human/MRPL46/MRPL46-bioinformatics
outdir=$(mktemp -d)
for analysis in structure chains plant_rna; do
    python "$dir/$analysis.py" > "$outdir/$analysis.tsv" || exit 1
    diff -u "$dir/$analysis.tsv" "$outdir/$analysis.tsv" || exit 1
done
```
