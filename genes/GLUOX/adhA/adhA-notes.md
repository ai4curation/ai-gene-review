# adhA (O05542, GOX1068, Gluconobacter oxydans 621H) notes

## Session 2026-12-17: new review, RHEA:26442 backing

### Backer choice

The staged SSSOM comment for RHEA:26442 names Q47945 (ADHB_GLUOX). That entry
is AdhB, the triheme cytochrome c subunit II of the membrane alcohol
dehydrogenase complex, not the catalytic subunit. UniProt query
`rhea:26442 AND reviewed:true` (2026-12-17) returns 7 entries: AdhB from
G. oxydans (Q47945), Gluconacetobacter polyoxogenes (P0A388) and
Komagataeibacter europaeus (P0A389), and AdhA from G. oxydans (O05542),
Acetobacter aceti (P18278), G. polyoxogenes (P28036) and K. europaeus (Q44002).
Only O05542 carries the CATALYTIC ACTIVITY line with experimental evidence
(ECO:0000269, PubMed 7592433, 8617755, 9878716); the other three AdhA entries
carry it by similarity to O05542 (ECO:0000250). O05542 is the dehydrogenase
subunit, binds PQQ and one heme c, and has a cryo-EM structure (PDB 8GY2), so it
is the backer used here. The isolated subunit II has no enzyme activity
[source: PMID:8617755 "Subunit II was a triheme cytochrome c and had no enzyme activity"], which is a further reason not to back the term with AdhB.

### Deep research

`just deep-research GLUOX adhA --provider perplexity` failed on 2026-12-17
("All providers failed"). `--provider asta` ran but returned 20 papers unrelated
to the gene (genome-annotation and database papers; apparently retrieved on the
template text), so the output was discarded and no deep-research file is kept.
This review is built from the UniProt record (fetched 2026-12-17) and the cited
primary papers, all abstract-only in the cache.

### Biology

- AdhA is the dehydrogenase subunit (subunit I) of the three-subunit membrane
  ADH of acetic acid bacteria (AdhA, AdhB, AdhS) [source: PMID:9055427 "the genes adhA, encoding the 72-kDa dehydrogenase, adhB, encoding the 44-kDa cytochrome c-553 (a CO-binding cytochrome c), and adhS, encoding a 15-kDa protein, were cloned"].
- Role in respiration: [source: PMID:8617755 "Alcohol dehydrogenase (ADH) of acetic acid bacteria functions as the primary dehydrogenase of the ethanol oxidase respiratory chain, where it donates electrons to ubiquinone."]
- Division of labour between subunits: [source: PMID:8617755 "The subunit I/III complex, probably subunit I, contained 1 mol each of pyrroloquinoline quinone and heme c and exhibited significant ferricyanide reductase, but no Q1 reductase activities."] Subunit II restores ubiquinone reduction and carries the
  ubiquinone-binding site [source: PMID:8617755 "indicating that subunit II has a ubiquinone-binding site"]. So AdhA alone oxidises ethanol with an artificial
  acceptor; the ethanol:ubiquinone reaction (RHEA:26442) is a property of the
  AdhA-AdhB(-AdhS) complex, with AdhA providing the PQQ active site.
- Genetic evidence that the complex supports the ethanol oxidase chain:
  [source: PMID:1646200 "Ethanol oxidase activity, lacking in G. suboxydans subsp. alpha, was entirely restored by reconstituting alcohol dehydrogenase purified from G. suboxydans to the membranes of G. suboxydans subsp. alpha"].
- Second activity, ubiquinol oxidation, at a separate site in the complex
  [source: PMID:9878716 "ADH of acetic acid bacteria, which has ubiquinone reduction activity, was shown to have a novel ubiquinol oxidation activity"]; not
  detectable in isolated subunits [source: PMID:9878716 "No activity could be detected in the isolated subunit II or subunit I/III complex, but activity was detectable in the reconstituted ADH complex."]. Not modelled as a separate core function
  here (the electron entry is on AdhB); noted as a question.
- A tightly bound quinone in the complex [source: PMID:18838797 "ADH has a high-affinity Q binding site (QH) besides low-affinity Q reduction and QH2 oxidation sites"].
- UniProt CATALYTIC ACTIVITY: `Reaction=ethanol + a ubiquinone = a ubiquinol +
  acetaldehyde; Xref=Rhea:RHEA:26442`, EC 1.1.5.5, ECO:0000269 (3 papers). No
  PhysiologicalDirection line; the definition follows RHEA left to right, which
  is also the physiological direction (ethanol oxidation).
- Cofactors: PQQ and covalent heme c (ECO:0000269 PMID:8617755); Ca2+ by
  similarity (ECO:0000250 Q8GR64, ECO:0000305 PMID:8617755).
- Location: UniProt SUBCELLULAR LOCATION "Cell membrane; Peripheral membrane
  protein; Periplasmic side" (ECO:0000305). Experimentally cleaved signal
  peptide 1-34 (ECO:0000269 PMID:9055427). The complex is membrane-bound
  [source: PMID:7592433 "Alcohol dehydrogenase (ADH) of acetic acid bacteria is a membrane-bound quinohemoprotein-cytochrome c complex involved in vinegar production."].
- ENZYME EC 1.1.5.5 (alcohol dehydrogenase (quinone)): "Only described in acetic
  acid bacteria where it is involved in acetic acid production"; "Electron
  acceptor is membrane ubiquinone"; "The enzyme has two additional subunits, one
  of which contains three molecules of heme c." (ExPASy, fetched 2026-12-17).

### Related reviews checked

