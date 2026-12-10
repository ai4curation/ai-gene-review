# SepSecS manual deep research

`just deep-research-falcon LEIDO SepSecS --fallback perplexity-lite` could not
obtain a Falcon or Perplexity response in this runtime, so this file records the
checked manual evidence used for the review.

Manhas, Gowri, and Madhubala (PMID:26586914) characterized the L. donovani enzyme
directly. The cached abstract reports that "Leishmania SepSecS enzyme was found
to be active", that "LdSepSecS was found to exist as a tetramer", that
"LdSepSecS was found to localize in the cytoplasm of the parasite", and that L.
donovani encoded "three selenoproteins, which were only expressed in the
presence of SepSecS." The externally inspected JBC full text shows that the
localization experiment used anti-LdSepSecS immunofluorescence, MitoTracker Red,
and DAPI in log-phase promastigotes; LdSepSecS was predominantly cytoplasmic and
did not substantially colocalize with MitoTracker Red. The null mutant lacked
detectable 75Se-labeled SelK, SelT, and SelTryp but showed no major promastigote
growth defect and no defect in macrophage infection under the reported assay
conditions.

UniProtKB/Swiss-Prot A0A3S7WQS5 cites PMID:26586914 for the SepSecS function,
RHEA:25041/EC:2.9.1.2 catalytic activity, step 2 of the archaeal/eukaryal
selenocysteinyl-tRNA(Sec) pathway, homotetrameric subunit state, cytoplasmic
location, promastigote expression, and null-mutant phenotype. It places the
protein in PTHR12944:SF2 and in InterPro IPR019872, the Sec-tRNA selenium
transferase signature.

The reviewed PTHR12944 family assessment describes a coherent SepSecS family.
PTHR12944 has PAINT IBD rows at PTN000986608 for GO:0000049 tRNA binding and
GO:0001514 selenocysteine incorporation. Candidate IBA scope query, not an
asserted PAINT defect: A0A3S7WQS5 is a reviewed PTHR12944:SF2 member and the
SepSecS family has sound root PAINT IBD rows for GO:0000049 and GO:0001514, but
taxon 5661 has no GO-Central IBA rows in this GOA snapshot.
