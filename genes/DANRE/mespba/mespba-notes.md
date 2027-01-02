# mespba (Danio rerio) review notes

UniProtKB Q9IB69 (TrEMBL, unreviewed, PE 2 transcript level), 236 aa, ZFIN ZDB-GENE-000406-9.
Synonyms mesp-b, mespb. Module: zebrafish segmentation clock and somite boundary formation.

## Source files

- `mespba-uniprot.txt`: fetched before this review from the EBI Proteins API
  (rest.uniprot.org is blocked in this environment). Single bHLH domain (PROSITE PS50888,
  residues 66-120), IPR040259 Mesogenin/MesP, PANTHER PTHR20937:SF18. No curated function or
  location text; the nucleus location line rests on ARBA and PROSITE-ProRule only.
- `mespba-goa.tsv`: fetched with the repo's fetch_goa_data against QuickGO; 23 rows.
- Publications: the six GOA/UniProt PMIDs were pre-cached (all abstract-only). I added
  PMID:22562204 (Cutty et al. 2012) with `fetch-pmid` (abstract only, no PMC record).
  PMID:30711748, PMID:25259583, PMID:37055428, PMID:29624170 and PMID:10725246 were already
  cached by other agents; the first four hold full text.
- Full text was attempted for PMC4360180 (Windner 2015), PMC6514405 (Yabe 2016) and
  PMC4648629 (Moreno 2008) through Europe PMC `fullTextXML` (HTTP 500) and NCBI efetch
  ("The publisher of this article does not allow download"). These three, plus Sawada 2000,
  Kawamura 2005 and Deshwar 2016, could be read only as abstracts.

## Nomenclature (do not mix the four genes)

Zebrafish has four Mesp genes. Sawada et al. 2000 cloned mesp-a and mesp-b; after Cutty et al.
2012 found two more, these became mespaa (mesp-a, ZDB-GENE-000406-8) and mespba (mesp-b,
ZDB-GENE-000406-9), with mespab and mespbb as the new ohnologs
[source: PMID:25259583 "mesp-aa and mesp-ba, previously referred to as mesp-a and mesp-b, respectively"].
The UniProt entry ties Q9IB69 to the Sawada clone (EMBL AB037940, RX PubMed=10725245) and to
ZDB-GENE-000406-9. So "Mesp-b" in Sawada 2000 is this gene. For papers after 2012, the bare
name "Mesp-b"/"mespb" can mean mespba alone or the mespba/mespbb pair:

- Windner et al. 2015 (PMID:25725067) uses "Mesp-b" in the abstract. A later paper co-authored by
  Windner's senior author (Devoto) says it used "transgenic lines (Windner et al., 2015) to overexpress mespab
  and mespbb" [PMID:30711748], so at least some of the Windner reagents are for the other
  ohnologs. ZFIN annotated Windner 2015 to mespba with three genotype/morpholino sets I could
  not resolve (zfin.org is blocked here). This is recorded as a question, not a defect.
- Lleras-Forero et al. 2018 (PMID:29624170) use "mespb" only as an in situ marker.
- Seleit et al. 2024 (PMID:39122924, PMC11405765) "mespb" is a medaka gene, not used here.
- Keskin et al. 2019 (PMID:30711748) name all four explicitly.

## Literature findings

Expression and position in the network
- Sawada 2000: mesp-a and mesp-b expressed in one to three stripes in the anterior parts of
  somite primordia; only mesp-a is expressed in gastrula paraxial mesoderm; both absent from
  fss (tbx6) mutants during segmentation [source: PMID:10725245 "During gastrulation, only mesp-a is expressed in the paraxial mesoderm at the blastoderm margin"] [source: PMID:10725245 "both genes are segmentally expressed in one to three stripes in the anterior parts of somite primordia"].
- Four mesp genes are expressed in the rostral compartment of the forming somites, complementary
  to her/deltaC [source: PMID:30711748 "four Mesp2 homologs (mespaa, mespab, mespba, and mespbb) are dynamically expressed in the anterior PSM"] [source: PMID:30711748 "mesp genes are expressed in the rostral compartment"].
- mespb is not expressed in tbx6 mutants [source: PMID:29624170 "mespb is not expressed in tbx6−/−"];
  Tbx6 directly regulates mesp-b [source: PMID:25725067 "We show that Tbx6 directly regulates mesp-b and ripply1 expression in vivo"].
