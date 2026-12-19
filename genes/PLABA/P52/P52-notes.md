# P. berghei P52 / PBS36P notes

## Working summary

P52/PBS36P is a reviewed P. berghei 6-cys protein on the sporozoite surface.
Its GOA rows are the same two UniProtKB-SubCell locations as P36,
`GO:0005886` plasma membrane and `GO:0009986` cell surface.

Ishino et al. 2005 [PMID:16313615] identify Pbs36p and Pbs36 as the two
Plasmodium 6-cys proteins needed for productive hepatocyte infection. The
cached record is abstract-only, so the full localization and GPI-anchor
passages curated by UniProt are not available here.

The P36p single-mutant PNAS paper [PMID:16103357] is also abstract-only in
the local cache. Its abstract says P36p-deficient sporozoites can still infect
and traverse hepatocytes but abort during development within the hepatocyte.
This conflicts with Ishino et al. 2005 [PMID:16313615], whose abstract says
p36p-null and p36-null sporozoites cannot commit to infection and continue to
traverse hepatocytes.

Ploemen et al. 2012 [PMID:23227206] extends that picture for p52/p36 double
mutants: most abort soon after invasion, while a minority develop without an
apparent parasitophorous vacuole membrane.

van Dijk et al. 2010 [PMID:20386715] has full text in
`publications/PMID_20386715.md`; it records that p36p transcription is
sporozoite-exclusive, unlike p36.

Manzoni et al. identify a role for *Plasmodium* P36 in receptor usage. The species attribution awaits a full-text excerpt. Direct binding to a receptor remains unverified. [PMID:28506360](https://pmc.ncbi.nlm.nih.gov/articles/PMC5470872/) Co-immunoprecipitation supports a
P36/P52 complex in *P. yoelii* sporozoites [PMID:30547015]. This evidence
does not assign a biochemical activity or establish native surface exposure
for either *P. berghei* protein.

Van Dijk et al. report intracellular arrest in the P52 single mutant. Ploemen et al. report early arrest in the double mutant and propose a vacuolar membrane defect. The review requests the underlying readouts from van Dijk Table 1 and Figure 2 and Ploemen Figure 2. This does not assign membrane formation to either protein. The *P. yoelii* complex was observed by co-immunoprecipitation. That experiment alone does not establish binary stoichiometry or the composition of a native *P. berghei* complex. [Van Dijk et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1189305/) · [Ploemen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3515443/) · [Arredondo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280682/)

On 14 December 2026, a QuickGO accession query returned two annotations each for reviewed P36 and P52 in *P. falciparum* (Q8I1Y5, Q8I1Y4) and *P. yoelii* (Q7RPW4, Q7K5V2). None of the eight was GO:0046718 or GO:0085017. As a same-stage control, CSP (P23093) had three IMP rows for GO:0085017. TRAP (A0A509AST0) had two annotations and neither term. The SPECT and CelTOS accessions A0A509APC6 and A0A509AQS4 returned no rows, so they do not inform this comparison. The decision about *P. berghei* still rests on the direct studies and their differing readouts. [QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8I1Y5,Q8I1Y4,Q7RPW4,Q7K5V2)

UniProt cites PMID:17604034 in the P52 function comment. The paper examines
protective immunity and does not determine P52 surface topology.

## Curation decisions

- PMID:30547015 places P36 and P52 together in some *P. yoelii* sporozoite
  micronemes. This identifies an intracellular pool in that species. Neither
  a *P. berghei* microneme annotation (GO:0020009) nor plasma-membrane
  topology follows from the ortholog observation. The same study detected
  secreted P36 while P52 was retained. The authors describe GPI-anchored P52
  acting as a scaffold as a model. The experiment does not establish anchor
  chemistry or membrane sidedness for either *P. berghei* protein.

- Accept the two existing IEA SubCell rows on the curated Swiss-Prot
  sporozoite-surface and GPI-anchor statements.
- Add `GO:0009897` external side of plasma membrane by IC. P52 has a signal
  peptide plus a predicted GPI-anchor amidated serine, and the mature protein
  is curated as a sporozoite surface/cell-membrane protein. The IC inference
  locates the protein. The infection phenotype does not locate its activity
  at the sporozoite surface, so the core function has no assigned location.
- Do not add `GO:0046718` symbiont entry into host cell. The P36p single
  mutant can still infect and traverse hepatocytes; the molecular activity is
  more specific to productive liver-stage development than to host-cell entry
  itself.
- Do not add `GO:0085017` entry into host cell by a symbiont-containing vacuole.
  The P36/P52 phenotypes suggest defective productive invasion or PVM formation,
  but the participation of P52 in that membrane-remodeling step is still not
  resolved.
