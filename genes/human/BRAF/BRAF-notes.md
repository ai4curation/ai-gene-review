# BRAF notes

## 2026-05-13 Falcon deep research integration

Falcon synthesis supports BRAF as a RAF-family serine/threonine kinase and
MAP3K in the canonical RAS-RAF-MEK-ERK cascade
[source: file:human/BRAF/BRAF-deep-research-falcon.md "BRAF is a RAF-family **serine/threonine protein kinase** that functions as the MAP3K tier in the canonical **RAS–RAF–MEK1/2–ERK1/2** cascade"]. UniProt independently supports the same core pathway placement via MEK phosphorylation
[source: file:human/BRAF/BRAF-uniprot.txt "Phosphorylates MAP2K1, and thereby activates the MAP kinase signal"].

The core review should emphasize cytosolic autoinhibited BRAF and plasma-membrane
active RAF dimers, while treating nuclear, mitochondrial, endomembrane, and
downstream cancer/transcription/metabolic phenotypes cautiously unless the cited
source directly tests BRAF
[source: file:human/BRAF/BRAF-deep-research-falcon.md "Evidence in this corpus supports **cytosolic autoinhibited complexes** and **plasma-membrane-associated active dimers**, but does **not** provide direct support for nuclear, Golgi/endomembrane, or mitochondrial localization for BRAF"].

Unresolved GOA rows were converted from PENDING to ACCEPT, KEEP_AS_NON_CORE,
MODIFY, REMOVE, or MARK_AS_OVER_ANNOTATED according to whether they support the
core RAF/MAPK kinase function, a peripheral regulatory context, a wrong kinase
tier, or a mutant/cancer-specific overextension.

## 2026-09-30 protein-binding backfill review

Reviewed the 106 GO:0005515/IPI rows added by the qualifier/supporting-entity
backfill. The batch was almost entirely interaction-table evidence: broad
AP-MS/BioPlex/kinome maps, BRAF/MEK inhibitor studies, and a mutation-directed
neoPPI screen. Generic protein-binding rows were either refined to GO:0071889
for 14-3-3 isoforms, GO:0031267 for HRAS, or GO:0046982 for direct RAF/KSR
heterodimerization when the supporting entity and paper justified a specific
molecular function; otherwise they were removed as uninformative rather than
treated as BRAF core molecular functions. All PMID caches were present; one
mouse KSR1 row from PMID:22510884 stayed UNDECIDED because the KSR1-specific
IntAct support was not visible in the cached article body.


## 2026-10-24 ORGANELLES batch 2 (mitochondrion rows)

- Rows: GO:0005739 IBA (GO_REF:0000033, PTN000584576, is_active_in) and GO:0005739 IEA (GO_REF:0000107 from mouse Braf P28028). Both KEEP_AS_NON_CORE, unchanged; stale "PENDING"/line-number text removed and the check recorded. No sub-compartment rows.
- PAINT: interpro/panther/PTHR44329/PTHR44329-paint.tsv has the GO:0005739 IBD at PTN000584576 with donors MGI:MGI:88065 and MGI:MGI:88190. QuickGO shows these are mouse Araf (IDA PMID:12931191) and mouse Braf (IDA PMID:16116448).
- Ensembl projection: mouse Braf's mitochondrion row is that MGI IDA (PMID:16116448), so the IEA is not circular.
- PMID:16116448 (full text cached; Bag1 knockout): [source: PMID:16116448 "We have previously observed that most of the B-Raf but also C-Raf kinase immunoreactivity in postmitotic motoneurons are localized at mitochondria"] and [source: PMID:16116448 "a complex between Akt, B-Raf and Hsp70 is disrupted and B-Raf and Akt kinase loose their contact with mitochondria"]. Supports a recruited, Bag1-dependent pool at the mitochondrial surface (BAD phosphorylation context).
- Rule 4: peripheral recruitment only; BRAF has no transit peptide or membrane anchor, and no cached study fractionates it to the outer membrane. Stays at the root (same reasoning as TRAF3 in batch 1). Added PMID:16116448 to references.

## 2027-01-01 ClinGen Mendelian reassessment

The ClinGen inventory distinguishes definitive cardiofaciocutaneous syndrome,
moderate Noonan syndrome and limited Noonan syndrome with multiple lentigines.
These are germline associations. Somatic V600E experiments require separate
interpretation, particularly for drug-induced dimers and variant-specific partners.

