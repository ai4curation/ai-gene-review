# KT2440 TrkH-I and TrkH-II

The native sequence records predict ten membrane-spanning helices for TrkH-I (PP_3953, Q88FX4) and nine for TrkH-II (PP_4507, Q88EF8). Both proteins carry the TrkH family signature IPR004772 across a multipass membrane protein. The helix counts are topology predictions. Both native sequences align over most of the 485-residue TrkH protein from *Vibrio parahaemolyticus* (VP0032, UniProtKB Q87TN7). The donor is the protein in the structures 3PJZ and 4J9U. [TrkH-I](https://www.uniprot.org/uniprotkb/Q88FX4/entry) · [TrkH-II](https://www.uniprot.org/uniprotkb/Q88EF8/entry) · [Donor structure](https://www.rcsb.org/structure/3PJZ)

```
Q87TN7 (485 aa) vs Q88FX4 (484 aa): 183/474 identical aligned residues (38.6%).
Q87TN7 R468 aligns to Q88FX4 R467.
Q87TN7 (485 aa) vs Q88EF8 (484 aa): 178/471 identical aligned residues (37.8%).
Q87TN7 R468 aligns to Q88EF8 R467.
Q88FX4 (484 aa) vs Q88EF8 (484 aa): 333/484 identical aligned residues (68.8%).
```

Run `python compare_trkh.py Q87TN7.txt ../trkH-I-uniprot.txt ../../trkH-II/trkH-II-uniprot.txt` from this directory with Biopython and the [donor sequence record](https://rest.uniprot.org/uniprotkb/Q87TN7.txt). The script uses global BLOSUM62 alignment with gap opening −10 and extension −0.5. The identity denominator is the number of aligned residue pairs.

In the *V. parahaemolyticus* structure, Arg468 forms part of the pore constriction (PMID:21317882, “Arg468 from the second transmembrane segment of domain 4”). The wild-type residue aligns to Arg467 in both KT2440 proteins. Its conservation supports a shared pore architecture. The physiological contributions of the two paralogs still require measurements in KT2440.

Cao et al. measured different permeation rates for monovalent cations (PMID:21317882, “selective for permeation of K(+) and Rb(+) over smaller ions”). The later single-channel recordings extended the comparison to cesium (PMID:23598339, “TrkH does not discriminate Rb+ and Cs+ from K+”). Replacing most intracellular chloride with gluconate left the reversal potential unchanged in Supplementary Fig. 2d (PMID:23598339, “gluconate, does not affect the reversal potential”). ATP affected gating through the donor's regulatory subunit (PMID:23598339, “single-channel activity of TrkH that is upregulated by ATP via TrkA”). These experiments support a potassium-conducting pore with limited cation selectivity.

IPR004772 assigns membrane, potassium ion transmembrane transport and potassium:chloride symporter activity to the TrkH family. Q87TN7 carries IPR004772 and the electronic symporter annotation. The chloride-substitution result above calls that last mapping into question for the two KT2440 homologs. IPR003445 covers a broader set of cation transport proteins. Two ARBA rules match IPR003445 alone, and the cell-membrane rule matches IPR003445 together with PTHR32024. [UniProt donor](https://rest.uniprot.org/uniprotkb/Q87TN7.txt) · [Source mappings](source-mappings.md)
