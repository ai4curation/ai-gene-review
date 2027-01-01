# pax8 (Danio rerio) review notes

Accession reviewed: UniProtKB:A0AC58JMX0 (TrEMBL, 448 aa, PE 4 Predicted; RefSeq XP_073807835.1;
ZFIN:ZDB-GENE-001030-3; NCBI GeneID 60637). This is the entry on which ZFIN's GO annotations sit.

## Source files

- `pax8-uniprot.txt`: UniProt text from the EBI Proteins API
  (https://www.ebi.ac.uk/proteins/api/proteins/A0AC58JMX0), because rest.uniprot.org is blocked here.
- `pax8-goa.tsv`: from the repo's `fetch_goa_data` against QuickGO. 17 rows: 7 electronic
  (InterPro/UniRule, ARBA) and 10 ZFIN IMP/IGI rows from four papers.
- The TrEMBL record has no FUNCTION comment; its subcellular location is "Nucleus" (ARBA plus
  PROSITE-ProRule PRU00381). Domain features: Paired DNA-binding domain 8..134 (PAI subdomain 11..67,
  RED subdomain 86..134; PROSITE-ProRule PRU00381), Pfam PF00292 (PAX) and PF12403 (Pax2_C); PANTHER
  PTHR45636:SF6 (PAIRED BOX PROTEIN PAX-8, as written in the record).
- No IBA rows exist for this accession (probably because the TrEMBL entry was created in January 2026
  and is not yet in a PANTHER release used by GOA). The PANTHER tree could not be read here.

## Sequence check (my own analysis, run here)

Sequences fetched from the EBI Proteins API for A0AC58JMX0 (zebrafish) and Q06710 (human PAX8).
Global alignment with Biopython PairwiseAligner (BLOSUM62, open -10, extend -0.5):

- paired domain (zebrafish residues 8-134) identity to human PAX8: 120/127 = 94.5%
- overall identity over aligned positions: 303/430 = 70.5%

So the paired DNA-binding domain is essentially identical to human PAX8, whose DNA binding and
transcriptional activation of target promoters are experimentally established.

## Literature (zebrafish pax8)

Expression
- pax8 is the earliest marker of the otic placode and pronephric anlage, from gastrulation
  [source: PMID:9671580 "Pax8 is also expressed in the same domains as Pax2.1, but its transcription is already initiated during gastrulation in the primordia of the otic placode and pronephric anlage, thus identifying Pax8 as the earliest developmental marker of these structures."]
- Pax2.1 (pax2a) domains, which pax8 shares, include MHB, optic stalk, otic, pronephros and hindbrain
  and spinal interneurons [source: PMID:9671580 "it is transcribed first in the midbrain-hindbrain boundary region, then in the optic stalk, otic system, pronephros and nephric ducts, and lastly in specific interneurons of the hindbrain and spinal cord"]. pax8 expression depends on pax2a (noi) in some domains
  [source: PMID:9671580 "The expression of Pax5 and Pax8 is either not initiated at the midbrain-hindbrain boundary or is later not maintained in other expression domains."]
- Thyroid primordium [source: PMID:12117823 "We show that pax2.1 and pax8, members of the zebrafish pax2/5/8 paralogue group, are expressed in the thyroid primordium."]
  No zebrafish pax8 loss-of-function thyroid data were found; in zebrafish the follicle role is shown for pax2a.

Otic placode (core)
- pax8 morphants: otic induction impaired, small otic vesicles, fewer hair cells; enhanced by fgf3,
  fgf8 or dlx3b loss but not foxi1 loss; pax8+pax2a+pax2b loss gives progressive loss of otic tissue
  [source: PMID:15604103 "These data show that pax8 is initially required for normal otic induction, and subsequently pax8, pax2a and pax2b act redundantly to maintain otic fate."]
- pax8+pax2a combined loss blocks ear development; pax8 lies downstream of Foxi1, pax2a downstream
  of Dlx3b [source: PMID:15459102 "We show that compromising the functions of both Pax2a and Pax8 together blocks zebrafish ear development, leaving only a few residual otic cells."]
- pax8 + sox3 synergise in otic induction; pax2/8 repress foxi1 and activate fgf24 in the otic
  placode [source: PMID:21215261 "Thus sox3 and pax8 both regulate otic placode induction."]
  [source: PMID:21215261 "These data show that Pax2/8 proteins directly or indirectly repress foxi1 transcription in the otic placode."]
  [source: PMID:21215261 "Thus, one of the functions of Pax2/8 during otic induction is to activate expression of fgf24."]
- A gene-trap pax8 mutant (RFP insertion) has small otic vesicles and is adult viable
  [source: PMID:21452218 "The size of otic vesicles in pax8m/m fish was slightly reduced at 1 dpf"]
  [source: PMID:21452218 "Pax2a/pax8 double mutant embryos displayed a severely reduced otic vesicle size compared to single mutants of either pax8 or pax2a"]
- Gain of function: heat-shock pax8 expands otic domains but needs Fgf and Foxi1; with Fgf it gives
  ectopic otic vesicles [source: PMID:22327005 "Misexpression of hs:pax2a or hs:pax8 also expanded endogenous otic domains but was not sufficient to bypass the requirement for Fgf or Foxi1."]
  [source: PMID:22327005 "Co-misexpression of Fgf with pax2a or pax8 led to production of ectopic otic tissue in a broad range of cranial ectoderm rostral to somites."]
- Sensory epithelia and statoacoustic neurons are reduced only in proportion to otic size
  [source: PMID:21215261 "These data suggest that pax8 and sox3 are not directly required for development of sensory epithelia or SAG neurons in zebrafish."]

Epibranchial placodes / ganglia (non-core, partly non-autonomous)
- pax8 MO alone: slight reduction; pax8+sox3 double: complete loss; pax2a/2b/8 triple: severe loss
  [source: PMID:21215261 "Thus, pax8 and sox3 are together indispensable for development of epibranchial ganglia."]
  The mechanism is in part through otic fgf24, which induces epibranchial sox3.
- Graded Pax2a/Pax8 levels bias cells between otic and epibranchial fates
  [source: PMID:22745314 "high levels of Pax favor otic differentiation whereas low levels increase cell numbers in epibranchial ganglia"]

Pronephros (non-core)
- pax2a and pax8 needed to initiate hnf1ba/b in the pronephros, upstream of segmentation
  [source: PMID:23160512 "Initiating hnf1ba/b expression required Pax2a and Pax8"]. Abstract only (PMC3537220
  full text could not be fetched from Europe PMC here).

Spinal interneurons (curation gap)
- pax2a, pax2b and pax8 redundantly specify glycinergic and GABAergic fates of spinal interneurons
  [source: PMID:18761336 "these transcription factors are redundantly required for the neurotransmitter fates of many of these cells"];
  pax8 MO alone has minor effects [source: PMID:18761336 "In contrast, wild-type embryos injected with pax8 MOs had only minor reductions in the number of glycinergic and GABAergic cells"].
- pax2a/pax8 double mutants lose CoBL interneurons [source: PMID:21452218 "CoBLs were not observed."]
- QuickGO has no annotations for any gene from PMID:18761336 or PMID:21452218 (checked 2026-12-13),
  so the absence on pax8 is an uncurated paper, not a decline.

Human ortholog biochemistry (for the MF inference)
- human PAX8 binds and activates the WT1 promoter [source: PMID:9388203 "we demonstrated that either endogenous or exogenously added PAX 8 activated the WT1 promoter and that this promoter up-regulation depended upon the presence of an intact PAX 8-binding site"].

## Searches

Europe PMC: `(TITLE:pax8 OR ABSTRACT:pax8) AND (zebrafish OR "danio rerio")` (98 hits, mostly
toxicology papers that use pax8 as a thyroid marker), plus pax8 with pronephros/kidney, with
mutant/CRISPR/knockout and with thyroid/morpholino. QuickGO annotation search by reference for each
zebrafish pax8 paper.

## Could not check

- ZFIN genotype/morpholino pages (zfin.org blocked), so the identity of each WITH/FROM entity
  (e.g. ZDB-GENO-980202-981, ZDB-MRPHLNO-100527-3) is inferred from the papers, not confirmed.
- Full texts of PMID:15459102, 15604103 and 23160512 (abstract only in the cache).
- PANTHER tree and ARBA rule contents.

## 2026-12-13 changes after the second (independent) review

- NEW GO:0097154 GABAergic neuron differentiation (IGI, PMID:18761336): reason rewritten. pax8's own
  contribution is the step from noi + pax2b MO (no significant change in GABAergic cells) to the triple
  knockdown adding pax8 MOs (dramatic decrease); the triple-vs-double statistic in the paper compares
  noi with wild type, both injected with pax2b + pax8 MOs, so it measures pax2a. Two verbatim quotes added.
- NEW GO:0000981 (ISS, PMID:9388203): added supporting_entities UniProtKB:Q06710 (human PAX8). Kept the
  PMID as original_reference_id: most NEW ISS rows in the repo cite the paper (about 750) rather than
  GO_REF:0000024 (about 75).
- GO:0003677 DNA binding (IEA, GO_REF:0000120): ACCEPT -> MODIFY to GO:0043565 sequence-specific DNA
  binding; the row's evidence is the paired-domain signatures (IPR001523, IPR043182, IPR043565), a
  sequence-specific DNA-binding domain. No other row entails DNA binding.
