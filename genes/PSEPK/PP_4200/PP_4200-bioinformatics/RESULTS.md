# Four KT2440 binding-protein family members

| Locus | Predicted signal | Mature N-terminus | Binding-protein evidence | PANTHER subfamily |
| --- | --- | --- | --- | --- |
| PP_4200 | 1–23 | Ala24 | SMART domain 28–259 of 273 residues | SF6 |
| PP_4270 | 1–17 | Asp18 | SMART domain 21–245 of 268 residues | SF6 |
| PP_0521 | 1–20 | Ala21 | Gene3D periplasmic binding protein-like II fold in a 247-residue precursor | SF6 |
| PP_4246 | 1–27 | Gly28 | SMART domain 32–261 of 266 residues | SF25 |

Each predicted mature chain starts with a residue other than cysteine and lacks an annotated transmembrane segment. The export signals, mature N-termini and binding-protein folds support a soluble periplasmic location. SF6 predicts a receptor of a polar amino acid transport system; SF25 identifies a more general ABC substrate-binding protein family. KEGG assigns K02030 to PP_4270 and PP_0521. The PP_4200 and PP_4246 entries carry no KO assignment. Neither the family names nor the flanking genes identify a specific ligand or an interacting transporter. [PP_4200](https://www.kegg.jp/entry/ppu:PP_4200) · [PP_4270](https://www.kegg.jp/entry/ppu:PP_4270) · [PP_0521](https://www.kegg.jp/entry/ppu:PP_0521) · [PP_4246](https://www.kegg.jp/entry/ppu:PP_4246)

The ARBA00027128 branch that matches PP_4200, PP_4270 and PP_4246 requires IPR001638, PTHR35936 and Pseudomonadati. It assigns extracellular region. GO:0005576 is an is_a/part_of ancestor of GO:0030288 in QuickGO. This family-and-taxon rule cannot identify which exported compartment contains the mature protein. PP_0521 has the fold prediction and lacks the IPR001638 call. [UniProt ARBA rule](https://rest.uniprot.org/arba/ARBA00027128?format=json) · [QuickGO ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/ancestors?relations=is_a,part_of)

## Native fitness evidence

Borchert et al. report pooled insertion-mutant fitness. Each gene has scores in all 332 samples. For each extreme below, the final column gives the other measurements with the same experiment set and condition description. [Primary study, PMID 38323821](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Source matrix and sample metadata](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

| Locus | Extreme | Condition | Sample and fitness | Other samples |
| --- | --- | --- | --- | --- |
| PP_4200 | Minimum | 3-methyl-1-butanol (C) | set16IT010 −0.606 | set16IT011 −0.382 |
| PP_4200 | Maximum | DL-2-aminobutyrate (N) | set27IT029 +0.665 | set27IT028 +0.508 |
| PP_4270 | Minimum | Caprolactam (N) | set27IT021 −0.425 | set27IT020 −0.051 |
| PP_4270 | Maximum | Hydantoin (N) | set27IT025 +0.373 | set27IT024 +0.271 |
| PP_0521 | Minimum | 1,5-pentanediol (C) | set12IT038 −0.174 | set12IT008 −0.061 |
| PP_0521 | Maximum | Adaptation in M9, time course 3, day 3 | set8IT081 +0.176 | None in this set |
| PP_4246 | Minimum | D-lysine, 10 mM (C) | set7IT062 −0.231 | set7IT056 +0.270 |
| PP_4246 | Maximum | Vanillin (C) | set12IT001 +0.561 | set12IT031 +0.335 |

The positive scores for PP_4200 with DL-2-aminobutyrate indicate a relative growth advantage for the disrupted gene in those samples. They do not demonstrate uptake or binding of that amino acid. For PP_4246 the two D-lysine samples even differ in sign. None of these measurements establishes what the mature proteins bind.

Run `python3 fitness.py PATH_TO_RAW_DATA` on the linked revision to reproduce the counts, extrema and matched samples.
