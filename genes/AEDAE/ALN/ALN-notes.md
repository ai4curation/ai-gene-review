# Aedes aegypti ALN

## Evidence for the reaction

Female mosquitoes excreted more unlabeled urea after ureide feeding. This supports an inference that the fed ureides contributed to urea production. [PMID:18182492] “Ae. aegypti express all three genes in this pathway, namely, urate oxidase, allantoinase, and allantoicase. The functional relevance of these genes in mosquitoes was shown by feeding allantoin or allantoic acid, which significantly increased unlabeled urea levels in the feces.” The isotope tracer followed uric acid. [PMID:18182492] “More importantly, we found that [(15)N2]-uric acid can be metabolized to [(15)N]-urea and be excreted as nitrogenous waste through an uricolytic pathway.”

Native flea protein provides a separate insect comparison. [PMID:14871617] “The anti-allantoinase serum recognized two proteins in an adult flea soluble protein extract, one migrating at 56 kDa and the other at 53 kDa. The two proteins were separated by gel filtration chromatography and were both associated with allantoinase activity. The difference in size appeared to be due to a difference in glycosylation of the proteins. The 53 kDa protein was further purified to near homogeneity by affinity chromatography and retained allantoinase activity.”

The flea sequence supports metal coordination. [PMID:14871617] “A cDNA encoding full-length allantoinase was cloned from a Ctenocephalides felis hindgut and Malpighian tubule (HMT) cDNA library. The cDNA encoded a 483 amino acid protein that had 43% identity with the bullfrog Rana catesbeiana allantoinase and contained the conserved histidine and aspartic acid residues required for zinc-binding and catalytic activity.”

Metal incorporation varies with growth conditions in the recombinant bacterial study. [PMID:12486048] “Recombinant Escherichia coli allantoinase purified from overproducing cultures amended with 2.5 mM zinc, 1 mM cobalt, or 1 mM nickel ions was found to possess approximately 1.4 Zn, 0.0 Co, 0.0 Ni, and 0.4 Fe; 0.1 Zn, 1.0 Co, 0.0 Ni, and 0.2 Fe; and 0.0 Zn, 0.0 Co, 0.6 Ni, and 0.1 Fe per subunit, respectively, whereas protein obtained from nonamended cultures contains near stoichiometric levels of iron.”

The flea signal-sequence prediction limits transfer of its localization. [PMID:14871617] “Unlike the bullfrog allantoinase, the C. felis allantoinase sequence was predicted to contain a 22 amino acid signal sequence, which targets the protein to the secretory pathway.”

## Electronic annotation provenance

The species record is A9XTM9 (EF676029, AAEL007653). The matching EC2GO line is in ALN-ec2go.txt, retrieved from https://current.geneontology.org/ontology/external2go/ec2go on 2026-12-27. The ARBA00087789 assignment is one source of the combined cyclic-amide row. The independent InterPro2GO mapping is IPR002195. The UniProt zinc cofactor statement for A9XTM9 is predicted solely by ARBA00001947 (ECO:0000256). Native mosquito metal occupancy remains unresolved. [ALN UniProt record](ALN-uniprot.txt)

Run `python genes/AEDAE/ALN/ALN-bioinformatics/tree_placement.py .cache/panther_release/PANTHER19.0.sqlite` from the checkout to reproduce placement.txt. TreeGrafter uses the Anopheles leaf PTN000182381. The family root supports the MF and purine-process assignments. The pinned cytoplasm gain at PTN002462789 lies outside this leaf’s lineage. QuickGO exact-term queries for Q7QF02 on 2026-12-27 returned IBA for GO:0004038, GO:0006145 and GO:0005737, all with PTN000909483. The live and pinned cytoplasm records differ.

PAINT coverage candidate: confirm the Aedes graft for the root allantoinase and purine catabolism gains when reviewing Aedes taxon coverage.

## Literature search

Europe PMC was searched on 2026-12-27 for Aedes aegypti with allantoinase, allantoicase, allantoate or uricolysis. Comparator searches covered insect allantoinase, metal binding by allantoinases and comparative allantoicase biochemistry. PMID:18182492 provides the Aedes pathway evidence.
