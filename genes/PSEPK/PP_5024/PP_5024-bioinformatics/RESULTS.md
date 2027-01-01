# The PP_5024 receptor and PP_5023 permease in KT2440

PP_5024, PP_5023 and PP_5022 lie consecutively on the reverse strand and encode a predicted solute-binding receptor, a membrane permease and an ATPase, respectively. Their KEGG assignments are K02030, K02029 and K02028. PP_5023 and PP_5022 overlap by eight bases. PP_5024 is separated from PP_5023 by 79 bases. These assignments and coordinates support a common ABC uptake system. Cotranscription and physical assembly have not been measured. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_5024+ppu:PP_5023+ppu:PP_5022)

The PP_5024 precursor has a predicted signal peptide at 1–24. The mature chain starts at Gly25 and has no annotated transmembrane segment or lipid anchor. Its two domain models cover the same mature-chain region (35–259 and 35–258). The predicted ligand-binding region is continuous. The IPR001320 match covers a region of the soluble substrate-binding fold. It does not provide an ion-conducting pore. Chen et al. measured ligand recognition and ion conduction by GluR0 [source: PMID:10617203 "GluR0 binds glutamate, forms potassium-selective channels"]. The PP_5024 CDD assignment is cd13629, an amino acid-binding domain of the type 2 periplasmic binding fold superfamily. Its PANTHER subfamily SF38 names a glutamine-binding protein. ARBA00027528 maps the matching combination of IPR001638, IPR018313 and Gammaproteobacteria to periplasmic space. [PP_5024 sequence](https://www.uniprot.org/uniprotkb/Q88D05/entry) · [CDD model](https://www.ebi.ac.uk/interpro/entry/cdd/cd13629/) · [ARBA location rule](https://rest.uniprot.org/arba/ARBA00027528.json) · [GluR0 experiments](https://pubmed.ncbi.nlm.nih.gov/10617203/)

PP_5023 has five predicted membrane helices and an ABC type-1 transmembrane domain. The PF00528 profile identifies a binding-protein-dependent transporter permease. The PP_5023 TreeGrafter graft PTN002413074 is the PA5075 leaf (Q9HUA8). Its GO-slim fields include amino acid transport, neutral amino acid transporter activity and plasma membrane. In the PANTHER v20 tree (checked December 25, 2026), the PA5075 leaf carries GO:0015171, GO:0006865 and GO:0005886. PP_5023 and E. coli GlnP (P0AEQ6) share PTHR30614:SF20. PP_5024 and E. coli GlnH (P0AEQ3) share PTHR35936:SF38. See the [GlnP family entries](../../../../interpro/panther/PTHR30614/PTHR30614-entries.csv) and [GlnH family entries](../../../../interpro/panther/PTHR35936/PTHR35936-entries.csv). The GlnP label and the ARBA glutamine prediction support checking that ligand. The graft itself does not report a glutamine assay. [PP_5023 sequence](https://www.uniprot.org/uniprotkb/Q88D06/entry) · [PANTHER v20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614)

## Comparison with the E. coli glutamine importer

The comparative proteins are the experimentally characterized GlnH receptor and GlnP permease of the E. coli glnHPQ operon [source: PMID:3027504 "the glnP and glnQ proteins as well as the glnH protein are essential for glutamine permease activity"]. Global BLOSUM62 alignments used a gap-opening score of −10 and a gap-extension score of −0.5. Identity is reported over aligned residue pairs. The records below give the lengths and SHA-256 digests of the input sequences. [Operon study](https://pubmed.ncbi.nlm.nih.gov/3027504/)

```
Q88D06 320 e7f29660f6746c5ae80e7ce4a477958987bff69060e0827d43f9cae355ac6100
P0AEQ6 219 d0923f74c474ef825b98c77ca3c0442799485fa7a4e6258c6fcf0170be6a5507
Q88D06 vs P0AEQ6: 98/216 identical aligned pairs (45.4%).
Q88D05 266 907a48d8cbb950ee1e29dbcbd6446961ccc4205d6da5685a314e31116dca97a8
P0AEQ3 248 2a29f643120b9ac504bf99e49f0022a4636e121e06d1f8783ce9e3a63e0daed6
Q88D05 vs P0AEQ3: 74/247 identical aligned pairs (30.0%).
```

Seven of 13 GlnH residues within 4 Å of glutamine in 1WDN are identical in PP_5024. H156 aligns to Y191, G119 to T154 and Y185 to L220. Sun et al. proposed that Lys115 and His156 help determine specificity in GlnH [source: PMID:9571045 "apparently contribute to the ligand binding specificity of GlnBP"]. KT2440 retains the lysine but has tyrosine in the aligned histidine position. The T70, R75 and D157 contacts are also conserved. This supports an amino acid-binding pocket. The substitutions make glutamine specificity uncertain. Distances are between nonhydrogen atoms of chain A protein residues and the bound glutamine at residue 227. The GlnH column uses mature chain A numbering and PP_5024 uses full precursor numbering. [GlnH–glutamine structure](https://www.rcsb.org/structure/1WDN) · [Sun et al.](https://pubmed.ncbi.nlm.nih.gov/9571045/)

| GlnH contact | Aligned PP_5024 residue |
| --- | --- |
| D10 | D41 |
| F13 | Y44 |
| F50 | Y82 |
| A67 | S99 |
| G68 | G100 |
| T70 | T102 |
| R75 | R107 |
| K115 | K150 |
| T118 | T153 |
| G119 | T154 |
| H156 | Y191 |
| D157 | D192 |
| Y185 | L220 |

## Native fitness

Borchert et al. measured pooled mutant fitness [source: PMID:38323821 "randomly barcoded transposon insertion sequencing (RB-TnSeq) of P. putida KT2440"]. The scores below come from our extraction of their published set 27 data.

On glutamine as sole nitrogen source, the PP_5024 scores were +0.175 and +0.097 and the PP_5023 scores were −0.065 and +0.020. Rows include all matched set 27 samples for glutamine, asparagine and aspartate. PP_1071 (AatJ) provides a comparison from the same samples. Pooled fitness measures growth and does not establish ligand binding, uptake or exclusion of a substrate. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Published data revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Nitrogen source | Experiment | PP_5024 | PP_5023 | PP_5022 | PP_1071 |
| --- | --- | ---: | ---: | ---: | ---: |
| L-Asparagine (N) | set27IT052 | -0.082 | 0.080 | 0.382 | -0.237 |
| L-Asparagine (N) | set27IT053 | -0.026 | 0.108 | 0.050 | -0.346 |
| L-Aspartate (N) | set27IT038 | 0.004 | -0.131 | 0.453 | -0.442 |
| L-Aspartate (N) | set27IT039 | 0.020 | 0.000 | -0.014 | -0.644 |
| L-Glutamine (N) | set27IT044 | 0.175 | -0.065 | 0.093 | -0.455 |
| L-Glutamine (N) | set27IT045 | 0.097 | 0.020 | -0.287 | -0.243 |

Run `python compare_gln.py /path/to/raw_data` with the published sample and fitness CSV files. FASTA and PDB inputs are fetched by accession and can be supplied locally with `--cache`.
