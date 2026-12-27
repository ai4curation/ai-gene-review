# H99 ERG11 annotation decisions

The five source rows on CNAG_00040 (J9VHT4) are electronic. None is a PAINT
IBA. The two generic P450 activity mappings are valid parent terms of sterol
14-demethylase activity. The InterPro accessions cited by those rows establish the P450 fold.
A separate IPR050529 match on J9VHT4 identifies the CYP51 group, as do
the cd11042 and sterol demethylase FunFam assignments.
The more specific activity is proposed separately using the experimentally
characterized var. grubii protein Q09GQ2 and a full-length sequence comparison.
[Warrilow et al.](https://pubmed.ncbi.nlm.nih.gov/27161631/)

UniProt assigns H99 J9VHT4 to PTHR24304:SF2. The family review places the reviewed fungal CYP51 enzymes in this mixed subfamily. SF2
also contains vertebrate sterol hydroxylases. Its official hydroxylase label
is insufficient to assign a reaction to this gene. The heme ligand feature
places the iron at the center of the prosthetic group. The predicted membrane
helix supports membrane association. Neither the helix nor the membrane
keyword localizes the native H99 protein to a particular organelle.

QuickGO's is_a ancestors for GO:0008398 include both GO:0004497 and
GO:0016705. The PTHR24304 PAINT table assigns the specific activity to
PTN008399779 and ergosterol biosynthesis to PTN001209323. The family
review assesses both transfers as sound for the reviewed fungal CYP51
recipients. The H99 GOA has no emitted IBA row. The family entries CSV is
a sample and cannot establish the path of an individual sequence in the tree.
[QuickGO ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008398/ancestors?relations=is_a)

Singh et al. measured the H99 sterol pool; their pathway diagram assigns the
demethylation step to Erg11. The pathway call combines that evidence with
the biochemical transfer. [Singh et al.](https://pubmed.ncbi.nlm.nih.gov/28811322/)

**Source of the membrane mapping.** GO_REF:0000044 maps the UniProt
location term SL-0162. The source comment reads
`CC   -!- SUBCELLULAR LOCATION: Membrane {ECO:0000256|ARBA:ARBA00004370}.`
The independent evidence for accepting membrane association is the
Phobius-predicted transmembrane helix at residues 30–49.

A literature search on 2026-12-14 combined *Cryptococcus neoformans*, H99,
ERG11/CNAG_00040 and CYP51 with localization, ER, GFP, microscopy and
fractionation. It found no assay identifying a specific membrane for native
H99 Erg11. Two relevant-looking cryptococcal microscopy studies imaged
Sec61β and Erg6, respectively.
[Sec61β imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC3296764/) · [Erg6 imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC7293587/)
