# selU (P33667, b0503, ybbB, mnmH) notes

## 2026-12-08 review session

No provider deep research was run (no keys in this session). Sources: the cached
primary papers (PMID:22983156 full text; PMID:14594807, PMID:24971911 and
PMID:29862510 abstract only) and the UniProt record.

### Function
- SelU is the tRNA 2-selenouridine synthase: it replaces the 2-thio sulfur of
  mnm5s2U34 (and cmnm5s2U34) in tRNA(Lys), tRNA(Glu) and tRNA(Gln) with selenium
  from selenophosphate [source: PMID:14594807 "ybbB is required in vivo for the specific substitution of selenium for sulfur in 2-thiouridine residues in E. coli tRNA"].
- The same enzyme geranylates the 2-thio sulfur with geranyl diphosphate, and
  geranylated tRNA is present in vivo and absent from selU mutants
  [source: PMID:22983156 "thus confirming that SelU geranylates tRNA containing (c)mnm5s2U using geranyl pyrophosphate as co-substrate"].
- In vitro, selenation proceeds through the S-geranyl intermediate: geranylation
  (RHEA:14085) then selenation of geS2U (RHEA:60172, RHEA:60176); no direct
  S2U to Se2U replacement without geranyl diphosphate
  [source: PMID:29862510 "No 'direct' S2U-RNA→Se2U-RNA replacement is observed in the presence of SelU/SePO33- only"].
- UniProt kinetics (PMID:29862510): kcat 0.00014 min-1 for geranylation and
  0.53 min-1 for selenation; the geranylation step is very slow in vitro, which
  is worth noting but does not undercut the in vivo SelU-dependent geranylated
  tRNA.
- PMID:24971911 is a chemical (non-enzymatic) model of S2U to geS2U to Se2U per its
  abstract; the EXP row citing it is deferred to the curator, who read the full text.

### GO term gap (RHEA:14085)
- go-edit.obo on master (fetched 2026-12-08): no term with RHEA:14085; no term name
  mentions geranylation of tRNA or of 2-thiouridine. GO:0043828 tRNA
  2-selenouridine synthase activity carries RHEA:42716 (the overall reaction) and
  its text definition still gives the older equation without geranyl diphosphate.
- Proposed "tRNA 2-thiouridine geranyltransferase activity", parent GO:0004659
  prenyltransferase activity (geranyl is a C10 prenyl group; GO:0004659 is_a
  GO:0016765, the broader term named in the RHEA staging row).
