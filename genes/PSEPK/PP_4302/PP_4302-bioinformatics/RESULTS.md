# PP_4302 and the bacterial urea transporter family

Phobius calls nine membrane-spanning segments in the 291-residue KT2440 sequence. The experimentally determined dvUT protomer contains ten membrane-spanning helices and two reentrant elements. This discrepancy limits assignment of the exact KT2440 helix boundaries. Both halves of the target align to the bacterial UT-family pore. ARBA00027786 matches IPR004937 and IPR029020 together in one condition set. IPR004937 identifies the urea transporter family and supplies the separate InterPro2GO mapping to urea transport. [KT2440 sequence](https://www.uniprot.org/uniprotkb/Q88EZ8/entry) · [ARBA rule](https://rest.uniprot.org/arba/ARBA00027786.json) · [dvUT structure](https://www.rcsb.org/structure/3K3F)

The global alignment contains 90 identical residues across 281 aligned positions. Five of six central filter positions are identical, including both threonines (dvUT Thr130 and Thr294, KT2440 Thr128 and Thr261). The sixth is Val188 in dvUT and Ile165 in PP_4302. Levin et al. measured radiolabeled urea uptake with the *Desulfovibrio vulgaris* transporter (Figure 1) and resolved its continuous pore and central filter (Figure 3). Their methods include *P. putida* in a list of homologs screened. The reported flux measurements and structures concern dvUT. The conserved architecture supports passive urea permeation in KT2440, while transport kinetics and net flux direction under native conditions remain open. [Levin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2871279/)

The PP_4302 fitness scores were −0.071 and −0.132 in the two samples with urea as sole nitrogen source. This pooled growth measurement does not quantify channel flux. KT2440 also carries the distinct UrtABCDE uptake system. These data alone cannot establish the relative contributions of the two systems. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Published sample and fitness tables](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

Run `python compare_ut.py Q72CX3.txt ../PP_4302-uniprot.txt /path/to/raw_data` from this directory with Biopython, the [dvUT UniProt record](https://rest.uniprot.org/uniprotkb/Q72CX3.txt), and the published data revision linked above. The global alignment uses BLOSUM62 and gap penalties of −10 and −0.5. Positions are numbered from the initial methionine.

```
90/281 identical aligned residues (32.0%).
V25 aligns to V24.
V188 aligns to I165.
L84 aligns to L83.
L247 aligns to L223.
T130 aligns to T128.
T294 aligns to T261.
set27IT008: -0.071
set27IT009: -0.132
```
