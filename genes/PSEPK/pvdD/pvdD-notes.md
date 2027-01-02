# pvdD Gene Review Notes

## Identity and Context

- `pvdD` is `PP_4219` in *Pseudomonas putida* KT2440 and was previously annotated as `ppsD`. [source: PMID:31451546 "pvdD (PP_4219; previously annotated as ppsD), which does not produce pyoverdine"] (Arginine Biosynthesis Modulates Pyoverdine Production and Release in *Pseudomonas putida* as Part of the Mechanism of Adaptation to Oxidative Stress)
- UniProt `Q88F79` is a 3470 aa multimodular non-ribosomal peptide synthetase with repeated AMP-binding, condensation, phosphopantetheine carrier, and terminal thioesterase domains, consistent with a soluble cytosolic NRPS assembly-line enzyme. [source: file:PSEPK/pvdD/pvdD-uniprot.txt "Non-ribosomal peptide synthetase"] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR010071; AA_adenyl_dom."] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR001242; Condensation_dom."] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR006162; Ppantetheine_attach_site."] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR001031; Thioesterase."]

## Main Functional Conclusions

- `pvdD/PP_4219` is a pyoverdine structural gene in KT2440. [source: PMID:31451546 "the genes analyzed were pvdD and pvdA, encoding a pyoverdine nonribosomal peptide synthetase and a protein involved in pyoverdine side chain synthesis, respectively"] (Arginine Biosynthesis Modulates Pyoverdine Production and Release in *Pseudomonas putida* as Part of the Mechanism of Adaptation to Oxidative Stress)
- Loss of `pvdD` abolishes pyoverdine production, making it an appropriate negative control for pyoverdine-deficient phenotypes. [source: PMID:31451546 "pvdD (PP_4219; previously annotated as ppsD), which does not produce pyoverdine"] (Arginine Biosynthesis Modulates Pyoverdine Production and Release in *Pseudomonas putida* as Part of the Mechanism of Adaptation to Oxidative Stress)
- KT2440 uses pyoverdine as its characterized siderophore, not enterobactin. [source: PMID:19459056 "Structural analysis of the pyoverdine produced by the closely related P. putida KT2440 showed that this strain produces an already characterised pyoverdine, but different from P. entomophila, and no evidence was found for the production of a second siderophore."] (Siderophore-mediated iron acquisition in the entomopathogenic bacterium *Pseudomonas entomophila* L48 and its close relative *Pseudomonas putida* KT2440)
- The KT2440 pyoverdine structures recovered experimentally are the known pyoverdines G4R and G4R A. [source: PMID:28631237 "In Pseudomonas sp. putida KT2240 samples, the known pyoverdines G4R and G4R A were readily confirmed."] (Structural characterization of pyoverdines produced by *Pseudomonas putida* KT2440 and *Pseudomonas taiwanensis* VLB120)
- pvdD/PP_4219 is a pyoverdine nonribosomal peptide synthetase required for pyoverdine production in P. putida KT2440.

## GO Curation Implications

- Enterobactin-specific terms in the seeded GOA are incorrect for `pvdD`; they should be replaced with pyoverdine- or siderophore-specific process terms. [source: PMID:19459056 "this strain produces an already characterised pyoverdine"] (Siderophore-mediated iron acquisition in the entomopathogenic bacterium *Pseudomonas entomophila* L48 and its close relative *Pseudomonas putida* KT2440) [source: PMID:31451546 "pyoverdine nonribosomal peptide synthetase"] (Arginine Biosynthesis Modulates Pyoverdine Production and Release in *Pseudomonas putida* as Part of the Mechanism of Adaptation to Oxidative Stress)
- Generic `catalytic activity` is too weak; the protein is better described as a non-ribosomal peptide synthetase with amino acid ligation chemistry and phosphopantetheine-dependent carrier modules. [source: file:PSEPK/pvdD/pvdD-uniprot.txt "Non-ribosomal peptide synthetase"] [source: PMID:12700264 "showing that PvdD has peptide synthetase activity."] (Substrate specificity of the nonribosomal peptide synthetase PvdD from *Pseudomonas aeruginosa*)
- `phosphopantetheine binding` is directionally right but under-specific for this enzyme class; `phosphopantetheine-dependent carrier activity` better captures the carrier-module function of the PCP domains. [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR020806; PKS_PP-bd."] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "InterPro; IPR006162; Ppantetheine_attach_site."]
- `cytosol` is the better localization term over generic `cytoplasm` for this large soluble bacterial NRPS. [source: file:PSEPK/pvdD/pvdD-uniprot.txt "Reference proteome"] [source: file:PSEPK/pvdD/pvdD-uniprot.txt "Non-ribosomal peptide synthetase"]
- phosphopantetheine binding is directionally right but under-specific for this enzyme class; phosphopantetheine-dependent carrier activity better captures the carrier-module function of the PCP domains.

## Missing Ontology Coverage

- GO has `pyoverdine biosynthetic process` but lacks a pyoverdine-specific synthetase complex term; this absence likely drives over-transfer to `enterobactin synthetase complex`.


## Full-gene re-review, 2026-09-20

Reviewed all ten source rows and both core functions. Restored catalytic activity, cytoplasm, phosphopantetheine binding, core amino-acid activation and secondary-metabolite biosynthesis. Kept the specific enterobactin/DHB-serine/complex corrections, but removed unverified transfer of P. aeruginosa threonine-module assignments to the three-module KT2440 target. Read the complete Falcon report and incorporated its target-versus-comparator limitations. GO:0072330 remains UNDECIDED pending chemical-structure review: a pyoverdine name alone does not exclude a monocarboxylic acid. Source rows unchanged and no NEW added.

PMID:25895945 specifically establishes three KT2440 structures (Asp-Orn-OHAsp-Dab-Gly-Ser-cOHOrn), two with cyclization and succinate/succinamide side-chain differences. PMID:28631237 also examines KT2440, but its three *new* structures are from P. taiwanensis VLB120; those must not be imported as target chemistry. Root independently found the cyclic hydroxyAsp-Dab pair in the full text of PMID:31451546 and could not access a molecular figure to count free carboxyls. This supports UNDECIDED pending a focused chemistry/ontology report, rather than asserting either mono- or polycarboxylate class.

## Monocarboxylate structural follow-up, 2026-10-10

The focused OpenScientist structure review counted the actual free carboxyl groups in the KT2440 pyoverdines and refuted the pending GO:0072330 row. The native products are not monocarboxylic acids: G4R/G4R A and related succinate/succinamide variants carry two or three free carboxyl groups after amide and cyclic-hydroxamate formation are accounted for. [source: file:PSEPK/pvdD/pvdD-hypotheses/pyoverdine-structure-and-monocarboxylate-biosynthesis/openscientist.md "The hypothesis's chemical-class reasoning, applied rigorously, lands on refutation."]

This removes the last caveat on the ARBA `monocarboxylic acid biosynthetic process` call. PvdD remains a cytosolic NRPS for pyoverdine/siderophore biosynthesis, but its product chemistry does not fit a one-carboxyl product class and the direct reaction is peptide scaffold assembly, not synthesis of a free monocarboxylic acid.