### Catalysis and localization

- PMID:29433126, Results and Fig. 1e, separates MEK1 binding to KSR1 from
  phosphorylation of MEK by catalytically competent BRAF. The substrate places
  BRAF at the MAP3K tier (GO:0004709). The broader serine/threonine activity
  describes the chemistry of that same catalytic function. Extended Data Fig. 4
  compares KSR1 (Q8IVT5) and KSR2 (Q6VAB6). The mixed GOA partner field also
  contains MEK1 and MEK2, so the KSR dimer term applies only to the KSR partner.
- PMID:19710016, abstract and Discussion, supports recruitment to the plasma
  membrane after stimulation. The 72 Reactome location contexts project 65
  events onto cytosol or plasma membrane. Each event ID identifies the source
  summary, including events involving complexes and variants.
- The PANTHER 19.0 alignment places human BRAF at PTN002541149 in PTHR44329.
  Both cytosol and mitochondrion map to PTN000584576. The mitochondrial
  projection draws on mouse Araf and Braf. PMID:16116448 describes loss of
  mitochondrial contact in Bag1-deficient motoneurons. This supports the
  previous organelle assessment without resolving membrane topology.
- PMID:19667065, Results and Figs. 5–6 as documented in the earlier primary
  literature audit, supports BAD Ser75/118 in the BRAF experiments. The
  transfection results do not establish a Ser99-dependent BRAF mechanism.
  PMID:18567582 reports calcium association with BRAF while leaving its
  contribution to isolated kinase activity unresolved.

### Interaction evidence and access limits

The September binding decisions above are superseded. The 279 QuickGO rows
yield 278 distinct review contexts. IntAct and BHF-UCL record the same IQGAP1
IPI for PMID:17563371. Both source rows remain in the TSV. The negative
small GTPase annotation is specific to DIRAS1 (O95057) and the BRAF RAS-binding
domain tested in PMID:12194967, Fig. 7. It does not rule out canonical RAS binding.

For the 151 generic binding contexts, I compared the earlier literature audit
with the current partner fields and IntAct PSICQUIC MITAB 2.7 records queried
by P15056. The reviews give IntAct interaction IDs for matched assays, using
the publication and partner accession together. A complex expanded into pairs
can support co-association without establishing direct contact. Proximity alone
remains unresolved. A missing match does not refute the original experiment.

PMID:35512704 compares mutant and wild-type proteins. The KEAP1 result
(IntAct EBI-34594615) concerns V600E. Screen hits do not establish constitutive
wild-type interactions. PMID:36241744, Fig. 5, supports HERC2 co-recovery
but the detailed CRAF mechanism cannot be transferred to BRAF. For the
FGF-2 complex in PMID:16810323, Q02156 identifies PKCε. The S6K2 result
does not resolve either MAP3K1 or RPS6KA2.

Reference assessments incorporate the earlier BRAF audit. They distinguish
abstracts, selected sections and indexed figure text from complete articles.
The retained Falcon report supplies background. Its coverage cannot settle
individual assay assignments. Generic associations retained as non-core
produce best-practice warnings under the repository-wide rule.

### Follow-up to PR 11651

The [IntAct extract and regeneration procedure](BRAF-bioinformatics/RESULTS.md)
document the assay checks. OLS lists GO:0017016 under the alternative IDs of
GO:0031267 and QuickGO resolves both queries to small GTPase binding. The
negative DIRAS1 assay remains informative, but the broad NOT would conflict
with HRAS and NRAS binding. Flagged this scope issue for UniProt review.
Figure checks remain open for PMID:12194967 and PMID:19667065.

## FNIP evidence update

The full text added in #11584 resolves two previously undecided associations.
In HEK293 cells the authors recovered B-Raf with endogenous FNIP1 (Q8TF40)
and FNIP2 (Q9P278) and repeated the experiment with tagged FNIPs
[PMID:27353360, Fig. 2a and Supplementary Fig. 2a](https://pmc.ncbi.nlm.nih.gov/articles/PMC4931344/).
Hsp90 was present in these complexes, leaving direct BRAF–FNIP contact
unresolved. Both associations are retained as non-core.
