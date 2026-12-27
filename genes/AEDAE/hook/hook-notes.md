# Aedes aegypti Hook (AAEL005341, Q17AF4)

The reviewed [mosquito entry](hook-uniprot.txt) assigns Hook to PTHR18947:SF39. Its endosomal location, linker function and microtubule association are inferred from fly Hook (Q24185). Aedes aegypti has reviewed FTS/AKTIP (AAEL000265, Q17PP1) and FHIP (AAEL005291, Q17AI4) family members. I checked the two [FTS](https://www.uniprot.org/uniprotkb/Q17PP1/entry) and [FHIP](https://www.uniprot.org/uniprotkb/Q17AI4/entry) records when assessing whether the mosquito encodes the other FHF subunits.

On 25 December 2026, Europe PMC title/abstract searches for `AAEL005341 OR Q17AF4` and for `"Aedes aegypti" AND "Hook protein" AND endosome` each returned zero records. These searches identified no mosquito Hook assay. I reviewed the following ortholog studies manually after Falcon and its Perplexity fallback were unavailable.

## Primary evidence for transfer

- Fly Hook localizes to endocytic vesicles. [PMID:8682859](https://pubmed.ncbi.nlm.nih.gov/8682859/), “localizes to vesicular structures that are part of the endocytic compartment”.
- Fly hook-null cells fail to accumulate both classes of ligand in multivesicular bodies. [PMID:9927460](https://pubmed.ncbi.nlm.nih.gov/9927460/), “neither transmembrane ligands nor soluble ligands accumulate in MVBs”.
- The Boss reporter still entered fly mutant cells. [PMID:10198042](https://pubmed.ncbi.nlm.nih.gov/10198042/), “In both wild-type and hook mutant eye disks, HRP-Boss was internalized into R7 cells.”.
- Fly Hook tethers endosomes to microtubules. [PMID:24356450](https://pubmed.ncbi.nlm.nih.gov/24356450/), “Hook anchors endosomes to microtubules”.
- A spin-down assay detected fly Hook bound to microtubules. [PMID:11238449](https://pubmed.ncbi.nlm.nih.gov/11238449/), “dHK from Drosophila cytosol bound exogenous bovine microtubules”.
- The fragment sufficient for direct binding was from human Hook3. [PMID:11238449](https://pubmed.ncbi.nlm.nih.gov/11238449/), “An NH2-terminal domain of 164 aa from hHK3 was sufficient to bind directly to microtubules”.
- Worm ZYG-12 occurs at centrosomes. [PMID:14697201](https://pubmed.ncbi.nlm.nih.gov/14697201/), “localizes to both the nuclear envelope (via SUN-1) and centrosomes”.
- Worm ZYG-12 bound the dynein light intermediate chain. [PMID:14697201](https://pubmed.ncbi.nlm.nih.gov/14697201/), “ZYG-12 is able to bind the dynein subunit DLI-1 in a two-hybrid assay”.
- Human Hook3 contacts LIC1 through its Hook domain. [PMID:27482052](https://pubmed.ncbi.nlm.nih.gov/27482052/), “the conserved Hook domain interacts directly with the dynein light intermediate chain 1 (LIC1)”.
- Purified human FTS complexes contained Hook proteins and FHIP. [PMID:18799622](https://pubmed.ncbi.nlm.nih.gov/18799622/), “(Hook1, Hook2, and Hook3), and a previously uncharacterized 107-kDa protein, FTS and Hook Interacting Protein (FHIP)”.
- A fly Rab5 affinity screen recovered the three insect FHF counterparts. [PMID:25453831](https://pubmed.ncbi.nlm.nih.gov/25453831/), “Hook, and its binding partners AKTIP (Cbx) and FAM160A2 (CG3558)”.
- Reconstituted human dynein/dynactin/FHF complexes moved along microtubules. [PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/), “no other proteins are required for their formation or movement on microtubules”.
- Excess human Hook3 disrupted the microtubule network in cultured cells. [PMID:11238449](https://pubmed.ncbi.nlm.nih.gov/11238449/), “hHK3 overexpression also disrupted the microtubule network”.
- The mouse Hook1 mutant has a microtubule phenotype in spermatids. [PMID:16540102](https://pubmed.ncbi.nlm.nih.gov/16540102/), “The microtubule network of round spermatids of azh/azh mice also became disorganized.”.

I infer an endosomal transport role for mosquito Hook. The fly uptake result places the defect after cargo enters the cell. The vertebrate microtubule-array phenotypes give weak support for transferring an array-organizing role to a mosquito. Its endogenous cargo remains unidentified.

## Electronic mappings

The PANTHER 19.0 tree database identifies **Anopheles gambiae Q7PWT9** as AN290/PTN001450674 and fly Q24185 as AN289/PTN000436779 in the same subfamily. Q17AF4 has no reference leaf in that database. All seven TreeGrafter terms on the mosquito record come from this single [2026-08-28 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) line.

```text
PTHR18947:AN290	PTHR18947:SF39  GO:0005737;GO:0005813;GO:0005815;GO:0008017;GO:0030705;GO:0031122;GO:0051959;  PC00150;	PTN001450674
```

The [ARBA00026971 record](https://rest.uniprot.org/arba/ARBA00026971.json), modified 18 July 2026, gives the following annotation object. It verifies the rule conclusion reported together with TreeGrafter on the GOA cytoplasm row. The GOA row does not identify which ARBA condition set matched the submitted sequence.

```json
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

The [UniProt subcellular-location mappings](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go) for the two GO_REF:0000044 rows are reproduced below. The three InterPro2GO mappings are quoted verbatim in the review against the [repository snapshot](../../../rules/arba/_interpro2go.txt).

```text
UniProtKB-SubCell:SL-0090 Cytoskeleton > GO:cytoskeleton ; GO:0005856
UniProtKB-SubCell:SL-0101 Endosome > GO:endosome ; GO:0005768
```

The [GOA export](hook-goa.tsv) contains 14 rows. The two endosome ISS records from Q24185, dated 28 August 2009 and 16 January 2016, remain separately represented. The new FHF complex membership has independent support from the human purification and the fly affinity screen above.

## Candidate PAINT request

When Aedes becomes eligible for a reference leaf, assess placement alongside the dipteran Hook sequences for microtubule binding and cytoskeleton-dependent intracellular transport. Both gains at PTN000436622 include fly Hook (FB:FBgn0001202) as an experimental seed. The same node also has a gain for cytoplasmic microtubule organization based on vertebrate donors, which warrants separate scrutiny. Current TreeGrafter IEA transfers through the Anopheles leaf do not establish an Aedes IBA. The three source records are from the [dated PAINT IBD GAF](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf).

```text
PANTHER	PTN000436622	PTN000436622		GO:0008017	GO_REF:0000033	IBD	UniProtKB:Q86VS8|FB:FBgn0001202|MGI:MGI:1915589|MGI:MGI:1925177|MGI:MGI:1925213	F			protein	taxon:2759	20240730	GO_Central
PANTHER	PTN000436622	PTN000436622		GO:0030705	GO_REF:0000033	IBD	FB:FBgn0001202	P			protein	taxon:2759	20170228	GO_Central
PANTHER	PTN000436622	PTN000436622		GO:0031122	GO_REF:0000033	IBD	UniProtKB:Q86VS8|MGI:MGI:1925213	P			protein	taxon:2759	20170228	GO_Central
```
