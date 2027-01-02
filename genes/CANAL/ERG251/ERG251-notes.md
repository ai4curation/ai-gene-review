# ERG251 notes

ERG251 is the second Candida albicans member of PTHR11863. Unlike ERG25, it is
not represented in the frozen PTHR11863 entries CSV, but the current UniProt
record carries `DR   PANTHER; PTHR11863; STEROL DESATURASE; 1.`.

Key cached papers:

- Li et al. 2023 identified CZ66 as an inhibitor that points to Erg251 as the
  C-4 sterol methyl oxidase responsible for 14-methylsterol production under
  fluconazole stress [source: PMID:36475771 "The mechanism of action of CZ66 is targeting the C-4 sterol methyl oxidase, encoded by the ERG251 gene"].
- Todd et al. 2024 found recurrent ERG251 mutations during fluconazole
  adaptation and showed that ERG251 disruption changes sterol composition and
  has pleiotropic effects on azole susceptibility, filamentation and stress
  responses [source: PMID:39078851 "The altered sterol composition of the ERG251 mutants had pleiotropic effects on transcription, filamentation, and stress responses"].

Re-review notes:

- Accepted PTN000221246 and PTN000933387 for SMO activity, ER membrane and
  ergosterol biosynthesis.
- Marked the plasma-membrane IDA over-annotated because it rests on a broad
  high-throughput membrane fraction, while Erg251-GFP colocalizes with ER.
- Kept cellular response to xenobiotic stimulus as a non-core sterol phenotype
  under azole stress.
- Marked calcineurin-mediated signaling as over-annotated because the cached
  2024 study supports downstream stress pleiotropy, not a direct role for
  Erg251 in calcineurin signaling.
