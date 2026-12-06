# Manual deep research for Leishmania donovani B5APK2

The automated Falcon deep-research recipe could not run in this checkout because
`deep-research-client` reported no available Falcon or Perplexity provider. This
manual synthesis is therefore limited to the cached primary abstract, the
current B5APK2 UniProtKB record, and the cached PTHR11703 PAINT snapshot.

## Primary Literature

PMID:19880510 identified two *L. donovani* DHS-family proteins: DHSL20 on
chromosome 20 and DHS34 on chromosome 34. The abstract distinguishes the two
paralogs cleanly: "DHSL20 protein lacks a critical lysine residue" and "showed
no DHS activity in vitro", while the active B5APK2/DHS34 enzyme contains that
lysine and "effectively catalyzed deoxyhypusine synthesis".

The same work connected the in vitro enzyme assay to intact parasites by in vivo
labeling: "hypusination of eukaryotic initiation factor 5A occurs in intact
Leishmania parasites." The top-level process annotation to
`GO:0008612` peptidyl-hypusine biosynthetic process is therefore directly
species-supported for the active DHS34 gene product, not merely inferred from
human DHPS.

The abstract also reports a genetic essentiality result: "chromosomal null
mutants of DHS34 could only be obtained in the presence of a DHS34-containing
episome." This is not a separate GO annotation, but it supports DHS34 as the
physiological deoxyhypusine synthase rather than a redundant paralog.

UniProt additionally records the Chawla et al. paper as evidence for
homodimerization and for the EC 2.5.1.46 Rhea reaction on B5APK2. The cached
PMID file is abstract-only, so the homodimerization row is best supported in the
review from UniProt's curated `SUBUNIT` statement rather than by fabricating a
full-text quote.

## Family And PAINT Propagation

B5APK2 is in PANTHER subfamily `PTHR11703:SF1`
DEOXYHYPUSINE SYNTHASE, and the human ISS donor P49366/DHPS is in the active
deoxyhypusine synthase family. In contrast, the *L. donovani* inactive paralog
A4ZZ93/DHSL20 is a distinct, shorter PTHR11703 member that Chawla et al. showed
has no DHS activity. The B5APK2 electronic rows therefore agree with both the
family assignment and the direct parasite paper.

PTHR11703 has cached PAINT IBD rows for `GO:0034038` deoxyhypusine synthase
activity, `GO:0008216` polyamine metabolic process, and `GO:0005737`
cytoplasm, but B5APK2 has no GO-Central IBA rows in its seeded GOA snapshot.
That absence is recorded as a candidate PAINT/GOA scope query for a no-IBA
*L. donovani* taxon, not as a defect in the PAINT placement itself.
