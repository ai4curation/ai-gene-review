# pdhD (MG271, P47513) proteome-context analysis

Script: `proteome_context.py` (run 2026-12-02 against the UniProt REST API,
UniProt release 2026_04, M. genitalium G37 reference proteome UP000000807,
483 entries). Re-run with `python proteome_context.py`; nothing is hard-coded.

## Questions

1. Which lipoyl-dependent 2-oxoacid dehydrogenase or glycine-cleavage components
   does the M. genitalium proteome encode? (Decides which complex an E3 could serve.)
2. Which pyridine nucleotide-disulfide oxidoreductase (PNDR) family members exist,
   i.e. which proteins could conceivably stand in for the E3?
3. What is the gene neighbourhood of pdhD?

## Output (verbatim, tab-separated columns: accession, gene, locus, name, family)

Lipoyl / 2-oxoglutarate / glycine-cleavage proteins:

```
P47512	lplA	MG270	Probable lipoate-protein ligase A	Belongs to the LplA family
P47513	pdhD	MG271	Dihydrolipoyl dehydrogenase	Belongs to the class-I pyridine nucleotide-disulfide oxidoreductase family
P47514	pdhC	MG272	Dihydrolipoyllysine-residue acetyltransferase component of pyruvate dehydrogenase complex	Belongs to the 2-oxoacid dehydrogenase family
P47515	pdhB	MG273	Pyruvate dehydrogenase E1 component subunit beta	
P47516	pdhA	MG274	Pyruvate dehydrogenase E1 component subunit alpha	
```

PNDR family members:

```
P47348	trxB	MG102	Thioredoxin reductase	Belongs to the class-II pyridine nucleotide-disulfide oxidoreductase family
P47513	pdhD	MG271	Dihydrolipoyl dehydrogenase	Belongs to the class-I pyridine nucleotide-disulfide oxidoreductase family
Q49408	nox	MG275	NADH oxidase	Belongs to the class-III pyridine nucleotide-disulfide oxidoreductase family
```

Genes MG268-MG276:

```
P47510		MG268	Uncharacterized protein MG268	
Q49407		MG269	Wheel complex protein MG269	
Q49329		MG269.1	Uncharacterized protein MG269.1	
P47512	lplA	MG270	Probable lipoate-protein ligase A	Belongs to the LplA family
P47513	pdhD	MG271	Dihydrolipoyl dehydrogenase	Belongs to the class-I pyridine nucleotide-disulfide oxidoreductase family
P47514	pdhC	MG272	Dihydrolipoyllysine-residue acetyltransferase component of pyruvate dehydrogenase complex	Belongs to the 2-oxoacid dehydrogenase family
P47515	pdhB	MG273	Pyruvate dehydrogenase E1 component subunit beta	
P47516	pdhA	MG274	Pyruvate dehydrogenase E1 component subunit alpha	
Q49408	nox	MG275	NADH oxidase	Belongs to the class-III pyridine nucleotide-disulfide oxidoreductase family
P47518	apt	MG276	Adenine phosphoribosyltransferase	Belongs to the purine/pyrimidine phosphoribosyltransferase family
```

## Interpretation

- The only lipoyl-dependent multienzyme components encoded are the pyruvate
  dehydrogenase E1alpha (pdhA), E1beta (pdhB) and E2 (pdhC), plus the lipoate-protein
  ligase LplA. No 2-oxoglutarate dehydrogenase (E1o/E2o), branched-chain 2-oxoacid
  dehydrogenase or glycine-cleavage component is annotated in the proteome. PdhD is
  therefore the only E3 in the genome, and the pyruvate dehydrogenase complex is the
  only complex it can serve.
- PdhD is the only class-I PNDR. The other two PNDR members are the class-II
  thioredoxin reductase TrxB and the class-III NADH oxidase Nox.
- pdhD sits in a contiguous lplA-pdhD-pdhC-pdhB-pdhA-nox block (MG270-MG275).

Caveat: absence is read from UniProt text and family annotation. A divergent,
unannotated E1o/E2o would be missed, but the query does return all known PDH
components, so it is able to return positives for this kind of protein.
