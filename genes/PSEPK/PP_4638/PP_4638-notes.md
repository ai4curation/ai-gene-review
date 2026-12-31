# PP_4638 curation notes

## Evidence

The UniProt record transfers an MTHFR name and RHEA:19821 but Q88E30 is 495
residues long, has PF12225/IPR022026 at residues 378-461, and lacks the
IPR004620/TIGR00676 bacterial MetF signatures found in Q88D51
[source: file:PSEPK/PP_4638/PP_4638-uniprot.txt "InterPro; IPR022026; DUF5981."] [source: file:PSEPK/PP_4638/PP_4638-uniprot.txt "Pfam; PF12225; DUF5981; 1."].

The reproducible comparison finds only 26.50% identity over 200 aligned
residues between Q88E30 and Q88D51, versus 41.89% identity over 265 residues
between Q88D51 and experimentally characterized E. coli MetF
[source: file:PSEPK/PP_4638/PP_4638-bioinformatics/RESULTS.md "Current InterPro matches support an MTHFR-like FAD-linked catalytic domain in PP_4638"] [source: file:PSEPK/PP_4638/PP_4638-bioinformatics/RESULTS.md "They do not independently support the specific NADH-dependent GO:0106312 activity"].

Most importantly, PP_4638 had no significant phenotype across 101 KT2440
fitness experiments, while PP_4977 metF tracked metH at r = 0.96
[source: PMID:33534785 "which suggests that PP_4638 did not provide MTHFR activity in these growth conditions"]. The reverse-direction MTHFR paper concerns BAK65950.1, not
PP_4638, and is used only as a functional-diversity comparator
[source: PMID:40016375 "Type 4 MTHFRs constitute a distinct family of enzymes"].

The max3 OpenScientist gene report found no direct enzymatic or genetic
characterization of PP_4638 and explicitly leaves its physiological electron
donor unknown. Its stronger claims about canonical MTHFR chemistry,
methionine-pathway placement, cytosolic localization, an Fe-S center, exact
residues, and genomic or interaction-network coupling are inference-only (and
the sequence calculations were not saved as reproducible artifacts), so they
do not override the conservative review
[source: file:PSEPK/PP_4638/PP_4638-deep-research-openscientist.md "No direct experimental characterization of PP_4638 exists"].

The refreshed max3 pathway report independently holds PP_4638 as
candidate_uncertain and advises against MTHFR GO propagation. Its stronger
classification of the DUF5981 fusion as a regulatory-architecture MTHFR and
its unsaved 1,230-protein survey are not adopted
[source: file:projects/P_PUTIDA/deep-research/PSEPK__folate_one_carbon_interconversion__ppu00670-deep-research-openscientist.md "silently merge with metF or dismiss as noise"].

## Assessment

The evidence supports an FAD-binding MTHFR-like fold, not equivalence to MetF.
The NADH-specific activity is removed. The broad MTHFR activity,
methionine-process row, and tetrahydrofolate interconversion remain undecided
because the data do not exclude condition-specific methionine involvement or
noncanonical folate chemistry. PP_4638 is therefore not a representative of
either MTHFR reaction leaf in the reusable module.

## 2026-11-21: trusted-cutoff follow-up (no action change)

The Enzyme Specificity cutoff check placed the broad MTHFR [NAD(P)H] row below the
canonical MetF model TIGR00676.1 (26.3 / 293.7). A follow-up scan of the KT2440 proteome
found that the canonical MetF, Q88D51, passes the same model at 340.2, and that no other
KT2440 protein does
[source: file:projects/ENZYME_SPECIFICITY/cutoff-check/followup.yaml "kt2440_above_tc: - Q88D51"].
This confirms the existing conclusion that PP_4638 is not a MetF, but models built on
canonical MetF cannot address the open question of noncanonical folate chemistry, so
the activity, methionine and tetrahydrofolate rows stay UNDECIDED.
