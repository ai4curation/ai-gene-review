# Evidence for the helix 31 modification in 18S rRNA

## Reaction order in budding yeast

Removing the snR35 guide changed the modified nucleotide recovered from the target-containing 18S rRNA fragment. The two-dimensional chromatography pattern was consistent with acp³U. The persistence of the primer-extension stop helps distinguish loss of pseudouridylation from loss of the aminocarboxypropyl group. [source: PMID:19628622 "This pattern infers that depletion of the snoRNA blocks both pseudouridylation and N1 methylation of U1191."] [Liang et al., Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2743053/#F5)

Meyer et al. separated 18S rRNA nucleosides from wild-type yeast and a viable strain lacking Nep1 and Nop6. The wild-type nucleoside had the mass of m¹acp³Ψ. The mutant retained the aminocarboxypropyl group and lost the methyl group. This identifies Nep1's contribution and shows why the unmethylated intermediate is an alternative acceptor for the final reaction. [source: PMID:20972225 "For the ScΔnep1Δnop6 mutant the molecular mass of 344.1099 Da [M-H] was exactly as the theoretical mass of the non-methylated acp3Ψ nucleoside (Supplementary Figure S3B)."] [Meyer et al., Figure 2 and Supplementary Figure S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3045603/)

In the subsequent Tsr3 study, deleting TSR3 eliminated incorporation of the aminocarboxypropyl label in yeast 18S rRNA. Depleting human TSR3 reduced the modification-dependent primer-extension arrest at the corresponding site. In both species the coordinates identify a residue in the 18S sequence within the assembling small subunit. [source: PMID:27084949 "Here we identify the cytoplasmic ribosome biogenesis protein Tsr3 as the responsible enzyme in yeast and human cells."] [Meyer et al., Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4872110/#F1)

## Evidence in Cryptosporidium

The Cryptosporidium small-RNA survey identified four H/ACA snoRNA candidates. It did not assign a guide to the helix 31 uridine. The study used the IOWA-ATCC reference assembly. The predicted Iowa II Cbf5 protein cgd3_3850 belongs to the dyskerin subfamily and is annotated as a fragment. Neither observation specifies which guide recognizes the equivalent of yeast U1191. [source: PMID:35536609 "With manual examination of their motifs and structures, three additional C/D box and four H/ACA box snoRNAs could be annotated (Fig. 4)."] [Cryptosporidium small-RNA survey, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9465071/) · [cgd3_3850](https://www.uniprot.org/uniprotkb/Q5CU83/entry)

Two adjacent Iowa II entries, cgd4_2830 and cgd4_2840, match the same Nep1 subfamily. UniProt marks both as fragments and marks residue 1 as nonterminal in each record. Adjacent fragments could represent separate paralogs or a single gene split between two models. The sequence records leave both possibilities open. The existing Iowa II gene review identifies cgd8_1580 as the Tsr3 candidate for the final reaction. [cgd4_2830](https://www.uniprot.org/uniprotkb/Q5CQY4/entry) · [cgd4_2840](https://www.uniprot.org/uniprotkb/Q5CQY3/entry) · [Iowa II Tsr3 gene review](../genes/CRYPI/cgd8_1580/cgd8_1580-ai-review.yaml)

A Europe PMC title-and-abstract search on 25 December 2026 combining Cryptosporidium with m1acp3, Tsr3, Nep1, Emg1, snR35, the two Nep1 accessions or loci, or the Tsr3 accession or locus returned zero hits. The site coordinate and the chemical identity of the product in Iowa II remain open.

## Database evidence

The GO editorial ontology assigns N1-specific rRNA pseudouridine methylation to GO:7770167, a child of GO:0070037. Its exact Rhea match, RHEA:46696, applies to a pseudouridine in rRNA. RHEA:54308 describes the same reaction specifically at yeast Ψ1191. On 25 December 2026 QuickGO listed only the N3 child under GO:0070037, and the repository’s configured ontology lacked GO:7770167. The module therefore uses the released parent for validation and names the editorial child in the Nep1 description. [GO editorial ontology, revision 9d4a380](https://github.com/geneontology/go-ontology/blob/9d4a3804399d78c3f32e35e1753158f2453f2089/src/ontology/go-edit.obo) · [General reaction](https://www.rhea-db.org/rhea/46696) · [Yeast reaction](https://www.rhea-db.org/rhea/54308)

The following UniProtKB cross-references were checked on 25 December 2026. The entry versions are from 4 November 2026.

| Iowa II protein | Entry version | InterPro record | PANTHER subfamily record |
| --- | --- | --- | --- |
| [Q5CU83](https://rest.uniprot.org/uniprotkb/Q5CU83.txt) | 91 | `DR   InterPro; IPR012960; Dyskerin-like.` | `DR   PANTHER; PTHR23127:SF0; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT DKC1; 1.` |
| [Q5CQY4](https://rest.uniprot.org/uniprotkb/Q5CQY4.txt) | 65 | `DR   InterPro; IPR005304; Rbsml_bgen_MeTrfase_EMG1/NEP1.` | `DR   PANTHER; PTHR12636:SF5; RIBOSOMAL RNA SMALL SUBUNIT METHYLTRANSFERASE NEP1; 1.` |
| [Q5CQY3](https://rest.uniprot.org/uniprotkb/Q5CQY3.txt) | 74 | `DR   InterPro; IPR005304; Rbsml_bgen_MeTrfase_EMG1/NEP1.` | `DR   PANTHER; PTHR12636:SF5; RIBOSOMAL RNA SMALL SUBUNIT METHYLTRANSFERASE NEP1; 1.` |
