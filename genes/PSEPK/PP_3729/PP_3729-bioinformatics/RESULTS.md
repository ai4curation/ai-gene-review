# PP_3729 sequence, locus and native measurements

## Position within PTHR35936

PANTHER 19.0 lacks a Q88GJ3 leaf. Run `python place_receptor.py` with the repository release database, MAFFT, Biopython and NumPy. The script inserts the target into the fixed family alignment, treats gaps as unknown, and evaluates the additional unit-cost substitutions for each reference edge. The best placement joins the edge from PTN008444463 to PTN005087872 at a cost of 149 substitutions above the reference tree. The runner-up costs 151. FliY shares the parent node PTN008444463 but lies on a different branch. The small cost difference limits resolution. The amino-acid-binding and periplasm IBD annotations on PTN000438641 belong to a separate clade containing GlnH. The target placement supplies neither of those annotations by inheritance.

```text
172 reference leaves, 256 edges, 284 columns, 257 aligned query residues
Best edge descendants: UniProtKB=Q8EKN6, UniProtKB=Q9HT98, UniProtKB=Q9HTT0, UniProtKB=Q9HWX9, UniProtKB=Q9HX57, UniProtKB=Q9HYX9, UniProtKB=Q9HZU5, UniProtKB=Q9I3I2
149  PTN008444463 -> PTN005087872 (AN110, 8 descendant leaves)
151  PTN005087872 -> PTN002185963 (AN111, 1 descendant leaves)
152  PTN008059011 -> PTN002861656 (AN117, 1 descendant leaves)
152  PTN002185947 -> PTN005087874 (AN92, 7 descendant leaves)
153  PTN005087872 -> PTN008059011 (AN112, 7 descendant leaves)
154  PTN002532497 -> PTN002441997 (AN108, 1 descendant leaves)
154  PTN008059011 -> PTN002441985 (AN114, 1 descendant leaves)
155  PTN002185947 -> PTN002441989 (AN101, 5 descendant leaves)
155  PTN002185947 -> PTN002532497 (AN107, 2 descendant leaves)
157  PTN002441989 -> PTN002185958 (AN105, 1 descendant leaves)
P0AEM9: PTN008669054 -> PTN001826768 -> PTN002548876 -> PTN008669069 -> PTN008669075 -> PTN008669076 -> PTN008059008 -> PTN008444463 -> PTN001056175 -> PTN001826792 -> PTN000438677
P0AEQ3: PTN008669054 -> PTN001826768 -> PTN002548876 -> PTN000438641 -> PTN009157563 -> PTN008444456 -> PTN005087880 -> PTN005087882 -> PTN005087885
P0AEU0: PTN008669054 -> PTN001826768 -> PTN002548876 -> PTN000438641 -> PTN009157563 -> PTN008444456 -> PTN002861664 -> PTN005087854 -> PTN002861665 -> PTN001291502
```

## Ligand comparison

The FliY model assigns three contacts to the amino and carboxyl groups. Arg114 and Asp192 align to Arg94 and Asp174 in PP_3729, whereas Thr109 aligns to Tyr89. Of three modeled thiol contacts only Tyr51 is retained, at Tyr33. Thr158 aligns to Glu139 and Lys182 to Asn164. PMID:32144203 reports docking into an E. coli FliY model. The contacts are predictions even in FliY. The deposited KT2440 sequence has the SF35 cystine-receptor signature and one family-3 binding domain. These observations support the broader ligand class, with substantial uncertainty about the side chain. PA4985 from PAO1, a receptor studied near the aruSR genes, belongs to PTHR30222:SF2 and is a more distant comparison.

Run `python compare_fliy.py` with Biopython. It globally aligns version 1 UniProt precursors to Q88GJ3 version 1 with BLOSUM62 and gap penalties of 10 and 0.5. Identity counts use all alignment columns including gaps.

```text
P0AEM9.1: 59 identities in 305 alignment columns
  Y51 -> Y33
  T109 -> Y89
  R114 -> R94
  T158 -> E139
  K182 -> N164
  D192 -> D174
Q9HUI0.1: 67 identities in 424 alignment columns
```

## KT2440 evidence

PP_3729 overlaps both the hybrid sensor kinase PP_3728 and the regulator PP_3730 (AruR) by four nucleotides on the same strand. The amino-acid permease RocE (PP_3727) lies beyond PP_3728. Coordinates on NC_002947.4 are 4253875–4256127 for PP_3728, 4256124–4256906 for PP_3729 and 4256903–4257619 for PP_3730. Gene order permits cotranscription. It does not identify a physical partner. [KEGG locus records](https://rest.kegg.jp/get/ppu:PP_3727+ppu:PP_3728+ppu:PP_3729+ppu:PP_3730)

The native KT2440 ribosome profiling matrix reports 149, 144 and 95 footprints for PP_3729. RS-counts.csv preserves the complete locus row and header. [Count matrix accompanying PMID:40413180](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

PP_3729 has a fitness score of −1.503 in the arginine carbon-source sample and scores of 0.141 and −0.014 in the two arginine nitrogen-source samples. Scores in the two cysteine nitrogen-source samples are 0.207 and 0.026. An insertion phenotype can reflect regulation or effects on neighboring genes. Growth of a pooled mutant library cannot establish physical binding or identify an importer. The TSV lists the PP_3729 scores from rb_tn_Seq_332.csv for every single-solute carbon- or nitrogen-source sample labeled L-Arginine, L-Cysteine, 4-Aminobutyric acid or 5-Aminovaleric acid in updated_sample_table.csv, joined by expName. [Matrices accompanying PMID:38323821](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)
