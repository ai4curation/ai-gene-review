# ATP contacts in the Arabidopsis chloroplast import motor

In the ATP-bound Arabidopsis model 8XKU, neither of the two modeled ATP molecules has a protein heavy atom from Ycf2 (chain D) within 4 Å. ATP A 902 contacts chains A (FtsHi4) and F (FtsHi2). ATP B 1103 contacts chains A and B (FtsH12). The companion apo model 8XKV contains no modeled ATP. These are counts of resolved ligands in two reconstructions. They cannot exclude transient occupation of a Ycf2 nucleotide site or measure hydrolysis.

Liang et al. deposited the Arabidopsis motor coordinates used here. [source: PMID:39197452 "Here, we present the structures of the Ycf2-FtsHi and TIC complexes from Arabidopsis and an ultracomplex formed between them from Pisum."] [ATP-bound structure](https://www.rcsb.org/structure/8XKU) · [Apo structure](https://www.rcsb.org/structure/8XKV)

## Reproduce the check

From this folder, run the commands below with an output directory outside the checkout. The recipe downloads the deposited mmCIF and runs the script with the repository's Biopython dependency (tested with 1.85).

```sh
just contacts 8xku /tmp/ycf2-coordinates
just contacts 8xkv /tmp/ycf2-coordinates
```

The script enumerates ATP residues in the first coordinate model, then searches for standard amino acid residues with a heavy atom within 4 Å of a ligand heavy atom. Chain and residue identifiers use the authors' numbering. For each polymer, the script joins the author chain IDs in `_entity_poly.pdbx_strand_id` to `_entity.pdbx_description` by entity ID, including polymers reported as UNK. The criterion includes contacts across subunit interfaces. It makes no assignment of catalytic activity.

```text
8xku.cif.gz: 2 modeled ATP molecules
auth chain A: Probable inactive ATP-dependent zinc metalloprotease FTSHI 4, chloroplastic
auth chain B: ATP-dependent zinc metalloprotease FTSH 12, chloroplastic
auth chain C: Probable inactive ATP-dependent zinc metalloprotease FTSHI 5, chloroplastic
auth chain D: Protein Ycf2
auth chain E: Probable inactive ATP-dependent zinc metalloprotease FTSHI 1, chloroplastic
auth chain F: Probable inactive ATP-dependent zinc metalloprotease FTSHI 2, chloroplastic
auth chain G: AtTam46
auth chain H: At4g28210
auth chain I: Malate dehydrogenase, chloroplastic
auth chain J: Malate dehydrogenase, chloroplastic
auth chain K: Aspartyl/glutamyl-tRNA (Asn/Gln) amidotransferase subunit B
auth chain L: UNK
auth chain M: UNK
auth chain N: UNK
auth chain O: UNK
auth chain P: UNK
auth chain R: Embryo defective 2737
ATP A 902: protein chains within 4 Å: A, F
ATP B 1103: protein chains within 4 Å: A, B
8xkv.cif.gz: 0 modeled ATP molecules
auth chain A: Probable inactive ATP-dependent zinc metalloprotease FTSHI 4, chloroplastic
auth chain B: ATP-dependent zinc metalloprotease FTSH 12, chloroplastic
auth chain C: Probable inactive ATP-dependent zinc metalloprotease FTSHI 5, chloroplastic
auth chain D: Protein Ycf2
auth chain E: Probable inactive ATP-dependent zinc metalloprotease FTSHI 1, chloroplastic
auth chain F: Probable inactive ATP-dependent zinc metalloprotease FTSHI 2, chloroplastic
auth chain G: AtTam46
auth chain H: At4g28210
auth chain I: Malate dehydrogenase, chloroplastic
auth chain J: Malate dehydrogenase, chloroplastic
auth chain K: Aspartyl/glutamyl-tRNA (Asn/Gln) amidotransferase subunit B
auth chain L: UNK
auth chain M: UNK
auth chain N: UNK
auth chain O: UNK
auth chain P: UNK
auth chain R: Embryo defective 2737
```

## Nucleotide-site comparison

Poplar A4GYV4 residues 1638–1645 read GSIGTGRS. Arg1644 occupies the usual lysine position in Walker A. Poplar residues 1739–1750 read IIWIPNIHDLDV. The Walker-B-like segment has Asp1747 followed by Leu1748 and lacks a canonical DE pair.

From the repository root, reproduce both one-based sequence windows with the following command.

```sh
uv run ai-gene-review sequence-read residues POPTR ycf2-1 $(seq 1638 1645) $(seq 1739 1750)
```

The Arabidopsis record P56786 (sequence version 1) has the same two windows at 1648–1655 and 1748–1759. In Supplemental Figure S1 of Xing et al., the Arabidopsis Walker A window aligns within the first predicted Chlamydomonas ATPase domain. The corresponding algal stretch differs across a gap and lacks the plant GSIGTGRS motif. The alignment block ending at Arabidopsis residue 1659 ends at algal residue 2038. RefSeq NP_958421.1 residues 2012–2038 read QISKNILLVNPKTTSNNLVDYNVLLIQ. In the published alignment columns, Arabidopsis Arg1654 (poplar Arg1644) aligns with Orf2971 Asn2033. The two compared flowering plants share Arg at this position. The enzymatic assay on algal ATPase1 therefore does not test that Arg-bearing sequence. [Published alignment, supplemental Fig. S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9421593.1/koac180_supplementary_data.zip) · [Arabidopsis sequence](https://www.uniprot.org/uniprotkb/P56786/entry) · [Algal sequence](https://www.ncbi.nlm.nih.gov/protein/NP_958421.1)

The relevant columns of supplemental Figure S1 read as follows. Positions are one-based.

```text
C. reinhardtii  2021  NPKTTSNNLVDYNVLLIQ  2038
A. thaliana     1648  GSIGTG------RSYLVK  1659
```

To check the comparator sequences with Biopython, save the FASTA records for P56786 and NP_958421.1 under their accession names, then run:

```python
from Bio import SeqIO

arabidopsis = SeqIO.read("P56786.fasta", "fasta").seq
orf2971 = SeqIO.read("NP_958421.1.fasta", "fasta").seq
print(arabidopsis[1647:1655], arabidopsis[1747:1759], orf2971[2011:2038])
```

Neither algal domain contains the exact plant Walker A sequence in the intervals assigned by Xing et al. [source: PMID:35708659 "Orf2971 possesses two AAA+ ATPase domains, amino acids 2,012–2,107 (AAA+ ATPase1) and amino acids 2,279–2,392 (AAA+ ATPase2), in its C-terminal region as predicted by NCBI (national center for biotechnology information)."] The stronger algal activity belongs to ATPase2. [source: PMID:35708659 "The ATP hydrolysis activity of the first AAA+ ATPase1 domain was significantly lower than for AAA+ ATPase2 suggesting that the second AAA+ ATPase domain is the major functional unit (Figure 7, D and E)."] The assays demonstrate that divergent algal fragments can hydrolyze ATP. They leave binding and turnover at the flowering-plant site open.
