# Orotate phosphoribosyltransferase in P. vivax Sal-1

The Sal-1 record A5K9N0 maps PVX_080605 to RefSeq XP_001613829.1, the OPRT signatures IPR023031 and IPR004467, and UniPathway UER00119. The step puts a ribose phosphate on orotate to form OMP. A distinct decarboxylase forms UMP.

The genome sequencing reference gives species provenance. PMID:18843361 — “We sequenced the genome of P. vivax to shed light on its distinctive biological features, and as a means to drive development of new drugs and vaccines.”

## Biochemical evidence

The primary kinetic study measured the P. falciparum ortholog. PMID:15003844 — “The steady state kinetics of initial velocity and product inhibition studies indicate that the enzyme pfOPRT follows a random sequential kinetic mechanism.” The follow-up compared the recombinant enzymes with the native P. falciparum complex. PMID:15683248 — “Both recombinant PfOPRT and PfOMPDC monofunctional enzymes were kinetically different from the native multienzyme complex purified from P. falciparum.” These results support the transferase assignment. They do not establish a complex or a subcellular location for PVX_080605. Searches for the Sal-1 locus, PvOPRT and P. vivax orotate phosphoribosyltransferase did not identify direct assays of this protein.

## TreeGrafter and process scope

PTN001060237 is the PfOPRT leaf Q8I3Y0, two steps below root PTN002928258. The PfOPRT phylogeny records the leaf and the five root assertions. GO:0046132 derives from a yeast-seeded root call. OMP already carries phosphate, so the ribonucleoside wording does not describe the product. The UPA00070 row independently supports de novo UMP biosynthesis. The location transfer ends at cytoplasm.

PTHR46683 judges the GO:0006207 assertion at PTN002928258 sound as a pathway annotation. SGD uses GO:0006207 for the URA5 mutant phenotype, and the PLAF7 OPRT review accepts the same root assertion. PMID:4550660 — “Yeast mutants deficient in orotidine-5'-phosphate (OMP) pyrophosphorylase activity have been obtained.” PMID:2182197 — “Orotate phosphoribosyl transferase (OP-RTase) catalyses the transformation of orotate to OMP in the pyrimidine pathway. In the yeast Saccharomyces cerevisiae, the URA5 gene is known to encode this enzyme activity.”

The 2026-12-16 QuickGO release places GO:0044205 under GO:0006221. Neither GO:0006207 nor GO:0044205 entails the other through `is_a` or `part_of`. OPRT consumes orotate at step five and inherits a reviewed pathway assignment from its ortholog. At step six, OMP decarboxylase converts OMP to UMP. Its Sal-1 GO:0006207 row comes from two InterPro signatures for that reaction, and its product supports the correction to GO:0044205. Both genes carry a separate UniPathway annotation for de novo UMP synthesis. [GO:0044205 ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0044205/ancestors?relations=is_a%2Cpart_of) · [GO:0006207 ancestry](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006207/ancestors?relations=is_a%2Cpart_of).

The Perplexity deep-research provider was unavailable. The tracked papers, target record, mappings and release-specific family files were checked directly.

## Pathway step 5

Rhea 10380 gives the reversible reaction equation. In de novo synthesis, orotate and phosphoribosyl diphosphate yield OMP and diphosphate. The Sal-1 entry matches the module’s OPRT family selector (IPR023031) and carries the UniPathway step UER00119. [Rhea 10380](https://www.rhea-db.org/rhea/10380) · [Sal-1 protein record](https://www.uniprot.org/uniprotkb/A5K9N0/entry).
