# aac (Rv0262c, P9WQG9) -- curation notes

## Literature search record

No deep-research file exists for this gene. Falcon returned HTTP 403 (auth),
perplexity was out of quota, and the claude-code provider exited 1, so no
`aac-deep-research-<provider>.md` was generated and none was written by hand.
The literature was read directly instead: the PMIDs cited by GOA and UniProt
(`just fetch-gene-pmids`), plus two papers found by PubMed search for the
M. tuberculosis AAC(2')-Ic enzyme (PMID:12715873, PMID:12773148). All of them
are abstract-only in the cache, so every quote below comes from an abstract.
No FEBA fitness data exist for this organism. There is no model-organism
database description for M. tuberculosis.

## What the protein is

AAC(2')-Ic is a chromosomally encoded GCN5-related N-acetyltransferase (GNAT) of
M. tuberculosis H37Rv, 181 residues, a homodimer. UniProt places it in the
AAC(2')-I family and links CARD ARO:3002525 (antibiotic inactivation).

[source: PMID:12161746 "AAC(2')-Ic catalyzes the coenzyme A (CoA)-dependent acetylation of the 2'"]
[source: PMID:12161746 "GCN5-related N-acetyltransferase (GNAT) superfamily"]

Substrate range. The recombinant enzyme acetylates every aminoglycoside tested,
prefers acetyl-CoA, and acts on 2'-amino substrates best, with weaker O-acetylation
of the 2'-hydroxyl of kanamycin A and amikacin:

[source: PMID:11590162 "acetylated all aminoglycosides substrates tested in vitro, including"]
[source: PMID:11590162 "Acetyl-CoA was the preferred acyl donor."]
[source: PMID:11590162 "enzyme, in addition to acetylating aminoglycosides containing 2'-amino"]
[source: PMID:11590162 "of the enzyme to perform both N-acetyl and O-acetyl transfer."]

Of four putative aminoglycoside-modifying enzymes of H37Rv tested, this was the
only one with convincing activity:

[source: PMID:12715873 "AAC(2')-Ic, displayed compelling aminoglycoside modifying activity."]

## The physiological function is not known

In M. tuberculosis the gene is not shown to confer resistance. In M. smegmatis
only the aac(2')-Id paralog correlates with resistance:

[source: PMID:9159528 "genes has been studied in M. smegmatis and only aac(2')-Id is correlated with"]

UniProt's own FUNCTION text says the same (heterologous assays showed no
significant increase in resistance). The kinetic paper and the structure paper
both call the physiological role open, and the structure paper proposes a
mycothiol-biosynthesis intermediate as the natural substrate:

[source: PMID:11590162 "Mycobacterium tuberculosis has a yet unidentified physiological function."]
[source: PMID:12161746 "the physiological function of AAC(2')-Ic is uncertain"]
[source: PMID:12161746 "acetylate a key biosynthetic intermediate of mycothiol, the major reducing agent"]

So the aminoglycoside 2'-N-acetyltransferase activity is real and well
characterized in vitro; the "antibiotic resistance" and "catabolism" framings
are not demonstrated in the host.

## The UniProt / Rhea / GO gap (Antimicrobial Resistance project)

- UniProt P9WQG9 has `DE EC=2.3.1.-` (incomplete EC) and no `CC CATALYTIC
  ACTIVITY` / Rhea cross-reference. The only EC-cited family member is the
  Providencia stuartii AAC(2')-Ia, Q52424, which UniProt gives EC 2.3.1.59 and
  RHEA:24516 (gentamicin C1a + acetyl-CoA = N(2')-acetylgentamicin C1a + CoA +
  H(+)); it is the only reviewed entry returned for EC 2.3.1.59.
- GO already has `GO:0047921 aminoglycoside 2'-N-acetyltransferase activity`,
  and the live GO external mappings send both `EC:2.3.1.59` and `RHEA:24516` to
  it (ec2go and rhea2go, checked 2026-12-14). So this is a UniProt-side gap: if
  UniProt asserted EC 2.3.1.59 and RHEA:24516 for P9WQG9, the existing mappings
  would deliver `GO:0047921` electronically.
- Today `GO:0047921` is reached only through the IBA (PANTHER:PTN008107961) and
  the MTBBASE IDA from PMID:11590162; the electronic route (IEA from UniProt)
  carries only the generic `GO:0016747` from InterPro GNAT.
- Caveat for the UniProt curator: the cached abstract of PMID:11590162 does not
  name gentamicin C1a as a tested substrate, and the structures are with
  ribostamycin, kanamycin A and tobramycin. EC 2.3.1.59 is the gentamicin
  2'-N-acetyltransferase entry, so adding it needs the full text to confirm a
  gentamicin C1a assay. This was not checked (abstract-only cache).
- The project's ARO-to-GO mapping already gives the AAC family
  `GO:0034069 aminoglycoside N-acetyltransferase activity`; the specific
  2'-regiospecific child `GO:0047921` is what the EC/Rhea route would add.
- No new GO term is needed. The weaker 2'-O-acetylation has no
  aminoglycoside-specific GO term (only generic `GO:0016413 O-acetyltransferase
  activity`); not proposed, because it is a secondary, lower-activity reaction.

## Annotation decisions (6 GOA rows)

- `GO:0047921` (IBA, IDA): accepted, core. 2'-regiospecific, acetyl-CoA dependent,
  with 2'-amino substrates favoured.
- `GO:0034069` (IDA): true but less specific than `GO:0047921` asserted from the
  same paper, so `TOO_GENERAL`.
- `GO:0016747` (IEA, InterPro GNAT / ARBA): `TOO_GENERAL`, same reason.
- `GO:0030649 aminoglycoside antibiotic catabolic process` (IDA, MTBBASE): marked
  over-annotated. N-acetylation modifies and inactivates the drug rather than
  breaking it down, the assay was in vitro on recombinant enzyme, and no
  in-host function is shown.
- `GO:0005886 plasma membrane` (HDA, membrane proteome): marked over-annotated.
  The protein is a soluble GNAT dimer; presence in a membrane-fraction proteome
  does not show it is located in the membrane. Only the abstract of the
  proteome paper is cached, so this is a judgement on the protein, not on the
  curator's data.
