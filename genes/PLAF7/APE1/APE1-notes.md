# APE1 in P. falciparum 3D7

O97240 (PF3D7_0305600) is the ExoIII-family comparator for the existing P. berghei APE1 review. PfApn1 is the separate endonuclease IV homolog. The primary abstract identifies the assayed protein but does not name the assay strain or construct.

- **Protein and compartment.** PMID:33743509 — “We explored the targeting and biochemical properties of the ExoIII homolog PfApe1.” PMID:33743509 — “PfApe1 localized in the mitochondrion and exhibited AP-site cleavage, 3'-5' exonuclease, 3'-phosphatase, nucleotide incision repair (NIR) and RNA cleavage activities indicating a wider functional role than PfApn1.” The knockout phenotype is outside the species scope of this gene review.
- **Two incision reactions.** PMID:33743509 — “Unlike APE1, where AP-site cleavage and NIR activities could be mutually exclusive based on pH and Mg2+ ion concentration, PfApe1 was optimally active under similar conditions suggesting that it can function both as an AP-endonuclease in BER and directly cleave damaged bases in NIR under similar physiological conditions.” GO:0006289 requires excision of a damage-containing oligonucleotide. The reported NIR reaction is direct incision at damaged bases.
- **DNA termini and RNA.** PMID:33743509 — “PfApe1 localized in the mitochondrion and exhibited AP-site cleavage, 3'-5' exonuclease, 3'-phosphatase, nucleotide incision repair (NIR) and RNA cleavage activities indicating a wider functional role than PfApn1.” The PfApe1 UniProt function comment identifies terminal phosphates on duplex DNA and a recessed RNA–DNA hybrid as substrates. The phosphate reaction supports GO:0046403. The native role of hybrid cleavage and the products needed to interpret GO:0004532 are separate questions.
- **Sequence-based assignments.** PMID:12368867 — “During annotation, we assign Gene Ontology terms to the predicted gene products, and observe clustering of some malaria-specific terms to specific chromosomes.” Neither GeneDB ISS row records a donor. They are distinct from the later direct biochemical evidence.

## PAINT

PANTHER 19.0 places O97240 at PTN001100823 in PTHR22748:SF6. The four activity and process gains are at PTN000507731. The target itself is a seed for each. The nuclear gain at PTN001862989 spans both descendant branches. APE1-phylo.yaml records the ortholog and paralog relationships for each donor. APE1-paint.tsv contains the release header and columns 1–8 of IBD.gaf (2026-08-28) selected by the lineage nodes in that file. Candidate PAINT requests are to check nuclear-location transfer to the mitochondrial Plasmodium branch and to identify the assay behind the parasite GO:0008081 IDA seed. No request has been filed.

## Source availability

The tracked publications are abstract records. Substrate details from CC:FUNCTION are explicitly attributed to UniProt. The Perplexity deep-research recipe reported that the provider was unavailable.

The GO:0008081 IDA cites PMID:33743509 without an assay locator. The abstract quoted above reports both backbone cleavage and terminal phosphate hydrolysis. The latter independently supports GO:0046403. The intended basis of the IDA and its use as a PAINT seed remain unresolved.

The exact-term QuickGO annotation query for GO:0046403 on 2026-12-27 returned no rows for human APEX1 (P27695) or yeast APN1 (P22936), and five for human PNKP (Q96T60), including two IDAs. The GO definition specifies release of phosphate from a terminal 3′ phosphate on DNA. The direct PfApe1 result quoted above supports a separate activity row. No entry for O97240 or PF3D7_0305600 appeared in the GO-CAM index on main.

## Phosphodiester hydrolysis and organelle resolution

QuickGO and the repository GO graph both exclude GO:0008081 from the is_a/part_of ancestors of GO:0003906 and GO:0008311. The two nuclease reactions do hydrolyse DNA backbone phosphodiesters. Both phosphodiesterase rows are accepted at that level. The IDA assay locator remains open. [AP-site endonuclease ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0003906/ancestors?relations=is_a,part_of) and [duplex DNA exonuclease ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008311/ancestors?relations=is_a,part_of).

The subcellular location and the inferred mitochondrial transit feature in O97240 trace to the same study. The reported location and in vitro DNA activities, quoted above from PMID:33743509, do not independently resolve the matrix. For RNA cleavage, the substrate is known but a verified product analysis is still needed to distinguish exonucleolysis from internal cleavage. The native RNA substrate is a separate biological question.

Both parasite AP endonucleases are described as mitochondrial. PMID:33743509 — “Of the two AP-endonucleases of the BER pathway encoded in the parasite nuclear genome, the EndoIV homolog PfApn1 has been identified as a mitochondrial protein with restricted functions.” The enzyme responsible for nuclear AP-site incision remains unspecified by this study.
