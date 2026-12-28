# Aedes aegypti NAD(P)HX dehydratase (AAEL000673, Q17NP0)

## Reaction and organism evidence

The predicted mosquito enzyme restores NADH and NADPH from their S-hydrates. The epimerase supplies that substrate from the R form. PMID:21994945, “We report the molecular identification of the eukaryotic dehydratase that repairs these nucleotides and show that this enzyme (Carkd in mammals, YKL151C in yeast) catalyzes the dehydration of the S form of NADHX and NADPHX, at the expense of ATP, which is converted to ADP.” The donor matters for this family. PMID:21994945, “Surprisingly, the Escherichia coli homolog, YjeF, a bidomain protein, catalyzes a similar reaction, but using ADP instead of ATP.” [Primary comparative enzymology](https://pubmed.ncbi.nlm.nih.gov/21994945/)

Hydration deprives the cell of usable reduced cofactors and can inhibit other enzymes. PMID:24611804, “Hydration of NAD(P)H to NAD(P)HX, which inhibits several dehydrogenases, is corrected by an ATP-dependent dehydratase and an epimerase recently identified as the products of the vertebrate Carkd (carbohydrate kinase domain) and Aibp (apolipoprotein AI-binding protein) genes respectively.” [Mammalian repair study](https://pubmed.ncbi.nlm.nih.gov/24611804/)

Human cells provide an independent test of the physiological process. PMID:30576410, “Subject fibroblasts showed highly elevated concentrations of the damaged cofactors S-NADHX, R-NADHX and cyclic NADHX. NADHX accumulation was abrogated by lentiviral transduction of subject cells with wild-type NAXD.” The Aedes process assignment is inferred by homology. [Patient fibroblast study](https://pubmed.ncbi.nlm.nih.gov/30576410/)

On 26 December 2026, Europe PMC returned ten records for the all-fields query `"AAEL000673" OR "Q17NP0"` and zero for the same identifiers restricted to titles and abstracts. The returned titles included proteome and transcriptome surveys. A title/abstract search for *Aedes aegypti* together with NAXD, NNRD, NADHX, NADPHX or “hydrate dehydratase” also returned zero. These searches identified no direct measurement of AAEL000673 substrate or nucleotide-donor specificity.

## Binding and localization

UniProt assigns Mg²⁺ as the cofactor and predicts ATP contacts at residues 230–234 and 251–260 and (6S)-NADPHX contacts at 146, 199–205 and 261. HAMAP infers these features for Q17NP0. The ATP-dependent dehydratase annotation captures their catalytic context. The binding predictions alone add no evidence for a separate binding function.

The predicted Aedes YjeF domain starts at residue 46. The preceding segment raises a targeting question, but its length alone does not establish import or cleavage. Mammalian isoforms provide a comparison. PMID:24611804, “The Carkd gene encodes proteins with a predicted mitochondrial propeptide (mCARKD), a signal peptide (spCARKD) or neither of them (cCARKD). Confocal microscopy analysis of transfected CHO (Chinese-hamster ovary) cells indicated that cCARKD remains in the cytosol, whereas mCARKD and spCARKD are targeted to the mitochondria and the endoplasmic reticulum respectively.” [Mammalian localization study](https://pubmed.ncbi.nlm.nih.gov/24611804/)

## PANTHER and PAINT coverage

The PANTHER 19.0 reference tree has no Q17NP0 leaf. The TreeGrafter assignment resolves to AN69 (PTN008540254), the *Anopheles gambiae* SF0 leaf A0A1S4H960. UniProt assigns Q17NP0 to PTHR12592:SF0. The dated mapping excerpt pairs AN69 with the same subfamily. The graft's two terms are recorded together in `PAINT_Annotations/PAINT_Annotatations_TOTAL.txt`. [TreeGrafter release 19.0](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

**Candidate PAINT request.** Confirm placement of Q17NP0 when Aedes enters the reference set. Assess the ATP-dependent activity from eukaryotic gain PTN000287549 and metabolite repair from family-root gain PTN000287547 separately. The Anopheles IBA rows cite those respective gains. [PTHR12592 family review](../../../interpro/panther/PTHR12592/PTHR12592-review.yaml) · [VectorBase coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

## Electronic mappings

GO maps the EC number and both reactions to GO:0047453. [EC mappings](https://current.geneontology.org/ontology/external2go/ec2go) · [Rhea mappings](https://current.geneontology.org/ontology/external2go/rhea2go)

The [source excerpts](AAEL000673-source-mappings.txt) retain the original mapping lines, release information, retrieval dates and URLs.

The deposited and live versions of UniRule UR000375786 assign GO:0046496, an obsolete grouping term. The local GO snapshot contains GO:0110051 (metabolite repair). On 26 December 2026, QuickGO returned the active term GO:7770130 (NAD(P)HX repair), which names the pathway described by the rule. The current term is the proposed correction to the rule. The local replacement uses its available parent. The obsoletion is tracked in `issues/go-annotation/6537`. [UniRule](https://www.uniprot.org/unirule/UR000375786) · [Current GO term](https://www.ebi.ac.uk/QuickGO/term/GO:7770130)
