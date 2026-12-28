# NSNH manual notes

## Literature

- `PMID:10409664` is the primary L. major NSNH enzymology and structure paper.
  The local cache is abstract-only. It reports cloning, overexpression in E.
  coli, purification to >95% homogeneity, nonspecific nucleoside hydrolase
  activity, preferred inosine and uridine substrates, weaker activity on
  adenosine, guanosine and cytidine, a 2.5-A crystal structure with a
  calcium-bound active site, and nanomolar inhibition by iminoribitol
  transition-state analogs.

## GO term decisions

- `GO:0047724` inosine nucleosidase activity, `GO:0045437` uridine nucleosidase
  activity and `GO:0008477` purine nucleosidase activity are accepted as core
  activities. Inosine is the best natural substrate, uridine is also favored,
  and the enzyme retains weaker but real activity against the other assayed
  purine nucleosides.
- `GO:0005509` calcium ion binding is accepted because the crystal structure
  found Ca(2+) in the active site.
- `GO:0006218` uridine catabolic process is proposed because NSNH hydrolyses
  uridine to uracil and D-ribose, with uridine the second-best natural substrate
  in the published kinetic comparison.
- `GO:0016799`, hydrolase activity hydrolyzing N-glycosyl compounds, is true
  but too general beside the accepted nucleosidase descendants.
- `GO:0043101`, obsolete purine-containing compound salvage, is modified to
  `GO:0006152` purine nucleoside catabolic process. QuickGO marks GO:0043101
  obsolete and does not return a live replacement or consider target; QuickGO
  also marks `GO:0006166` purine ribonucleoside salvage obsolete. The live
  purine nucleotide/ribonucleotide salvage terms describe later nucleotide
  production rather than NSNH's direct reaction, so the direct inosine hydrolysis
  step is best captured as catabolism to hypoxanthine and ribose.

## PANTHER and PAINT

UniProt places P83851 in `PTHR12304:SF4`, the uridine nucleosidase subfamily of
the inosine-uridine-preferring nucleoside hydrolase family. The local PANTHER
19.0 tree does not contain P83851, so `just phylo LEIMA NSNH` cannot inspect
where it would sit. The unreviewed UniProt L. major record Q4QDN1 has the same
subfamily and the same VEuPathDB locus (`LMJF_18_1580`) and is a PAINT seed for
`GO:0008477` and `GO:0045437` at PTN000266727. A PAINT question is recorded to
ask whether these IBAs should also reach the reviewed P83851 record.

## 2026-12-26 — reassessment of substrate specificity

The following entry revisits the earlier GO:0008477 decision using substrate-specific turnover and compares the deposited structure with the reviewed sequence. The earlier PANTHER entry documents the v19 search.

## Substrate preference

The assay used recombinant L. major protein. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “The full-length cDNA for nucleoside hydrolase from Leishmania major was cloned and sequence analysis revealed that the L. major nucleoside hydrolase shares 78% sequence identity with the nonspecific nucleoside hydrolase from Crithidia fasciculata. The L. major enzyme was overexpressed in Escherichia coli and purified to over 95% homogeneity.”

The turnover ranking supports distinct inosine and uridine activities. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “Relative values of k(cat) for the L. major enzyme with inosine, adenosine, guanosine, uridine, and cytidine as substrates are 100, 0.5, 0.5, 27 and 0.3; while those for the enzyme from C. fasciculata are 100, 15, 14, 510, and 36 for the same substrates.” These are relative turnover numbers. They do not quantify the flow of either substrate in a parasite cell. The experiment on the broad purine activity resolves inosine as the favored purine. The GO:0008477 row therefore points to GO:0047724. The separate inosine and uridine rows retain their imported evidence.

The reviewed UniProt record assigns hypoxanthine and D-ribose as the products of inosine hydrolysis, and uracil and D-ribose as the products of uridine hydrolysis. The EC2GO, Rhea2GO and InterPro2GO records are cited on the corresponding rows. The obsolete purine salvage term is referred for refinement to the hydrolysis step. The paper supplies the salvage context. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “Nucleoside hydrolase is a central enzyme in the purine salvage pathway and represents a prime target for the development of anti-parasitic drugs.”

