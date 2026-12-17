# P. berghei P36 / PBS36 notes

## Working summary

P36 is a reviewed P. berghei 6-cys protein. Its surface localization is uncertain. The
current GOA file has only two UniProtKB-SubCell rows, `GO:0005886` plasma
membrane and `GO:0009986` cell surface.

Ishino et al. 2005 [PMID:16313615] is abstract-only. The abstract establishes
the main liver-stage biology: Pbs36p and Pbs36 are Plasmodium 6-cys-domain
proteins, disrupting the corresponding genes nearly abolished mammalian-host
infectivity, and the mutants traversed hepatocytes continuously instead of
committing to infection. It does not contain P36 surface-localization evidence.

The 2012 Ploemen et al. double-mutant paper [PMID:23227206] is also
abstract-only in this checkout. Its abstract reports that p52/p36-null
sporozoites usually abort soon after hepatocyte invasion, probably because they
lack a parasitophorous vacuole membrane. Because a minority of p52/p36-null
parasites can complete liver-stage development, P36/P52 are not simple entry
factors.

van Dijk et al. 2010 [PMID:20386715] has full text in
`publications/PMID_20386715.md`. It reports p36 transcripts in gametocytes and sporozoites, qualifying the
sporozoite-only interpretation of the earlier study. Transcript detection
alone does not establish gametocyte PBS36 protein production. The study
also reports normal fertilization and mosquito-stage development after p36 disruption.

Manzoni et al. identify a role for *Plasmodium* P36 in receptor usage. The species attribution awaits a full-text excerpt. Direct binding to a receptor remains unverified. [PMID:28506360](https://pmc.ncbi.nlm.nih.gov/articles/PMC5470872/) Co-immunoprecipitation supports a
P36/P52 complex in *P. yoelii* sporozoites [PMID:30547015]. This evidence
does not assign a biochemical activity or establish native surface exposure
for either *P. berghei* protein.

Van Dijk et al. report intracellular arrest in the P52 single mutant. Ploemen et al. report early arrest in the double mutant and propose a vacuolar membrane defect. The review requests the underlying readouts from van Dijk Table 1 and Figure 2 and Ploemen Figure 2. This does not assign membrane formation to either protein. The *P. yoelii* complex was observed by co-immunoprecipitation. That experiment alone does not establish binary stoichiometry or the composition of a native *P. berghei* complex. [Van Dijk et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1189305/) · [Ploemen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3515443/) · [Arredondo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280682/)

On 14 December 2026, a QuickGO accession query returned two annotations each for reviewed P36 and P52 in *P. falciparum* (Q8I1Y5, Q8I1Y4) and *P. yoelii* (Q7RPW4, Q7K5V2). None of the eight was GO:0046718 or GO:0085017. As a same-stage control, CSP (P23093) had three IMP rows for GO:0085017. TRAP (A0A509AST0) had two annotations and neither term. The SPECT and CelTOS accessions A0A509APC6 and A0A509AQS4 returned no rows, so they do not inform this comparison. The decision about *P. berghei* still rests on the direct studies and their differing readouts. [QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8I1Y5,Q8I1Y4,Q7RPW4,Q7K5V2)

## Curation decisions

- PMID:30547015 places P36 and P52 together in some *P. yoelii* sporozoite
  micronemes. This identifies an intracellular pool in that species. Neither
  a *P. berghei* microneme annotation (GO:0020009) nor plasma-membrane
  topology follows from the ortholog observation. The same study detected
  secreted P36 while P52 was retained. The authors describe GPI-anchored P52
  acting as a scaffold as a model. The experiment does not establish anchor
  chemistry or membrane sidedness for either *P. berghei* protein.

- The secretion observation in PMID:30547015 is on *P. yoelii*. It does
  not establish extracellular region (GO:0005576) for native *P. berghei*
  PBS36. The signal peptide alone cannot establish its destination.
- Mark `GO:0005886` plasma membrane over-annotated because Q4Z4D1 has no
  anchor feature, no literature attribution for this topology, and no cleaved
  C-terminal propeptide/GPI-anchor pair like the one UniProt predicts for P52.
- Leave `GO:0009986` cell surface undecided. Q4Z4D1 records an unattributed
  curator inference (ECO:0000305). The experimental attribution on Q4Z4D2
  (ECO:0000269, PMID:16313615) belongs to P52.
- Do not add `GO:0046718` symbiont entry into host cell. P36/P52 mark the
  poorly defined commitment to productive infection rather than simple
  breaching of the hepatocyte plasma membrane.
- Do not add `GO:0085017` entry into host cell by a symbiont-containing vacuole.
  The P36/P52 phenotypes suggest defective productive invasion or PVM formation,
  but the participation of P36 in that membrane-remodeling step is still not
  resolved.
