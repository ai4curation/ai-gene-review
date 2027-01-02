# LmjF.25.1610 (eIF3f) in Leishmania major

## What the experiments identify

Rezende et al. list the 326-residue Friedlin protein LmjF.25.1610 as eIF3f in Table 2. The initial profile search missed the protein. Detection with native eIF3e in *L. infantum* and subsequent sequence comparisons supported the assignment. Figure 7A images eIF3e in *L. major*. Figure 7B–C analyzes material precipitated from *L. infantum* extract. The two panels neither image eIF3f nor demonstrate direct contact between the two subunits. [Rezende et al., 2014, PMID:25539953](https://pmc.ncbi.nlm.nih.gov/articles/PMC4320536/)

Meleppattu et al. independently recovered subunit f with eIF3e from *L. amazonensis*. Table 1 and Figure 1 identify the corresponding *L. major* locus as LmjF.25.1610. Table 1 gives a different locus, LmjF.07.0640, for subunit h. This supports assignment of the Friedlin protein to eIF3 and a contribution to translation initiation at the complex level. [Meleppattu et al., 2015, PMID:26092695](https://pmc.ncbi.nlm.nih.gov/articles/PMC4513851/)

In the GO is_a/part_of graph, GO:0005852 has GO:0005737 among its ancestors. The accepted eIF3 complex annotation therefore already conveys the cytoplasmic location. [QuickGO ancestors](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005852/ancestors?relations=is_a%2Cpart_of)

## Evidence for peptidase activity

InterPro2GO maps IPR000555 to GO:0008233. Q4Q9T0 has a PF01398 domain call spanning residues 14–99. To check the residue pattern underlying the catalytic interpretation, I searched the entire 326-residue UniProt sequence for H-x-H followed by seven residues, S, two residues and D. Both H-x-H windows, at residues 48–61 (HTHKDTEVPNTKAH) and 116–129 (HLHCEMPHEDGTTP), lack the downstream S-x-x-D at the canonical spacing. Ambroggio et al. determined the Zn coordination in an archaeal JAMM protein and tested the corresponding residues of Csn5. [Q4Q9T0 sequence](Q4Q9T0-uniprot.txt) · [Ambroggio et al., PMID:14737182](https://pubmed.ncbi.nlm.nih.gov/14737182/)

Moretti et al. reported deubiquitinating activity for mammalian eIF3f in a Notch study. This keeps alternative chemistry plausible. A search by Q4Q9T0, LmjF.25.1610 and Leishmania eIF3f with peptidase or deubiquitinase recovered the composition studies above, which do not test cleavage by the Friedlin protein. The electronic mapping alone cannot establish its substrate or catalytic activity. [Moretti et al., PMID:21124883](https://pubmed.ncbi.nlm.nih.gov/21124883/)

## Phylogenetic coverage

The downloaded UniProt record contains no PANTHER accession. Searches of the LEIMA classifications in PANTHER 19.0 and 20.0 by Q4Q9T0 and its locus identifiers also returned no assignment. There is no identified ancestral annotation to request for this protein. The Falcon and Perplexity research providers were unavailable for this review.

## Cytoplasmic translational initiation

The cytoplasmic process (GO:0002183) is inferred from the accepted membership of f in eIF3 (GO:0005852), which has cytoplasm in its GO ancestry. The mass-spectrometry assignments include both Friedlin loci (“f (LmjF25.1610), g and k (LmjF34.2700 and LmjF32.2180), as identified by LC-MS/MS”). In *L. major* promastigotes, the imaged eIF3e protein was “found to strictly localize to the cellular cytoplasm”. This observation corroborates the compartment inference for f. [PMID:26092695, Fig. 1](https://pubmed.ncbi.nlm.nih.gov/26092695/) · [PMID:25539953, Fig. 7A](https://pubmed.ncbi.nlm.nih.gov/25539953/)

As a check on GO annotation practice, the human EIF3E (P60228), EIF3F (O00303) and EIF3G (O75821) records each have an `involved_in` IEA for GO:0002183. The respective UniRules are UR000106293, UR000106280 and UR000106306. [EIF3E](../../human/EIF3E/EIF3E-goa.tsv) · [EIF3F](../../human/EIF3F/EIF3F-goa.tsv) · [EIF3G](../../human/EIF3G/EIF3G-goa.tsv)
