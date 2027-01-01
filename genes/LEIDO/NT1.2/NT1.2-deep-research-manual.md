# NT1.2 manual deep research

## Summary

`LEIDO/NT1.2` encodes UniProtKB:O76269, a 491 aa SLC29/equilibrative
nucleoside transporter family protein. Swiss-Prot curates NT1.2 as a
sodium-independent nucleoside:H+ symporter that transports adenosine with high
affinity and uridine with moderate affinity and can also transport cytidine and
thymidine.

The primary cloning and transport paper is Vasudevan et al. 1998
(PMID:9707568), which cloned LdNT1.1 and LdNT1.2 by rescuing the TUBA5
L. donovani mutant that lacks adenosine/pyrimidine nucleoside transport; the
abstract reports that LdNT1 transfection restored both tubercidin sensitivity
and adenosine/uridine uptake. Stein et al. 2003 (PMID:12835315) expressed
LdNT1.1, LdNT1.2, and LdNT2 in Xenopus oocytes and found that all three are
electrogenic in the presence of transported ligands and that LdNT1-type uptake
and transport currents are proton-dependent.

Vasudevan et al. 2001 (PMID:11353834) mapped the tubercidin-resistant TUBA5
phenotype to two mutated LdNT1.1 alleles rather than to NT1.2. Its abstract
reports that LdNT1.2 mRNA was not detectable in either wild-type or TUBA5
promastigotes and concludes that LdNT1.2 does not contribute to nucleoside
transport in that life-cycle stage. Liu et al. 2006 (PMID:17050001) created
LdNT1 and LdNT2 null mutants and found that the mutants were viable as
promastigotes, axenic amastigotes, and macrophage-infecting tissue
amastigotes, showing that LdNT1/LdNT2 transport is not essential in the tested
conditions.

## 2026-12-07 curation notes

- `just fetch-gene LEIDO NT1.2` seeded four electronic GOA rows for O76269:
  `nucleoside transmembrane transporter activity`, `plasma membrane`,
  `membrane`, and `nucleoside transmembrane transport`.
- `just deep-research-falcon LEIDO NT1.2 --fallback perplexity-lite` failed
  because only `claude_code` is registered as an automated deep-research
  provider in this runtime. I wrote these notes from the cached primary papers,
  the Swiss-Prot record, and local PTHR10332 metadata instead.
- The GOA rows cite only GO_REF electronic sources. I fetched the direct NT1.2
  papers named in Swiss-Prot, PMID:9707568 and PMID:12835315, plus
  PMID:11353834 and PMID:17050001 for the LdNT1/TUBA5 and LdNT1-null context.
- The MF and process rows are sound for an adenosine/pyrimidine SLC29-family
  transporter. I added `GO:0015506 nucleoside:proton symporter activity`
  because the Stein et al. electrophysiology and Swiss-Prot's Rhea-backed
  adenosine:H+ and uridine:H+ reactions support proton-coupled transport. I did
  not add separate cytidine or thymidine terms because UniProt curates their
  transport from Stein et al. but does not curate cytidine:H+ or thymidine:H+
  Rhea reactions for O76269.
- The broad `GO:0016020 membrane` row is true but less informative than the
  accepted `GO:0005886 plasma membrane` row.
- O76269 is a fragment in Swiss-Prot, with a C-terminally open chain
  (`CHAIN 1..>491`, `NON_TER 491`). I did not add a gene-model issue because
  the record already captures the fragment status.
- Candidate IBA scope query, not an asserted PAINT defect: O76269 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000035879 in PTHR10332, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from
  the PAINT reference-taxon set.
