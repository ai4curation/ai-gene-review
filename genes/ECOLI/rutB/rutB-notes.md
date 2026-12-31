# rutB (P75897, b1011, ycdL) notes

## 2026-12-09 review session

Deep research: `just deep-research ECOLI rutB --provider perplexity` failed in this
session (no provider key; the deep-research client could not be resolved offline).
No provider file exists. The review rests on the cached primary papers
(PMID:16540542, PMID:20400551, abstracts only in the cache) and the UniProt record.

### Function
- The rut operon (rutA-G, b1012 operon) is needed to use pyrimidines as the sole
  nitrogen source: lesion strains "failed to use uridine or uracil as the sole nitrogen source"
  [PMID:16540542], and thymidine use also needs the operon [source: PMID:16540542 "could also grow on thymidine as the sole nitrogen source, whereas strains with lesions in the b1012 operon could not"].
  "Growth-yield experiments indicated that both nitrogens of uridine and thymidine were available." [PMID:16540542]
- RutA (with flavin reductase RutF) opens the uracil ring to ureidoacrylate. RutB
  is the amidohydrolase of the next step:
  "In vitro RutB cleaves ureidoacrylate hydrolytically to release 2 mol of ammonium, malonic semialdehyde, and carbon dioxide." [PMID:20400551]
  "Presumably the direct products are aminoacrylate and carbamate, both of which hydrolyze spontaneously." [PMID:20400551]
- Caveat on the in vivo substrate: "In vivo we postulate that RutB hydrolyzes the peracid of ureidoacrylate to yield the peracid of aminoacrylate." [PMID:20400551]
  The demonstrated activity is on ureidoacrylate itself; the peracid route is a
  hypothesis. Both forms are covered by an amidohydrolase term on the ureido group.
- "The RutA and RutB proteins are central: no spontaneous suppressors arise in strains lacking them." [PMID:20400551]
- UniProt (curated, ECO:0000269 PubMed:20400551) lists three catalytic activities:
  RHEA:42624 (EC 3.5.1.110; overall, NH4+ + CO2), RHEA:31603 (direct products
  aminoacrylate + carbamate; no EC on the line) and RHEA:42620 (EC 3.5.1.110;
  2-methyl substrate from thymine, overall).
- Isochorismatase-family cysteine hydrolase; UniProt FT ACT_SITE 24, 133, 166.

### GO term gap (RHEA:31603, RHEA:42620, RHEA:42624)
Searched go-ontology master `src/ontology/go-edit.obo` (copy of origin/master
1fa35227b, 2026-12-08) with a stanza-aware awk search (obo-grep.pl is not installed
in this session; script `stanza_grep.sh REGEX FILE` prints id/name of every
[Term] stanza whose text matches, case-insensitive):

| query | hits |
|---|---|
| `RHEA:31603` | none |
| `RHEA:42620` | none |
| `RHEA:42624` | none |
| `EC:3\.5\.1\.110` | none |
| `ureidoacrylate\|aminoacrylate` | GO:0052614 uracil oxygenase activity (RutA, product ureidoacrylate); GO:0047654 alliin lyase activity (2-aminoacrylate product) - neither is the RutB reaction |
| positive control `RHEA:31587` (RutA reaction) | GO:0052614 uracil oxygenase activity |

Conclusion: no GO term exists for the RutB reaction.

### One term or three
- The three RHEA reactions are one enzyme activity (EC 3.5.1.110): RHEA:31603 and
  RHEA:42624 are the same hydrolysis written with the direct carbamate product or
  with its spontaneous breakdown to NH4+ + CO2; RHEA:42620 is the same chemistry on
  the 2-methyl (thymine-derived) substrate.
- GO precedent in the same pathway: GO:0052614 uracil oxygenase activity (RutA) is
  one term with one RHEA exactMatch (RHEA:31587) whose definition adds "Can also use
  thymine as a substrate". So one proposed term, "ureidoacrylate amidohydrolase
  activity", parent GO:0016811, mapped exactMatch RHEA:31603 (the enzymatic step,
  direct product carbamate), closeMatch RHEA:42624 (overall reaction including the
  spontaneous carbamate breakdown; the EC-linked one in UniProt), narrowMatch
  RHEA:42620 (methyl-substituted substrate variant). (Mapping swapped 2026-12-09;
  see the revision below.)

### Annotation decisions
- GO:0016811 rows (IEA from HAMAP MF_00830/IPR019916; IDA from PMID:20400551): the
  evidence of each row identifies the ureidoacrylate reaction, so MODIFY to the NTR.
- uracil catabolic process (IEA, IDA, IMP): ACCEPT. pyrimidine nucleobase catabolic
  process (IMP): ACCEPT (covers the thymine branch too).
- nitrogen utilization (IEA, IDA, IMP): KEEP_AS_NON_CORE; RutB releases ring N as
  ammonium for nitrogen scavenging under NtrC control, but the term is the
  physiological program of which uracil catabolism is one part.

## 2026-12-09 revision after PR 8020 review

- GO:0016811 IEA row (MODIFY to the NTR): the reason now rests on the row's own
  sources, IPR019916 (RutB) and HAMAP MF_00830 (RutB). UniProt's SIMILARITY line
  places the protein in the RutB subfamily on MF_00830 (ECO:0000255
  HAMAP-Rule:MF_00830), and the record also matches NCBIfam TIGR03614 (RutB). The
  earlier reason cited the UniProt catalytic-activity lines, but the RHEA:31603 line
  carries ECO:0000269 from PMID:20400551, so it is experimental evidence belonging to
  the IDA row, not to an IEA. The IEA row now quotes the SIMILARITY line and the
  InterPro and HAMAP cross-references only.
- Proposed term mappings swapped: exactMatch RHEA:31603 (what the enzyme catalyses;
  PMID:20400551 "Presumably the direct products are aminoacrylate and carbamate, both
  of which hydrolyze spontaneously"), closeMatch RHEA:42624 (adds the non-enzymatic
  carbamate breakdown). The definition now leads with the RHEA:31603 equation and
  gives the overall reaction second. The suggested question now asks whether this
  split suits GO when UniProt pairs EC 3.5.1.110 with RHEA:42624.
- IDA GO:0016811 row: the UniProt quote now uses the RHEA:31603 line (ECO:0000269,
  PMID:20400551).
