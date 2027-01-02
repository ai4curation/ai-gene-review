# her-1 (worm, UniProtKB:P34704) — Research & Curation Notes

## Identity and mechanism (compare tra-2/fem-3)
- *Caenorhabditis elegans* `her-1` (`WB:WBGene00001842`, `UniProtKB:P34704`, 175 aa long isoform) encodes a small, cysteine-rich secreted protein required for male development in XO animals and dispensable in XX hermaphrodites [source: PMID:7262542 "Nine mutations causing this transformation have been obtained: eight are recessive, and all of these fall into a new autosomal complementation group, her-1 V"] [source: PMID:7262542 "Mutations in her-1 are without effect on XX animals"].
- Mechanism/sign: HER-1 is a repressive (inhibitory) ligand for the TRA-2A membrane receptor — binding inhibits TRA-2A's female-promoting activity, freeing FEM proteins to drive male fates. Sign is male-promoting, opposite to tra-2 [source: PMID:8681790 "function as a repressive ligand that inactivates the TRA-2A receptor"] [source: PMID:15289613 "HER-1 is a secreted protein that promotes male development"].
- Direct binding assay: purified HER-1 bound TRA-2A-expressing HEK 293 cells, with a localised interaction surface mapped by substitutions [source: PMID:15289613 "HER-1GM bound efficiently to HEK 293 cells expressing TRA-2A"]. Authors explicitly could not rule out a coreceptor-mediated indirect interaction — recorded honestly in the IDA row reason; genetic evidence (tra-2(eg) extracellular mutations proposed defective in HER-1 binding [source: PMID:8681790 "because it is defective in HER-1 binding"]) supports the ligand/receptor model.
- In XX animals her-1 transcription is repressed by SDC-2 (WormBase description); gain of function masculinises XX animals (PMID:15289613 full text).
- Isoforms: Long (P34704-1) active; Short (P34704-2, missing residues 1–111) inactive per UniProt record. No isoform-specific GO rows seeded; raised as suggested question rather than NEW rows.
- Structure: two all-helical domains, seven disulfide bonds from fourteen conserved cysteines; no close homologues outside nematodes (PMID:15289613, WormBase).

## Verdicts
- All 8 seeded rows ACCEPT, plus 1 NEW: GO:0005102 signaling receptor binding (IBA + IDA), GO:0005576 extracellular region (IBA is_active_in + IDA + IEA SubCell Secreted), GO:0030238 male sex determination (IBA + IGI with tra-2/P34709 + IMP), and NEW GO:0030547 signaling receptor inhibitor activity (IC, PMID:8681790 + PMID:15289613 binding) promoted to core MF so the sign is not dropped. Rows sharing a term reinforce each other and are not deduplicated.
- IBA rows (PANTHER:PTN002210402) are self-seeded by WB:WBGene00001842 (her-1 itself) — experimental grounding on the target, not circular. `.cache/panther_release/` absent in this checkout, so `just phylo` was not run (mirrors tra-2 review); no REMOVE/MODIFY rests on a propagated row, verdicts rest on direct evidence.
- Reviewer yellow applied: NEW GO:0030547 signaling receptor inhibitor activity (IC) is the core MF, supported by direct TRA-2A-cell binding [source: PMID:15289613 "HER-1GM bound efficiently to HEK 293 cells expressing TRA-2A"] plus the repressive-ligand genetics [source: PMID:8681790 "function as a repressive ligand that inactivates the TRA-2A receptor"]; GO:0005102 rows stay ACCEPT. No single in-vitro TRA-2A-inhibition assay exists and a coreceptor was not formally excluded, hence IC rather than IDA.
- No additional publications fetched: seeded refs (PMID:15289613 full text; PMID:7262542 and PMID:8681790 abstract-only) plus UniProt/WormBase files suffice for every row. Perry et al. 1993 cloning paper (PMID:8436294, cited in UniProt record) not fetched — not needed for any verdict.

## WormBase description
- Accurate and traceable (secreted, XO-required, SDC-2 repression, TRA-2A inhibition/binding, nonautonomous, signal sequence required); recorded VERIFIED. Source supplies no citations; spacing artefacts in the fetched text (e.g. "invivo") are in the source file and quoted verbatim.

## Verdict summary
8 seeded rows, 8 ACCEPT, 1 NEW (GO:0030547). Core: GO:0030547 signaling receptor inhibitor activity (TRA-2A ligand/inhibitor), GO:0005576 extracellular region, GO:0030238 male sex determination. Status DRAFT.
