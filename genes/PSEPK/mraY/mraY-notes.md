# mraY (Q88N79, PP_1334) — Pseudomonas putida KT2440

## Identity
- UniProt: Q88N79 (MRAY_PSEPK), Reviewed/Swiss-Prot.
- Gene: mraY; OrderedLocusNames=PP_1334.
- Product: Phospho-N-acetylmuramoyl-pentapeptide-transferase; EC 2.7.8.13.
- AltName: UDP-MurNAc-pentapeptide phosphotransferase.
- 360 AA; integral membrane protein (10 predicted transmembrane helices).
- Evidence level PE 3 (inferred from homology); annotations largely UniRule/IEA (HAMAP-Rule:MF_00038).
- Family: glycosyltransferase 4 family, MraY subfamily [source: file:PSEPK/mraY/mraY-uniprot.txt "Belongs to the glycosyltransferase 4 family. MraY subfamily."] (UniProt).

## FUNCTION
MraY catalyzes the first committed, lipid-linked (membrane) step of peptidoglycan
biosynthesis: transfer of the phospho-MurNAc-pentapeptide moiety from the soluble
nucleotide precursor UDP-MurNAc-pentapeptide onto the membrane lipid carrier
undecaprenyl phosphate (bactoprenyl phosphate), generating lipid I and releasing UMP.
[source: file:PSEPK/mraY/mraY-uniprot.txt "Catalyzes the initial step of the lipid cycle reactions in the biosynthesis of the cell wall peptidoglycan: transfers peptidoglycan precursor phospho-MurNAc-pentapeptide from UDP-MurNAc-pentapeptide onto the lipid carrier undecaprenyl phosphate, yielding undecaprenyl-pyrophosphoryl-MurNAc-pentapeptide, known as lipid I."] (UniProt)

This is the committed entry point to the membrane-associated ("lipid cycle") stage of
PG synthesis; lipid I is subsequently converted to lipid II by MurG and flipped across
the inner membrane for transglycosylation/transpeptidation.

## CATALYTIC ACTIVITY
UDP-N-acetyl-alpha-D-muramoyl-L-alanyl-gamma-D-glutamyl-meso-2,6-diaminopimeloyl-D-alanyl-D-alanine
+ di-trans,octa-cis-undecaprenyl phosphate = di-trans,octa-cis-undecaprenyl diphospho-N-acetyl-
MurNAc-pentapeptide + UMP. EC=2.7.8.13; Rhea:RHEA:28386.
[source: file:PSEPK/mraY/mraY-uniprot.txt "EC=2.7.8.13"] (UniProt) [source: file:PSEPK/mraY/mraY-uniprot.txt "Xref=Rhea:RHEA:28386"] (UniProt)

## COFACTOR
Mg(2+)-dependent transferase. [source: file:PSEPK/mraY/mraY-uniprot.txt "Name=Mg(2+); Xref=ChEBI:CHEBI:18420;"] (UniProt)
Note: "metal ion binding" (GO:0046872) and "magnesium ion binding" are broad relative to
the specific transferase activity; magnesium is a catalytic cofactor, not the core MF.

## PATHWAY
Cell wall biogenesis; peptidoglycan biosynthesis. [source: file:PSEPK/mraY/mraY-uniprot.txt "PATHWAY: Cell wall biogenesis; peptidoglycan biosynthesis."] (UniProt)
UniPathway: UPA00219.

## SUBCELLULAR LOCATION
Cell inner membrane (plasma membrane); multi-pass / polytopic membrane protein.
[source: file:PSEPK/mraY/mraY-uniprot.txt "SUBCELLULAR LOCATION: Cell inner membrane"] (UniProt) [source: file:PSEPK/mraY/mraY-uniprot.txt "Multi-pass membrane protein"] (UniProt)
Ten predicted transmembrane helices (FT TRANSMEM 25..45 through 338..358).

## Annotation-review reasoning
- Core MF: GO:0008963 phospho-N-acetylmuramoyl-pentapeptide-transferase activity — ACCEPT (exact EC 2.7.8.13 reaction).
- GO:0051992 (the Rhea-mapped undecaprenyl-phosphate transferase activity, RHEA:28386) is the same reaction described at substrate level — ACCEPT as a precise (equivalent) MF.
- GO:0016780 phosphotransferase activity, for other substituted phosphate groups — broad parent of GO:0008963; MARK_AS_OVER_ANNOTATED.
- GO:0009252 peptidoglycan biosynthetic process — ACCEPT (core BP, matches PATHWAY).
- GO:0071555 cell wall organization — ACCEPT (broad but correct BP; UniProtKB-KW Cell wall biogenesis/degradation).
- GO:0044038 cell wall macromolecule biosynthetic process — correct but is a broad TreeGrafter parent; KEEP_AS_NON_CORE (peptidoglycan biosynthetic process is the precise term).
- GO:0005886 plasma membrane — ACCEPT (matches Cell inner membrane location).
- GO:0016020 membrane — broad parent of plasma membrane; MARK_AS_OVER_ANNOTATED.
- No "metal ion binding"/"magnesium ion binding" GO annotations are present in this GOA, only the Mg2+ KW/COFACTOR; no removal needed for those terms.

## References
- [PMID:12534463] Nelson et al. 2002, Environ Microbiol — KT2440 genome sequence (source of the sequence; no functional MraY characterization).

## 2026-11-17 — review revisited for the peptidoglycan precursor module

The "Annotation-review reasoning" list above is superseded on three rows; it is
kept as the original journal entry rather than rewritten.

- **GO:0008963 is no longer the core MF, and is no longer ACCEPT.** The term's name
  is stem-generic (EC 2.7.8.13) but its definition is the L-lysine pentapeptide
  reaction (RHEA:21920), and the meso-diaminopimelate reaction KT2440 performs is
  the *sibling* GO:0051992 (RHEA:28386), not a parent or child of it. The row is
  therefore MODIFYed laterally to GO:0051992, which is the accepted core function.
  KT2440 MurE inserts meso-diaminopimelate, and unlike MurF this enzyme has no
  cross-species evidence of accepting either stem form, so the correction is made
  rather than the row kept as a tolerated side activity.
- **GO:0016780 is TOO_GENERAL, not MARK_AS_OVER_ANNOTATED.** It is a true is_a
  parent of the accepted GO:0051992 and the glycosyltransferase family 4 signature
  behind it is genuinely present; it is uninformative, not over-annotated.
- **GO:0016020 is MODIFY to GO:0005886** for the same reason the E. coli ortholog is:
  the specific inner-membrane location is known and already annotated.

The same standard was applied across the module's genes: an entailed generic parent
becomes TOO_GENERAL, a correct-but-general or wrong-stem term becomes MODIFY with the
term the gene already carries, and the other-stem row is kept only where that
organism's enzyme is shown to use both forms (MurF).
