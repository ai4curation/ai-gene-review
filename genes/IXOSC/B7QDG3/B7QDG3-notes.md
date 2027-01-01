# NNRE / B7QDG3 manual review notes

`just deep-research IXOSC B7QDG3 --provider perplexity` failed because the
local deep-research wrapper reported `Provider 'perplexity' not available`;
the wrapper only listed `claude_code`, which this VectorBase lane is not using
for a sub-worker.

UniProt names B7QDG3 as the reviewed Ixodes scapularis NAD(P)HX epimerase and
cross-references HAMAP MF_01966, PANTHER PTHR13232 and PTHR13232:SF10
[source: file:IXOSC/B7QDG3/B7QDG3-uniprot.txt "HAMAP; MF_01966; NADHX_epimerase; 1."],
[source: file:IXOSC/B7QDG3/B7QDG3-uniprot.txt "PANTHER; PTHR13232:SF10; NAD(P)H-HYDRATE EPIMERASE; 1."].
The functional CC lines are HAMAP MF_03159 consequents that identify the
protein as the enzyme interconverting (6R)- and (6S)-NADHX or NADPHX.

The related B7PBI5/NNRD review covers the paired ATP-dependent
NAD(P)H-hydrate dehydratase in Ixodes. B7QDG3/NNRE supplies the complementary
epimerase step, which lets the S-specific dehydratase repair both R and S
hydrated forms of NADH and NADPH.

QuickGO term-id checks for GO:0110051 on 2026-12-10 found metabolite repair
rows for the human NAXE epimerase Q8NCW5 and mouse Naxe epimerase Q8K4Z3 but
not for the yeast NnrE epimerase P40165.

The mitochondrion IBA is less securely propagated than the epimerase activity:
the single mouse seed is in `PTHR13232:SF11`, 17 steps below the Eukaryota
PAINT node and outside the `PTHR13232:SF10` clade that contains B7QDG3. The
B7QDG3 UniProt record has no `CC SUBCELLULAR LOCATION` line and no
`Mitochondrion` keyword, so the Ixodes mitochondrial rows rest on the single
mouse PAINT seed rather than a second UniProt location line. The N-terminal 48
residues before the YjeF_N domain are a candidate region to test for a
mitochondrial targeting signal.

The main primary literature is Marbaix et al. 2011, which identified mammalian
Carkd and yeast YKL151C as eukaryotic ATP-dependent dehydratases for S-NADHX
and S-NADPHX and showed that AIBP/YNL200C epimerizes the S and R forms of
NAD(P)HX [PMID:21994945].
