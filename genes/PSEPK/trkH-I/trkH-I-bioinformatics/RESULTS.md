# KT2440 TrkH-I and TrkH-II

The native sequence records predict ten membrane-spanning helices for TrkH-I (PP_3953, Q88FX4) and nine for TrkH-II (PP_4507, Q88EF8). Both proteins carry the TrkH family signature IPR004772 across a multipass membrane protein. The helix counts are topology predictions. Both native sequences align over most of the 485-residue TrkH protein from *Vibrio parahaemolyticus* (VP0032, UniProtKB Q87TN7). The donor is the protein in the structures 3PJZ and 4J9U. [TrkH-I](https://www.uniprot.org/uniprotkb/Q88FX4/entry) · [TrkH-II](https://www.uniprot.org/uniprotkb/Q88EF8/entry) · [Donor structure](https://www.rcsb.org/structure/3PJZ)

```
Q87TN7 (485 aa) vs Q88FX4 (484 aa): 183/474 identical aligned residues (38.6%).
Q87TN7 (485 aa) vs Q88EF8 (484 aa): 178/471 identical aligned residues (37.8%).
Q88FX4 (484 aa) vs Q88EF8 (484 aa): 333/484 identical aligned residues (68.8%).
```

Run `python compare_trkh.py Q87TN7.txt ../trkH-I-uniprot.txt ../../trkH-II/trkH-II-uniprot.txt` from this directory with Biopython and the [donor sequence record](https://rest.uniprot.org/uniprotkb/Q87TN7.txt). The script uses global BLOSUM62 alignment with gap opening −10 and extension −0.5. The identity denominator is the number of aligned residue pairs.

Cao et al. identified an ion pathway in each TrkH protomer and measured preferential permeation of potassium and rubidium over sodium and lithium. Their later single-channel recordings showed that replacing most intracellular chloride with gluconate had no effect on the reversal potential (Supplementary Figure 2d). TrkA modulated channel opening in response to ATP. These are donor measurements. They support potassium permeation by the KT2440 homologs without assigning chloride coupling, absolute potassium selectivity or an ATP-hydrolysis requirement. [Transport and structure](https://pubmed.ncbi.nlm.nih.gov/21317882/) · [Single-channel measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC3726529/)

IPR004772 assigns potassium ion transmembrane transport, membrane and potassium:chloride symporter activity to the TrkH family. The experimentally characterized channel Q87TN7 also carries the electronic symporter annotation. The two family assignments share a sequence signature. The independent experimental evidence supports potassium conduction and contradicts an obligatory electroneutral KCl cotransport mechanism in the characterized homolog. Both ARBA00028072 and ARBA00026633 have a condition set consisting of IPR003445 alone. They assign metal ion transport and monoatomic cation transmembrane transport, respectively, without identifying the cation. [InterPro family](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR004772/) · [Metal ion rule](https://rest.uniprot.org/arba/ARBA00028072.json) · [Cation transport rule](https://rest.uniprot.org/arba/ARBA00026633.json)
