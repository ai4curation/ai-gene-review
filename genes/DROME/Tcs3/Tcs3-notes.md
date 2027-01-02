# Tcs3 (Q9VV41) review notes

## Identity
- Kae1/OSGEP ortholog (CG4933), catalytic subunit of KEOPS; EC 2.3.1.234 (RHEA:37059).

## Literature
- Nomenclature and complex [source: PMID:25629598 "Archaea and Eukarya use the KEOPS complex composed of Tcs3 (Kae1), Tcs5 (Bud32), Tcs6 (Pcc1) and Tcs7 (Cgi121) proteins"]
- KEOPS review [source: PMID:34614169 "The Kae1 subunit of KEOPS catalyzes the universal and essential tRNA modification N6-threonylcarbamoyl adenosine (t6A)"]
- Fly genetics: [source: PMID:26063805 "demonstrate, for the first time in a non-microbe, that Tcs3 is required for t(6)A synthesis"];
  [source: PMID:26063805 "We report that the t(6)A-modified form of tRNAi (Met) is the actual limiting factor."]
- Allelic series: [source: PMID:26516084 "kae1 hemizygous larvae exhibit decreases in t6A that correlate with allele strength"];
  complementation [source: PMID:26516084 "the two KEOPS components Drosophila kae1 and bud32 both conferred substantial rescue"]

## Decisions
- Core MF GO:0061711 (own catalytic activity), BP GO:0002949, complex GO:0000408, cytoplasm.
- acyltransferase IEA MODIFY to GO:0061711; translational fidelity and initiation kept non-core.
- Shared KEOPS decisions applied identically across Tcs3/Tcs5/Tcs6 (complex ACCEPT, fidelity NAS non-core).

## Deep research (falcon) additions
- [source: file:DROME/Tcs3/Tcs3-deep-research-falcon.md "Tcs3 is the catalytic Kae1-family component of the tRNA threonylcarbamoyladenosine (t⁶A) biosynthesis pathway."]
- Reports fly KEOPS = Tcs3/Kae1, Bud32/Prpk (CG10673), Pcc1 (CG42498, Tcs6); no conserved fly Cgi121 ortholog; strong kae1 alleles reduce bulk t6A ~40%. No change to decisions.
