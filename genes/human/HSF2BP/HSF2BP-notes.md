# HSF2BP / MEILB2 (human, UniProtKB:O75031) review notes

## What the protein is

HSF2BP (also MEILB2) is a germline-expressed protein with an N-terminal coiled-coil region and a
C-terminal armadillo-repeat (ARM) domain. It was cloned as a yeast two-hybrid partner of heat
shock factor 2 and is now known as a BRCA2-binding protein needed for meiotic recombination.

- Original report: a testis-expressed HSF2 interactor, with a speculative role
  [source: PMID:9651507 "associates with HSF2 in vitro and in vivo and is specifically expressed in testis."]
  [source: PMID:9651507 "HSF2BP may therefore be involved in modulating HSF2 activation in testis."].
  Nothing since has shown a role in HSF2-dependent transcription.
- BRCA2 binding, through the ARM domain, to a short region of BRCA2 between the BRC repeats and
  the DNA-binding domain
  [source: PMID:31242413 "The BRCA2-HSF2BP interaction is highly evolutionarily conserved and maps to armadillo repeats in HSF2BP and a 68-amino acid region between the BRC repeats and the DNA binding domain of human BRCA2"]
  [source: PMID:30760716 "MEILB2 directly binds to BRCA2 and regulates its association to meiotic DSBs."].
- Structures: two ARM dimers are held together by two BRCA2 peptides
  [source: PMID:34373645 "The crystal structure of the MEILB2-BRCA2 complex reveals how two MEILB2 homodimers sandwich two chains of BRCA2 to afford a 4:2 architecture."];
  with longer constructs BRCA2 drives ring-shaped oligomers
  [source: PMID:37889963 "upon binding to BRCA2, HSF2BP forms octameric rings that are able to interlock into a large ring-shaped 24-mer."].
- BRME1 (C19orf57) binds the N-terminal helical region, stabilises HSF2BP and stops it
  self-associating
  [source: PMID:32345962 "functions as a stabilizer of MEILB2 by binding to an α-helical N-terminus of MEILB2 and preventing MEILB2 self-association."]
  [source: PMID:32345962 "BRCA2 binds to the C-terminus of MEILB2, resulting in the formation of the BRCA2-MEILB2-BRME1 ternary complex."].
- The MEILB2-BRME1 core binds DNA through an N-terminal cap
  [source: PMID:39095423 "It forms an N-terminal β-cap that binds to DNA, and a MEILB2 coiled-coil that bridges to C-terminal ARM domains."].

## Meiotic function

- Mouse knockout: recombinase loading fails, breaks are not repaired, males are sterile
  [source: PMID:30760716 "Disruption of Meilb2 abolishes the localization of RAD51 and DMC1 recombinases in spermatocytes, leading to errors in DSB repair and male sterility."]
  [source: PMID:31242413 "Inactivation of the mouse Hsf2bp gene results in male infertility due to a severe HR defect during spermatogenesis."].
- The protein localises to meiotic break sites
  [source: PMID:30760716 "Here we identify a meiotic localizer of BRCA2, MEILB2/HSF2BP, that localizes to the site of meiotic DSBs in mice."].
- Human disease: a missense variant in a family with primary ovarian insufficiency, hypomorphic
  in the mouse
  [source: PMID:32845237 "we identified the candidate missense variant S167L in HSF2BP, an essential meiotic gene."]
  [source: PMID:32845237 "Meiocytes bearing the HSF2BP-S167L variant showed a strongly decreased staining of both HSF2BP and BRME1 at the recombination nodules and a reduced number of the foci formed by the recombinases RAD51/DMC1, thus leading to a lower frequency of crossovers."];
  two further homozygous variants in sporadic cases (PMID:35174157).

## The "BRCA2 localizer" model is contested

The usual statement is that HSF2BP brings BRCA2 to meiotic breaks. The one direct test of that
did not support it: removing the HSF2BP-binding repeat from mouse BRCA2 abolishes the
interaction and does not reproduce the knockout
[source: PMID:34326328 "Deleting exon 12, encoding the first repeat, from mBrca2 disrupts BRCA2 binding to HSF2BP, but does not phenocopy HSF2BP loss."]
[source: PMID:34326328 "results herein suggest that the high-affinity oligomerization-inducing BRCA2-HSF2BP interaction is not required for RAD51 and DMC1 recombinase localization in meiotic HR."].
Later models have HSF2BP-BRME1 controlling BRCA2 oligomerisation and turnover (PMID:37889963) or
acting as a DNA clamp
[source: PMID:39095423 "we propose that BRCA2 induces MEILB2-BRME1 to function as a DNA clamp, connecting resected DNA ends or homologous chromosomes to facilitate meiotic recombination."].
So: HSF2BP is required for recombinase loading at meiotic breaks; that it does this by
recruiting BRCA2 is one model, not an established mechanism.

## Somatic cells

Ectopic HSF2BP in somatic or cancer cells impairs HR by removing BRCA2
[source: PMID:31960047 "excess HSF2BP compromises HR by triggering the removal of BRCA2 from the ICL site and thereby preventing the loading of RAD51."]
[source: PMID:32345962 "somatically expressed MEILB2-BRME1 impairs mitotic HR."].
This is an effect of misexpression, not a physiological function, and is not annotated.

Other reported partners: BNC1, sequestered in the cytoplasm on co-expression (PMID:23707421,
abstract only). Recent liver and lung-cancer papers (PMID:36964632, PMID:36167792, PMID:35435115)
were not read and are not used.

## Existing annotations

- 288 of 304 rows are bare protein binding: 284 from the HuRI yeast two-hybrid map
  (PMID:32296183), 2 from BioPlex (PMID:33961781), 1 from an earlier two-hybrid network
  (PMID:21900206) and 1 with BRCA2 (PMID:31242413). With 284 partners from one screen HSF2BP
  is a very high-degree node of that map; without BRME1 its N-terminal helical region
  self-associates (PMID:32345962), which may contribute. The screen rows are removed under
  the protein-binding policy as uninformative, with no claim that any interaction is false. The
  BRCA2 row is modified to protein-macromolecule adaptor activity, the nearest informative term
  for a protein that joins BRCA2 and BRME1 in one complex. GOA has no row for BRME1.
- Transcription by RNA polymerase II (TAS, PMID:9651507) rests on the speculative sentence quoted
  above: marked as over-annotated.
- The meiosis, spermatogenesis and female meiosis rows come from the mouse ortholog. Kept; the
  recombination term (GO:1990918) is the core process, the others are consequences.
- No IBA rows, so no PANTHER tree extract was needed.

## Provider deep research

This review was made without provider deep research. The coordinator queued an OpenScientist run for
HSF2BP, but the queue had not reached it when the review was finished (no
`HSF2BP-deep-research-openscientist.md` in this folder and no run log at 04:55 UTC on 2026-12-05,
after waiting as instructed). The review rests on the cached publications, the UniProt record,
QuickGO and OLS lookups and, where the gene has IBA rows, the PANTHER tree extract. If a provider
report arrives later it should be read against this review; nothing here was taken from one.
