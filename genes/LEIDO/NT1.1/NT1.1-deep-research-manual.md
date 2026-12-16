# NT1.1 manual deep research

## Summary

`LEIDO/NT1.1` encodes UniProtKB:O76343, a 491 aa SLC29/equilibrative
nucleoside transporter family protein. Swiss-Prot curates NT1.1 as a
sodium-independent, high-affinity nucleoside:H+ symporter that transports
adenosine and uridine and can also transport cytidine and thymidine.

The two primary cloning and transport papers are Vasudevan et al. 1998
(PMID:9707568) and Stein et al. 2003 (PMID:12835315). Vasudevan et al. cloned
LdNT1.1 and LdNT1.2 by rescue of the TUBA5 L. donovani mutant, which lacks
adenosine/pyrimidine nucleoside transport, and showed that LdNT1 gene
transfection restored adenosine and uridine uptake. Stein et al. expressed
LdNT1.1, LdNT1.2, and LdNT2 in Xenopus oocytes and reported that all three are
electrogenic in the presence of their nucleoside ligands and that
LdNT1-family uptake and transport currents are proton-dependent.

Vasudevan et al. 2001 (PMID:11353834) mapped the tubercidin-resistant TUBA5
phenotype to two mutated LdNT1.1 alleles. Its abstract reports that LdNT1.2
mRNA was not detectable in promastigotes, that each LdNT1.1 allele encoded a
different point mutation that impaired transport, that the G183D/C337Y mutant
proteins reached the plasma membrane, and that the G183A mutant retained
adenosine transport while losing uridine uptake. Liu et al. 2006
(PMID:17050001) deleted the LdNT1 and LdNT2 loci singly and in combination;
the null mutants were viable in the tested extracellular and macrophage
infection conditions, showing that LdNT transport is not essential when
alternative purine nucleobases or nucleosides are available. Valdes et al. 2012
(PMID:23150661) used LdNT1.1 cysteine mutants to test a structural model and
identified helices 1, 2, and 7 as contributors to the extracellular gate.

## 2026-12-07 curation notes

- `just fetch-gene LEIDO NT1.1` seeded four electronic GOA rows for O76343:
  `nucleoside transmembrane transporter activity`, `plasma membrane`,
  `membrane`, and `nucleoside transmembrane transport`.
- `just deep-research-falcon LEIDO NT1.1 --fallback perplexity-lite` failed
  because only `claude_code` is registered as an automated deep-research
  provider in this runtime. I wrote these notes from the cached primary papers,
  the Swiss-Prot record, and local PTHR10332 metadata instead.
- The GOA rows cite only GO_REF electronic sources. I fetched the five primary
  NT1.1 papers named in Swiss-Prot or in the NT1.1 structural literature:
  PMID:9707568, PMID:11353834, PMID:12835315, PMID:17050001, and
  PMID:23150661. The current reference-genome PMID:30409989 was also fetched
  from the Swiss-Prot sequence section but was not used for GO curation.
- The MF and process rows are sound for an adenosine/pyrimidine SLC29-family
  transporter. I added `GO:0015506 nucleoside:proton symporter activity`
  because the Stein et al. electrophysiology and Swiss-Prot's Rhea-backed
  adenosine:H+ and uridine:H+ reactions support proton-coupled transport. I did
  not add separate cytidine or thymidine terms because UniProt curates their
  transport from Stein et al. but does not curate cytidine:H+ or thymidine:H+
  Rhea reactions for O76343.
- The broad `GO:0016020 membrane` row is true but less informative than the
  accepted `GO:0005886 plasma membrane` row.
- Candidate IBA scope query, not an asserted PAINT defect: O76343 receives
  PANTHER-backed GO_REF:0000120 rows through PTN000817727 in PTHR10332, but
  Leishmania donovani has no GO-Central IBA rows because LEIDO is absent from
  the PAINT reference-taxon set.