- genes/GLUOX/gdh (membrane PQQ glucose dehydrogenase, GO:0008876, the existing
  EC 1.1.5.2 sibling under GO:0016901): GO:0016020 membrane was MODIFIED to
  GO:0005886 plasma membrane; GO:0030288 periplasmic space ACCEPTED. I follow
  both. The gdh review recorded a located_in vs is_active_in qualifier defect on
  IPR001479 for the integral Gcd; AdhA is a peripheral protein on the periplasmic
  side, so located_in the periplasmic space is correct here and no qualifier
  defect is recorded.
- genes/PSEPK/pedE, pedH, genes/METFB/xoxF, genes/VARPD/VPARA_00790 (soluble PQQ
  ADH/MDH with cytochrome c acceptor, GO:0052934/GO:0052933): those remove
  GO:0016020 membrane for soluble periplasmic enzymes. AdhA is genuinely
  membrane-bound, so here the membrane claim is true and is refined rather than
  removed. Heme binding: pedE REMOVED GO:0020037 because PedE lacks a heme domain;
  AdhA has a C-terminal cytochrome c domain with experimentally shown covalent
  heme c, so it is kept.

### GOA rows (8) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005509 calcium ion binding | IEA IPR017512 | KEEP_AS_NON_CORE (PQQ-site Ca2+, by similarity) |
| GO:0005886 plasma membrane | IEA SubCell | ACCEPT |
| GO:0009055 electron transfer activity | IEA IPR009056/IPR036909 | ACCEPT, core (revised 2026-12-18: AdhA's own subunit-level activity, since the ethanol:ubiquinone reaction needs AdhB) |
| GO:0016020 membrane | IEA IPR017512 | MODIFY -> GO:0005886 |
| GO:0016491 oxidoreductase activity | IEA ARBA00028747 | KEEP_AS_NON_CORE (ARBA-only; precedent ugtP/purP) |
| GO:0016614 oxidoreductase activity, CH-OH donors | IEA IPR017512 | MODIFY -> NTR alcohol dehydrogenase (quinone) activity |
| GO:0020037 heme binding | IEA IPR009056/IPR036909 | KEEP_AS_NON_CORE |
| GO:0030288 outer membrane-bounded periplasmic space | IEA IPR001479 | ACCEPT |

NEW: GO:0070968 pyrroloquinoline quinone binding (IDA, PMID:8617755; PQQ
cofactor shown in subunit I); GO:0006068 ethanol catabolic process (IC, from the
ethanol-oxidising activity). Checked in go-edit.obo: GO:0006069 ethanol
oxidation is obsolete; GO:0006068 ethanol catabolic process (has_primary_input
ethanol) is current and is used instead. GO:0019646 aerobic electron transport
chain was considered for the respiratory role but not added (the electron entry
into the quinone pool is made with AdhB; left as a question).

InterPro2GO lines verified in `rules/arba/_interpro2go.txt`: IPR017512 ->
GO:0005509, GO:0016614, GO:0016020; IPR009056/IPR036909 -> GO:0009055,
GO:0020037; IPR001479 -> GO:0030288. None is wrong for AdhA, so no source defect.

### Gap check: is there a GO term for RHEA:26442?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every `[Term]`
stanza (stanza-aware Python grep; obo-grep.pl not installed).

| query | hits |
|---|---|
| `RHEA:2644[2-5]\b` (RHEA:26442 and its directional children) | 0 |
| `EC:1\.1\.5\.5\b` | 0 |
| `alcohol dehydrogenase \(quinone\)` | 0 |
| `ethanol \+ (a )?ubiquinone` | 0 |
| `PQQ alcohol\|PQQ-dependent (ADH\|alcohol)` | 1 (GO:0052934 alcohol dehydrogenase (cytochrome c) activity, EC 1.1.2.8, different acceptor) |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |
| control `EC:1\.2\.5\.2\b` | 1 (GO:0047113) |
| control `RHEA:51020\b` | 1 (GO:0052934) |
| siblings `^is_a: GO:0016901\b` | 10, incl. GO:0008876 glucose dehydrogenase (PQQ, quinone) activity, GO:0004368, GO:0008924 |

Conclusion: no GO term for ethanol:ubiquinone oxidoreductase (EC 1.1.5.5).
GO:0004022 is the NAD+ enzyme and GO:0052934/GO:0052933 use cytochrome c.
GO:0016901 (EC 1.1.5.-, "oxidoreductase activity, acting on the CH-OH group of
donors, quinone or similar compound as acceptor", is_a GO:0016614) is the parent;
its existing children are the per-substrate quinone dehydrogenases, so the new
term goes beside GO:0008876.

### Proposal

`alcohol dehydrogenase (quinone) activity`, parent GO:0016901, exactMatch
RHEA:26442 and EC:1.1.5.5. Matches the SSSOM staging comment for RHEA:26442
(projects/RHEA/rhea2go.sssom.yaml). Rhea and UniProt both name the acceptor "a
ubiquinone" (Rhea generic compound RHEA-COMP:9565/9566); EC names it ubiquinone.
The name follows the EC name and the GO "(quinone)" acceptor pattern
(GO:0047113, GO:0008924). The term describes the complex activity; AdhA carries
the PQQ active site and enables it as part of the complex.

## Revision 2026-12-18 (PR review)

The ethanol:ubiquinone reaction (RHEA:26442) belongs to the AdhA-AdhB complex:
the subunit I/III complex has no Q1 reductase activity and the ubiquinone site
is in AdhB [source: PMID:8617755 "exhibited significant ferricyanide reductase, but no Q1 reductase activities"]. The core function for the proposed term now says
AdhA contributes to it, GO:0009055 electron transfer activity is accepted as
AdhA's subunit-level core function, and a suggested question asks for a
proposed contributes_to slot in the schema.
