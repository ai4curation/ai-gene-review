# mut-15 (Q22061) review notes

Accession: UniProt has two unreviewed entries for T01C3.8: Q22061 (isoform a, 541 aa) and
E1B6U1 (isoform b, 472 aa). Q22061 is the longer canonical isoform and the one that
carries the GOA annotation (mutator focus IDA), so it is used here. E1B6U1 has no GO
annotations.

Deep research: falcon timed out (exit 137) and perplexity-lite is unavailable. No
deep-research file was generated.

## Key facts with provenance
- MUT-15 is also called RDE-5 [source: PMID:25635455 "MUT-15/RDE-5"].
- MUT-15 has no sequence-detectable domain, but structure-based search assigns two tandem
  RecA-like domains [source: file:worm/mut-15/mut-15-hypotheses/kgap-mut15-fold-and-activity/openscientist.md "sequence methods and a false statement about the protein"]. An earlier version of this note
  asserted "no recognizable domains" on the strength of [source: PMID:30036386 "two proteins of unknown function, RDE-2 and MUT-15"]; that quote speaks to unknown function, not to domain content, and
  the claim itself is superseded. See the 2026-12-23 entry below.
- It is recruited by MUT-16 [source: PMID:30036386 "MUT-2, MUT-14, and MUT-15 likely interact directly with MUT-16"].
- It recruits the RDE-8 and NYN nucleases [source: PMID:30036386 "Since MUT-15 recruits NYN-1, NYN-2 and RDE-8"] [source: PMID:30036386 "Localization of RDE-8 and NYN-1 to Mutator foci requires both mut-16 and mut-15."].
- It is needed for RDE-8 to engage target mRNA [PMID:25635455].
- Secondary siRNAs are lost in mut-15 mutants [PMID:30036386].

## Decisions
- Mutator focus IDA: ACCEPT.
- NEW siRNA processing (scaffold case). Comparator check: MUT-16 and RDE-2 carry it.
- No MF asserted. A knowledge gap is recorded for its unknown molecular activity.

## 2026-12-23 - OpenScientist fold-and-activity run (kgap-mut15-fold-and-activity)

The run refuted the seed premise that MUT-15 is featureless. It is 72.8% ordered and built from
two tandem RecA-like domains in the canonical SF2 arrangement, RecA1 ~48-285 and RecA2 ~327-517,
matching DEAD-box helicase cores at TM 0.67-0.77; CATH already holds both segments in superfamily
3.40.50.300. Sequence methods see nothing, which is why this file recorded "no recognizable
domains" [source: file:worm/mut-15/mut-15-hypotheses/kgap-mut15-fold-and-activity/openscientist.md "sequence methods and a false statement about the protein"].

The fold carries none of the chemistry. Walker A is absent in even its loosest form
[source: file:worm/mut-15/mut-15-hypotheses/kgap-mut15-fold-and-activity/openscientist.md "minimal relaxed form `GK[ST]`, which occurs zero times anywhere in the protein"], and so are the
others [source: file:worm/mut-15/mut-15-hypotheses/kgap-mut15-fold-and-activity/openscientist.md "Motif II (DEAD) is absent, as is the relaxed DExD/H pattern"]. MUT-15 is therefore a
pseudohelicase, and helicase, RNA helicase and ATP binding terms are excluded rather than merely
unsupported. This is a standing over-annotation risk: any pipeline keyed on a DEAD-box RecA fold
will propose exactly those terms.

Direct NYN-1 and MUT-16 interfaces, and the claim that MUT-15 binding licenses RDE-8 catalysis,
come from a 2026 reconstitution preprint (Busetto et al., DOI 10.64898/2026.09.04.749402) with no
PMID, no PDB deposition and no IMEx curation. They are recorded as leads only; no annotation
action rests on them. RNA binding is untested rather than refuted.

The run's decision table also raises two leads outside this gap's aspect, and they were
considered and left out of the review deliberately. GO:0035194 regulatory ncRNA-mediated
post-transcriptional gene silencing (BP, offered as an IMP lead) rests on the same RNAi and
22G-siRNA requirement that the existing NEW GO:0030422 siRNA processing row already carries,
so adding it would be redundant rather than new coverage. A GO:0032991 protein-containing
complex term, or a CPUG/Mutator-complex child, is marked "Consider" on the strength of
MUT-15 being a stoichiometric subunit of the reconstituted five-subunit complex - but that
stoichiometry comes from the same unreviewed preprint as the interface claims, so it is held
back for the same reason. This gap is MF_DARK, so neither belongs in its boundary either way.