## Crystal construct and numbering

The authors identify four protein residues that coordinate calcium. [Shi et al., PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “The crystal structure of the L. major nucleoside hydrolase revealed a bound Ca(2+) ion in the active site with five oxygen ligands from Asp-10, Asp-15 (bidentate), Thr-126 (carbonyl), and Asp-241.” In [1EZR](https://www.rcsb.org/structure/1EZR), assembly 1 is a tetramer, and chains A–D each have a calcium ion at author position 401. The _struct_conn records name the Thr126 backbone oxygen and the Asp side-chain oxygens. Chain D includes a second contact to Asp241. [Source records](NSNH-source-evidence.yaml)

SIFTS maps each protein chain to positions 1–314 of P83851. The crystallized sequence has Leu196 and Ala276 where the reviewed sequence has Gln196 and Val276. All four calcium ligands are identical and have the same numbers. The structure establishes metal coordination. It does not establish a cellular compartment. [PDBe sequence mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/1ezr)

## PAINT identifier check

The PANTHER v20 leaf PTN000266843 names Q4QDN1 at LMJF_18_1580. Q4QDN1 and P83851 both cross-reference LmjF.18.1580 and both belong to PTHR12304:SF4. Their aligned sequences are 313/314 identical (Ala276 in Q4QDN1, Val276 in P83851). The family PAINT file lists Q4QDN1 among the seeds at PTN000266727 for GO:0008477 and GO:0045437. The reviewed accession has direct experimental rows for both terms and no imported IBA. The remaining PAINT question concerns accession reconciliation. [Family PAINT records](../../../interpro/panther/PTHR12304/PTHR12304-paint.tsv)

The eight deposited GOA rows match live QuickGO by term, evidence, qualifier, reference and supporting entities. The proposed uridine-catabolism row is additional.

Shi and colleagues give the biological context for salvage and report the biochemical inhibition result. [PMID:10409664](https://pubmed.ncbi.nlm.nih.gov/10409664/) “Protozoan parasites lack the pathway of the de novo synthesis of purines and depend on host-derived nucleosides and nucleotides to salvage purines for DNA and RNA synthesis.” “Iminoribitol analogues of the transition state are nanomolar inhibitors.”

## PAINT seed and catalytic efficiency

The accession check above describes the deposited annotations. The revised question is whether Q4QDN1’s experimental GO:0008477 annotation should itself move to GO:0047724. QuickGO lists the latter as an immediate `is_a` child. The Q4QDN1 and P83851 IDA rows cite the same experiment. The uridine result still supports the separate GO:0045437 seed. The two process gains at PTN000266727 have Arabidopsis or yeast seeds and provide independent family-level comparisons. [QuickGO term](https://www.ebi.ac.uk/QuickGO/term/GO:0008477) · [PAINT gains](../../../interpro/panther/PTHR12304/PTHR12304-paint.tsv)

The abstract reports relative turnover. Table III of Shi et al. gives the specificity constants for the recombinant *L. major* enzyme. In the kcat/Km column (M⁻¹ s⁻¹), the values are 270,000 for inosine, 130,000 for uridine, 4,200 for guanosine, 3,100 for adenosine and 850 for cytidine. These measurements establish preference within an enzyme that hydrolyses all five substrates. They leave its share of cellular adenosine and guanosine turnover open. [Shi et al., PMID:10409664, Table III](https://doi.org/10.1074/jbc.274.30.21114)

## Purine substrate range, 2026-12-26

The purine nucleosidase IDA records measurable adenosine and guanosine hydrolysis in addition to the independently annotated inosine activity. The lower turnover supports keeping that substrate range as secondary. “Relative values of k(cat) for the L. major enzyme with inosine, adenosine, guanosine, uridine, and cytidine as substrates are 100, 0.5, 0.5, 27 and 0.3; while those for the enzyme from C. fasciculata are 100, 15, 14, 510, and 36 for the same substrates.” Table III gives the same purine preference by catalytic efficiency. The Q4QDN1 question therefore concerns retaining the measured range alongside the preferred substrate. [Shi et al., PMID:10409664, abstract and Table III](https://doi.org/10.1074/jbc.274.30.21114)
