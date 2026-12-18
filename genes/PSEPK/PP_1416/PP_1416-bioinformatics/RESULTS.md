# Citrate transporter subunit comparisons

PP_1416 shares 443 of 504 aligned residues with PA14 TctA (PA14_54570, A0A0H2Z7A0).
PP_1417 shares 91 of 156 aligned residues with PA14 TctB (PA14_54550, A0A0H2Z5W9).
PP_1418 shares 282 of 325 aligned residues with PA14 TctC (PA14_54540, A0A0H2Z6Z0).
PP_1418 shares 196 of 324 aligned residues with Salmonella Typhimurium LT2 TctC (STM2786, Q9FA46).

| KT2440 locus | Comparator | Identity over paired residues | KT2440 coverage | Comparator coverage |
| --- | --- | ---: | ---: | ---: |
| PP_1416 | A0A0H2Z7A0 | 87.9% | 100.0% | 99.8% |
| PP_1417 | A0A0H2Z5W9 | 58.3% | 96.9% | 100.0% |
| PP_1418 | A0A0H2Z6Z0 | 86.8% | 99.7% | 99.4% |
| PP_1418 | Q9FA46 | 60.5% | 99.4% | 99.7% |

The three one-to-one PA14 comparisons match the relative order of the three Tct subunits in the two citrate uptake loci. The TctB comparison has the lowest sequence identity but spans nearly the entire protein. The Salmonella comparison connects PP_1418 to the species in which the periplasmic receptor was purified. The native KT2440 study tested growth after disrupting TctA. Its result supports the citrate assignment for the locus, while the individual TctB and TctC assignments depend on comparative evidence. [KT2440 growth study](https://doi.org/10.1111/1758-2229.12704), [PA14 transporter study](https://doi.org/10.1128/jb.00284-22), [Salmonella binding study](https://pubmed.ncbi.nlm.nih.gov/6141166/)

Run `uv run python compare_subunits.py` from this directory. The local pyproject.toml specifies the Biopython version used for the table. The script reads the KT2440 UniProt records from their gene folders and the comparator sequences from `reference_subunits.fasta`. It aligns each pair globally with BLOSUM62, a gap opening score of −10 and a gap extension score of −0.5. Coverage is the number of columns containing two residues divided by that protein's length. The FASTA headers identify the accession, locus, strain and UniProt sequence version.

## Position of the uptake step

The KT2440 iJN1463 model assigns PP_0147 to citrate transport between the periplasm and cytoplasm in CITt_kt.
It assigns PP_1416, PP_1417 and PP_1418 jointly to the inner membrane citrate uptake reaction CITt4pp_1.
The first gene rule also allows PP_2703 or PP_2057. The second requires all three Tct components, including the receptor that captures citrate in the periplasm. The rules describe reaction requirements. They do not measure physical association among the proteins. The transported ions in these reactions are model assumptions. [CitN reaction and gene rule](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/CITt_kt), [TctABC reaction and gene rule](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/CITt4pp_1)

## Identification of the Salmonella receptor

The predicted mature STM2786 protein starts at Gln23 with QEAPSRTE, matching the first eight residues of purified Salmonella C1 in Table II. Sweet et al. also detected pyroglutamate in the blocked C2 form, consistent with cyclization of the same N-terminal glutamine. UniProt entry Q9FA46 (version 105) predicts a signal peptide at residues 1–22. The reference FASTA in this directory contains the full precursor. PP_1418 has its own predicted signal peptide at residues 1–23. [Sweet et al., Table II](https://pubmed.ncbi.nlm.nih.gov/6141166/), [STM2786 sequence and signal peptide](https://www.uniprot.org/uniprotkb/Q9FA46/entry)