- The posteriormost mesp-ba stripe matches the anterior border of the Tbx6 protein domain
  [source: PMID:25259583 "the posteriormost band coinciding with the anterior border of Tbx6 at S-II"].
- mespba depends more on Tbx6 than on Notch; Ripply1 overexpression lowers it; mespab/mespbb
  overexpression lowers it indirectly [source: PMID:30711748 "transcription of mespba depended more on Tbx6 than on Notch signaling"] [source: PMID:30711748 "overexpression of ripply1 decreased transcription of both mespba and mespaa"] [source: PMID:30711748 "Overexpression of either of the mespab or mespbb genes reduced the expression of mespba, but not of mespaa"]. Ripply1 represses mesp-b via Groucho
  [source: PMID:16326386 "Ripply1 represses mesp-b expression in the PSM through a Groucho-interacting motif"].
- RA represses the zebrafish mesp genes, partly through Ripply induction
  [source: PMID:18261720 "RA represses the zebrafish Mesp genes"]. This is an expression readout.

Function
- Gain of function: ectopic Mesp-b removes posterior identity within each somite primordium
  [source: PMID:10725245 "Ectopic expression of Mesp-b in embryos causes a loss of the posterior identity within the somite primordium, leading to a segmentation defect"].
- Loss of function: quadruple mespaa;mespab;mespba;mespbb mutants still position and form
  boundaries, but each somite is caudalized [source: PMID:27385009 "each somite was caudalized in a similar manner to the mouse Mesp2 mutant"]. Zebrafish mesp genes are dispensable for Tbx6
  degradation and boundary definition [source: PMID:37055428 "all zebrafish mesp homologs are dispensable for degradation of Tbx6 protein and somite boundary definition"]. So the
  conserved role is rostro-caudal polarity, not boundary formation, which differs from mouse
  Mesp2.
- Myogenesis: "Mesp-b" specifies the central dermomyotome, inhibits myogenic differentiation and
  induces meox1 [source: PMID:25725067 "Mesp-b is necessary and sufficient for the specification of a subpopulation of muscle progenitors"]. Paralog identity unresolved (see above).
- Heart: mespaa is the cardiogenic paralog; mespaa nulls have a laterality defect made worse by
  depleting other paralogues [source: PMID:27554166 "This is further exacerbated by the depletion of other mesp paralogues"]. The abstract reports no cardiovascular specification defect; the IMP row for
  blood vessel endothelial cell fate specification cannot be checked from the abstract.

Molecular function
- No zebrafish experiment shows Mespba DNA binding, a dimer partner, or nuclear localization.
  The bHLH domain (PROSITE PS50888) and the Mesp family membership support DNA-binding
  transcription factor activity by inference; Mesp-b gain of function changes expression of
  target genes (myoD, notch5, fgfr1, papc, meox1) in vivo, which is consistent with but does not
  prove direct regulation.

## Decisions worth flagging

- GO:0009952 (A/P pattern specification, Sawada 2000): MODIFY to the gene's own GO:0032525,
  which the abstract's within-somite polarity phenotype supports.
- GO:0001757 somite specification (Yabe 2016): UNDECIDED; abstract reports caudalization
  (rostro-caudal polarity, captured by the sister row) not segment identity.
- GO:0001707 mesoderm formation IBA: MARK_AS_OVER_ANNOTATED; mespba is not expressed during
  gastrulation, and the seeds are mespaa and msgn1. The PANTHER tree could not be read here
  (`just phylo` host blocked), so this rests on expression biology.
- GO:0032526 response to retinoic acid (IDA): MARK_AS_OVER_ANNOTATED; expression change only.
- GO:0003007 heart morphogenesis IBA and GO:0097101 IMP: UNDECIDED.

## Could not check

- Full texts of PMID:10725245, 16326386, 18261720, 25725067, 27385009, 27554166.
- ZFIN genotype/morpholino identities (ZDB-GENO-160517-1/-2, ZDB-GENO-161208-3,
  ZDB-GENO-161206-2, ZDB-MRPHLNO-060113-7, ZDB-MRPHLNO-150603-3): zfin.org blocked.
- PANTHER tree for the IBA rows (`just phylo` cannot run here).

## Deep research

No deep-research provider file (`mespba-deep-research-*.md`) was generated for this review: the deep-research providers were not run in this environment. These notes and the cached publications under `publications/` are the literature record. Generate a provider file with `just deep-research DANRE mespba` where the providers are available.
