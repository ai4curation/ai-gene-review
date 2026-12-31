# ugtP (P54166, Bacillus subtilis 168) notes

## Session 2026-12-14: new review, RHEA:17285 and RHEA:39031 backing

### Deep research

Perplexity deep research is not available in this environment (2026-12-14: the
nanM attempt in the same session returned "Provider 'perplexity' not available.
Available: asta, openscientist, claude_code"); it was not retried per gene. This
review is built from the UniProt record and cached papers (PMID:9720862,
PMID:17662947, PMID:15743965 abstracts; PMID:27362352 full text).

### Biology

- UgtP (YpfP) is a processive UDP-glucose:1,2-diacylglycerol
  3-beta-D-glucosyltransferase (GT28, MGDG-synthase-like fold). Expressed in E.
  coli it made beta-(1->6)-linked di-, tri- and tetraglucosyl-DAG, and in vitro the
  beta-monoglucosyl-DAG [source: PMID:9720862 "the ypfP gene codes for a new processive UDP-glucose: 1,2-diacylglycerol-3-beta-D-glucosyl transferase"] and the acceptor
  range [source: PMID:9720862 "This glucosyltransferase can use diacylglycerol, monoglucosyl-diacylglycerol, diglucosyl diacylglycerol or triglucosyl diacylglycerol as sugar acceptor"].
- The second and later residues are added in beta-(1->6) linkage [source: PMID:9720862 "are formed by repetitive addition of a glucopyranosyl residue in beta (1-->6) linkage to the product of the preceding reaction"].
- UniProt FUNCTION: beta-diglucosyl-DAG is the main glycolipid and the lipoteichoic
  acid (LTA) membrane anchor; UgtP uses only UDP-glucose.
- Moonlighting: UgtP is a nutrient (UDP-glucose) sensor that localises to the
  division site and inhibits FtsZ assembly, coupling cell size to growth rate
  [source: PMID:17662947 "A key component of this sensor is an effector, UgtP, which localizes to the division site in a nutrient-dependent manner and inhibits assembly of the tubulin-like cell division protein FtsZ."].
- Pathway: PgcA, GtaB and UgtP catalyse three consecutive steps in Glc2-DAG
  synthesis (see genes/BACSU/pgcA review, PMID:15640167).

### Reactions and GO terms

UniProt CATALYTIC ACTIVITY (ECO:0000269 PubMed:9720862):

1. RHEA:17285 (DAG + UDP-Glc -> beta-MGlcDAG), EC 2.4.1.336 (no EC on the UniProt
   line; ENZYME 2.4.1.336 "monoglucosyldiacylglycerol synthase" has exactly this
   reaction).
2. RHEA:39031 (beta-MGlcDAG + UDP-Glc -> beta-Glc(1->6)beta-Glc-DAG), EC 2.4.1.315.
3. RHEA:39027 (Glc2-DAG -> Glc3-DAG), EC 2.4.1.315.

ENZYME 2.4.1.315 "diglucosyl diacylglycerol synthase (1,6-linking)" lists two
reactions, RHEA:39031 and RHEA:39027.

GO has only the alpha-anomer analogues: GO:0047228 1,2-diacylglycerol
3-glucosyltransferase activity is defined by RHEA:47612 (alpha-glucoside product,
EC 2.4.1.337), and GO:0047257 diglucosyl diacylglycerol synthase activity is the
alpha-(1->2) EC 2.4.1.208 reaction. All three GOA rows on GO:0047228 (IDA, IBA, IEA)
therefore assert the wrong anomer for UgtP. The PAINT node (PTN001842452,
Bacillales, seeds UgtP itself and S. aureus YpfP Q2FZP7) is correctly placed: both
seeds are beta-processive enzymes. The node placement is sound; the problem is the
term the seeds were annotated with (TERM_SCOPING_PROBLEM).

### Decision: two terms, not one processive term

- GO molecular-function terms describe reactions; processivity is a property of the
  enzyme acting repeatedly, not a distinct reaction.
- The two steps are separate EC classes (2.4.1.336 and 2.4.1.315), and the first
  step exists alone in other organisms: the ENZYME comment for 2.4.1.336 notes the
  cyanobacterial GT2 monoglucosyldiacylglycerol synthases that make the
  galactolipid precursor, which do not extend the chain.
- GO already splits the alpha-series the same way (GO:0047228 first step,
  GO:0047257 second step).
- So: term 1 "1,2-diacylglycerol 3-beta-glucosyltransferase activity", exactMatch
  RHEA:17285 and EC:2.4.1.336, sibling of GO:0047228 under GO:0035251. Term 2
  "glucosyl-diacylglycerol beta-1,6-glucosyltransferase activity", exactMatch
  RHEA:39031; EC:2.4.1.315 is broader (it also covers the RHEA:39027 extension) and
  is recorded as skos:broadMatch. A further extension term (or broadening term 2
  to "beta-glucosyl-diacylglycerol beta-1,6-glucosyltransferase", any beta-1,6
  glucosyl-DAG acceptor) is left as a question for GO editors.
- Parent check (go-edit.obo snapshot): GO:0035251 UDP-glucosyltransferase activity
  is_a GO:0008194 and GO:0046527; GO:0047228 is_a GO:0035251.

### Other rows

- GO:0009246 enterobacterial common antigen biosynthetic process (IEA, UniPathway
  UPA00894): wrong for a Gram-positive; the same UPA00894 -> GO:0009246 output was
  recorded on genes/BACSU/pgcA with a source defect, and the same treatment is used
  here (MODIFY to GO:0009247 plus a UniProt source defect, PROBABLE). The
  unipathway2go file is not published under current.geneontology.org external2go
  (checked 2026-12-14), so the mapping itself was not inspected.
- GO:0005515 protein binding (IPI, FtsZ): REMOVE per the protein-binding policy;
  the FtsZ interaction is recorded in the description and questions.
- GO:0070395 LTA biosynthetic process: UgtP makes the glycolipid anchor that is
  built into LTA, so it contributes part of the product; kept as non-core.

### Gap check: GO terms for RHEA:17285 and RHEA:39031

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Queries (`grep -c -i -E`):

| query | hits |
|---|---|
| `RHEA:17285` | 0 |
| `RHEA:1728[67]` | 0 |
| `EC:2.4.1.336` | 0 |
| `RHEA:39031` | 0 |
| `RHEA:3903[23]` | 0 |
| `RHEA:39027` | 0 |
| `EC:2.4.1.315` | 0 |
| `beta-glucosyl.*diacylglycerol\|diacylglycerol.*beta-glucosyl\|3-beta-glucosyltransferase\|3-beta-D-glucosyl` | 21, none diacylglycerol terms (sterol, glucan, saponin, fatty-acid 3-beta-glucosyltransferases) |
| `beta-1,6-glucosyltransferase\|\(1->6\).*diacylglycerol\|1,6-linking` | 0 |
| `monoglucosyldiacylglycerol` | 0 |
| POSITIVE CONTROL `RHEA:47612` (alpha analogue) | 2 (def and xref of GO:0047228) |

Conclusion: no GO term exists for either beta reaction.

## 2026-12-14 revision (PR review)

- GO:0016757 glycosyltransferase activity (IEA, InterPro IPR001296): changed from
  KEEP_AS_NON_CORE to TOO_GENERAL. GO:0016758 hexosyltransferase activity, which
  is_a GO:0016757, is asserted and kept in the same review.
- GO:0016758 and GO:0008194 (ARBA): stay KEEP_AS_NON_CORE; reasons now say they sit
  at the sugar (hexose) and donor (UDP-sugar) level and are as precise as the ARBA
  rule allows.
