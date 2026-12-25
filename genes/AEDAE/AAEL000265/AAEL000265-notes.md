# Aedes aegypti FTS (AAEL000265, Q17PP1)

## Mosquito sequence and search

The [reviewed mosquito sequence](AAEL000265-uniprot.txt) belongs to the FTS subfamily, carries the AKTIP-specific conserved domain cd23814 and lacks the catalytic cysteine of an E2 ubiquitin-conjugating enzyme. The [human AKTIP record](../../human/AKTIP/AKTIP-uniprot.txt) assigns the same domain and subfamily. A global protein alignment (BLOSUM62, gap open 10, extension 0.5) gave 87 identities in 224 paired residues between Q17PP1 and human Q9H8T0. Fly Pendolino (Q7K4V4, also called Cbx) gave 109 identities in 228 paired residues. The second fly family member CG16894 (A1ZBR5) gave 82 in 227. These comparisons support homology and leave the exact relationship to the two fly proteins unresolved.

Aedes aegypti encodes the other predicted FHF subunits, Hook (AAEL005341, Q17AF4) and FHIP (AAEL005291, Q17AI4). I verified the gene names, accessions and species in the reviewed UniProt entries on 25 December 2026. [Hook](https://www.uniprot.org/uniprotkb/Q17AF4/entry) and [FHIP](https://www.uniprot.org/uniprotkb/Q17AI4/entry).

Europe PMC title and abstract searches for `AAEL000265 OR Q17PP1` and for `"Aedes aegypti" AND (AKTIP OR crossbronx OR "fused toes" OR pendolino)` both returned zero hits on 25 December 2026. I checked the primary studies below manually because the Falcon and Perplexity providers were unavailable. The [GOA file](AAEL000265-goa.tsv) has zero source rows. QuickGO returned zero annotations for Q17PP1 and for A0A6I8T364, the alternative UniProt record mapped to the same locus.

## Transport and adaptor activity

- Human FTS binds the C terminus of Hook ([PMID:18799622](https://pubmed.ncbi.nlm.nih.gov/18799622/), “FTS associated with a conserved C-terminal motif in Hook proteins in the yeast two-hybrid system and in tissue culture cells”). The structural study places the FTS loop at the interface with both Hook3 and FHIP1B ([PMID:39747486](https://pubmed.ncbi.nlm.nih.gov/39747486/), “wraps around HOOK3 before docking into at the midzone of FHIP1B”). This supports a contribution to molecular adaptor activity within FHF.
- The fly Rab5 affinity screen recovered all three counterparts ([PMID:25453831](https://pubmed.ncbi.nlm.nih.gov/25453831/), “Hook, and its binding partners AKTIP (Cbx) and FAM160A2 (CG3558)”). This supports the dipteran comparison. The composition of the mosquito complex is inferred.
- Reconstituted human FHF complexes moved with dynein and dynactin ([PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/), “These complexes also move with dynein and its cofactor dynactin in single-molecule in vitro reconstitution assays.”). The motor-driven movement supports GO:0010970, transport along microtubule. The cargo of the mosquito adaptor remains unidentified.

## Telomere maintenance

- Loss of fly Pendolino compromises chromosome-end protection ([PMID:26110638](https://pubmed.ncbi.nlm.nih.gov/26110638/), “mutations in pendolino (peo) cause telomeric fusions”). Human AKTIP depletion likewise causes telomere dysfunction ([PMID:26110528](https://pubmed.ncbi.nlm.nih.gov/26110528/), “RNAi-mediated depletion of AKTIP results in formation of telomere dysfunction foci”). These independent phenotypes support a separate homology inference for telomere maintenance. The evidence leaves the mosquito chromosome-end partners and mechanism unresolved.

## Candidate PAINT request

The [project taxon inventory](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) found no Aedes aegypti PAINT reference leaf. In the PANTHER 19.0 species classifications, the fly donor Q7K4V4 is PTHR24067:SF294 and human Q9H8T0 is PTHR24068:SF211. The mosquito UniProt record gives the broader PTHR24067. Evaluate an FHF-complex gain on the inactive FTS branch once the donor placements and mosquito reference coverage are reconciled. This is a candidate gain, with no evidence that a current PAINT gain would already reach Q17PP1.
