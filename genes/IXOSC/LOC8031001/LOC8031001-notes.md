# Midasin in Ixodes scapularis

## Tick record and scope

A0ACM8F9X5 is the 4,917-residue translation of LOC8031001 (RefSeq XP_040078310.2). The UniProt feature table predicts six AAA+ domains. [source: file:genes/IXOSC/LOC8031001/LOC8031001-uniprot.txt "DR   SMART; SM00382; AAA; 6."] The tick protein shares the midasin signature IPR012099 and the dynein-related AAA signature IPR011704 with yeast Rea1 and human MDN1. The three proteins match PTHR48103:SF2 in the [module's UniProt snapshot](../../../modules/ixodes_pebow_release-source-analysis/subunits.tsv). On 2026-12-31 the UniProtKB query `organism_id:6945 AND xref:interpro-IPR012099` returned this single record.

The target's GOA snapshot has eight electronic annotations. The PIRNR function comment covers maturation and export. Both UniProt subnuclear locations are ARBA predictions. Their controlled-vocabulary mappings do not independently establish localization. The evidence for early nucleolar and later nucleoplasmic recruitment comes from ortholog studies. A Europe PMC title/abstract search on 2026-12-31 for either species name (“Ixodes scapularis” or “blacklegged tick”) together with any of “midasin”, “Rea1”, “MDN1”, “LOC8031001” or “A0ACM8F9X5” returned zero records.

## What the experiments measured

Budding yeast Rea1 can use ATP to change the protein composition of a precursor that contains rRNA. Bassler et al. reconstituted the reaction with purified Rea1 and a nucleolar particle isolated from Rea1-depleted yeast. [source: PMID:20542003 "Strikingly, when this pre-60S particle was incubated with purified Rea1, an ATP-dependent release of Ytm1, Erb1, and, to a lesser extent, Nop7 from the pre-60S particle was observed (Figures 5C and 5D)."] The smaller Nop7 response is relevant to an open question in the [tick PeBoW release module](../../../modules/ixodes_pebow_release.yaml). It leaves open how much tick PES1 remains on the precursor.

Sosnowski et al. directly measured phosphate release by wild-type budding yeast Rea1 and deletion variants. [source: PMID:30460895 "The ATPase rates were 1.1 ± 0.13, 0.5 ± 0.1, and 16.1 ± 2.0 mol Phosphate/mol Rea1/s for Rea1, Rea1_ΔAAA6L-Hα, and Rea1_ΔAAA2L-H2α, respectively."] ATP binding supports catalysis. The six predicted tick domains do not establish six separately active ATPase sites.

The export assay tracked where a tagged large-subunit reporter accumulated in yeast mutants. [source: PMID:15528184 "Using an in vivo 60 S subunit export assay, a strong accumulation of the large subunit reporter Rpl25-GFP (green fluorescent protein) in the nucleus and at the nuclear periphery was seen in rea1 mutants at restrictive conditions."] Midasin helps make the particle competent for export by remodeling it. The assay does not establish that midasin carries a precursor through the nuclear pore.

Mammalian work independently supports substrate recognition and transient association with pre-60S particles. [source: PMID:26601951 "Here we present the crystal structure of the UBL domain of the WDR12 homologue from S. cerevisiae at 1.7 Å resolution and demonstrate that human midasin binds to WDR12 as well as Nle1 through their respective UBL domains."] [source: PMID:27814492 "We demonstrate that modification of PELP1 promotes the recruitment of MDN1 to pre-60S particles, while deSUMOylation is needed to release both MDN1 and PELP1 from pre-ribosomes."]

## TreeGrafter and comparator checks

The PANTHER 19.0 reference tree places PTN009229015 at a deuterostome speciation node with 20 leaves. A0ACM8F9X5 is absent from that reference tree. The TreeGrafter WITH/FROM identifies a model placement for the tick query and does not demonstrate descent of a tick from that reference node. Both fungus and mammal have experimental evidence for the family's role, and the tick sequence has the diagnostic family and domain architecture. The ISS proposal uses these observations. To reproduce the node and accession lookup from the repository root:

```sh
uv run python genes/IXOSC/LOC8031001/LOC8031001-bioinformatics/tree_context.py |
  diff - genes/IXOSC/LOC8031001/LOC8031001-bioinformatics/tree_context.tsv
```

QuickGO exact-term queries (2026-12-31, `goId=GO:0110136&goUsage=exact`) returned three rows for yeast Rea1 Q12019 (IDA and IMP from PMID:20542003, IMP from PMID:24240281). Human MDN1 Q9NU22, fission yeast O94248 and fly A8DYB0 returned zero exact rows. The proposed process is supported by the experimental removal of factors from a protein–RNA particle. Comparable genes need not all carry the exact GO term. [QuickGO exact-term annotations](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO%3A0110136&goUsage=exact&geneProductId=Q12019)

GO:0110136 includes loss of components from an existing protein–RNA complex. Its is_a/part_of ancestors in QuickGO exclude both imported process terms, GO:0000027 and GO:0000055. The GO-CAM index on main contained no row for A0ACM8F9X5, Q12019 or Q9NU22. The tick module's factor_release step independently names this process. No individual RNA–protein contact or tick-specific release order was inferred from the GO term. [GO:0110136](https://www.ebi.ac.uk/QuickGO/term/GO:0110136)

The yeast reconstitution measured release from a particle containing rRNA. It did not identify an individual factor displaced directly from RNA. The suggested question therefore asks whether midasin meets the definition of GO:7770106.

On 2026-12-31, QuickGO returned GO:7770106 with the exact label “ATP-dependent protein-RNA complex displacement activity” and listed it as an active molecular-function term. QuickGO records its addition on 2026-08-17, after the 2026-07-26 GO release used by the validator. The term is consequently absent from that snapshot and also has no entry in `cache/go/terms.csv`. [QuickGO term and history](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A7770106/history)
