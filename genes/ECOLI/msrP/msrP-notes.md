# msrP (P76342, b1971, yedY) notes

## 2026-12-08 review session

No provider deep research was run (no keys in this session). Sources: PMID:26641313
(full text), PMID:15355966, PMID:16042411, PMID:17218314 (abstracts) and the UniProt
record.

### Function
- MsrP is the periplasmic Mo-molybdopterin catalytic subunit of the MsrPQ
  methionine sulfoxide reductase; MsrQ (YedZ) is the inner-membrane heme b
  partner that takes electrons from the quinone pool
  [source: PMID:26641313 "Electrons for reduction are provided by the quinone (Q) pool of the respiratory chain through MsrQ, the IM heme b-containing partner of MsrP."].
- Non-stereospecific: reduces both R- and S-Met-O
  [source: PMID:26641313 "Thus, MsrP is a new type of Msr with no stereospecificity."].
  UniProt kinetics: kcat 168 s-1 (R) and 36 s-1 (S) with free Met-O diastereomers.
- Repairs oxidised periplasmic proteins such as SurA and Pal after HOCl stress;
  induced by HOCl via YedVW, not by H2O2 [PMID:26641313].
- In vitro assays used reduced benzyl viologen as electron donor, so the MsrQ heme
  to MsrP electron transfer is part of the model rather than assayed in this paper;
  hence the heme-donor oxidoreductase row is marked over-annotated.
- Exported by Tat (also Sec) [source: PMID:16042411 "twin arginine leader sequence for export to the periplasm"].

### GO term gaps (RHEA:51296, RHEA:51292)
- go-edit.obo on master (fetched 2026-12-08): no term carries RHEA:51296 or
  RHEA:51292. The peptide-Met-O reductase terms are thioredoxin-specific:
  GO:0008113 (S, RHEA:14217, EC 1.8.4.11) and GO:0033743 (R, RHEA:24164, EC
  1.8.4.12), both under GO:0016671 (disulfide as acceptor). No quinone-linked Msr
  term exists.
- Proposed "peptide-methionine (R)-S-oxide reductase (quinone) activity" and
  "peptide-methionine (S)-S-oxide reductase (quinone) activity", both under
  GO:0016672 oxidoreductase activity, acting on a sulfur group of donors, quinone
  or similar compound as acceptor (EC 1.8.5.-, as in UniProt), with GO:0140096
  catalytic activity, acting on a protein as second parent.
- The quinol is oxidised by MsrQ, not MsrP, so the RHEA reactions describe the
  MsrPQ complex; UniProt attaches them to MsrP as catalytic subunit.
