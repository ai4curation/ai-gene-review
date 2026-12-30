# RPE1 notes (ribulose-phosphate 3-epimerase, YJL121C, POS18)

- Activity: [source: file:yeast/RPE1/RPE1-uniprot.txt "Reaction=D-ribulose 5-phosphate = D-xylulose 5-phosphate;"]; extracts [source: PMID:8929392 "Rpe1p has an unexpected high specific activity of 2148 mU x (mg protein)-1 in crude extracts."]
- Null: [source: PMID:8929392 "Deletion mutants of RPE1 show no enzyme activity and are unable to grow on D-xylulose."]
- Oxidative stress: pos18 = rpe1 [source: PMID:8879247 "No detectable ribulose 5-phosphate epimerase activity was found in the pos18 mutant, suggesting that the corresponding structural gene is affected in this mutant."]; PPP mutants H2O2-sensitive (same paper).
- Metal: [source: file:yeast/RPE1/RPE1-uniprot.txt "Note=Binds 1 divalent metal cation per subunit. Active with Co(2+),"] (by similarity to human); zinc ion binding RCA from zinc-proteome bioinformatics [PMID:30358795] -> non-core; in vivo metal identity unresolved.
- Cytosol TAS from 13C flux study [source: PMID:11298766 "unravelling of the network of active central pathways in cytosol and mitochondria"].
- Generic 'carbohydrate metabolic process': IBA kept non-core (deep PANTHER node includes other phosphosugar epimerases, e.g. P32719); IEA MODIFY -> GO:0009052. 'racemase and epimerase activity, acting on carbohydrates' IEA MODIFY -> GO:0004750.
- Core: GO:0004750, GO:0009052, cytosol.
