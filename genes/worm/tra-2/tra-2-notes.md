# tra-2 (worm, UniProtKB:P34709) — Research & Curation Notes

## Identity and architecture
- *Caenorhabditis elegans* `tra-2` (`WB:WBGene00006605`, `UniProtKB:P34709`, 1,475 aa TRA-2A) encodes a multi-pass transmembrane receptor promoting female/hermaphrodite fate in XX animals [source: PMID:1498366 "promotes female"] [source: PMID:560330 "transform genotypic hermaphrodites of the"].
- Isoforms in UniProt: Tra-2A (`P34709-1`, displayed), b (`P34709-2`, lacks C-terminal interaction region), Tra-2B (`P34709-3`, lacks residues 1–1088, germ-line/oocyte). WormBase description lists only TRA-2A/TRA-2B — recorded as outdated `source_defects` on the WormBase reference.
- Cytoplasmic C-terminal domain binds FEM-3 (residues ~1133–1273 in UniProt) and, via the MX region (~1392–1413), TRA-1A [source: PMID:10364161 "carboxy-terminal region of TRA-2A interacts specifically with FEM-3"] [source: PMID:11124807 "directly binds TRA-1A"] [source: PMID:11250902 "intracellular domain of the TRA-2 membrane protein"].

## Cascade position and sign (compare tra-1/fem-1)
- Sign is female-promoting by repression of masculinising FEM proteins: TRA-2A inhibits FEM-3, freeing/activating TRA-1A; HER-1 negatively regulates TRA-2 in XO males, freeing FEM-1/FEM-2/FEM-3 to degrade TRA-1 (fem-1 review, PMID:17609115 in that review). No regulatory-sign inversion found in GOA rows: all BP rows are hermaphrodite/female terms, consistent with direct evidence.
- Hermaphrodite spermatogenesis requires *down-regulation* of TRA-2/TRA-1 interaction via MX region [source: PMID:11250902 "critical for the onset of hermaphrodite spermatogenesis"] (PMID:11124807 mx mutations feminise XX germ line). UniProt FUNCTION wording "required together with tra-1 for promoting spermatogenesis" therefore flagged as probable wrong-sign statement (`source_defects`, CHECK).
- TRA-3 cleavage of TRA-2A generates a predicted feminising peptide [source: PMID:10783162 "Cleavage of TRA-2A by TRA-3 generates a peptide predicted to"]; UniProt PTM equating cleavage product with alternative-initiation Tra-2B flagged CHECK.

## Localisation calls
- Plasma membrane = core location for full-length TRA-2A [PMID:10783162; quoted from the paper, not in our copy: TRA-2A is associated with the plasma membrane and also with a perinuclear compartment] (Sf9 heterologous immunofluorescence; topology C-terminus cytoplasmic).
- Perinuclear region: KEEP_AS_NON_CORE (possible ER/biosynthetic pool in Sf9).
- Nucleus: KEEP_AS_NON_CORE — endogenous anti-ICD nuclear staining in hermaphrodite intestine [PMID:17050737; quoted from the paper, not in our copy: were clearly immunostained with this anti-TRA-2 ICD antibody], tagged ICD nuclear [source: PMID:11124807 "tagged derivatives of the intracellular domain of TRA-2 localize to the nucleus"]. ICD material, not full-length receptor; origin (cleavage vs alternative initiation) unresolved — suggested question/experiment.
- Cytoplasm IDA citing PMID:10391248: that paper is about tra-2 *mRNA* export [source: PMID:10391248 "tra-2 messenger RNA from the nucleus"], not protein localisation. Row marked TOO_GENERAL (perinuclear child asserted; cytoplasm never ACCEPT/core in eukaryote), not MODIFY, because its own evidence does not resolve a protein location. Upstream reference/evidence should be checked by WormBase — noted here rather than as a confident source defect, since cached paper is abstract-only.

## IBA / phylo
- Three IBA rows, all PANTHER:PTN002217563, self-seeded by `WB:WBGene00006605`; germ-line row also seeded by `UniProtKB:Q17307`. Self-seeding = experimental grounding on target itself, not circularity.
- `.cache/panther_release/` was absent in this sparse shared checkout on 2026-12-12, so `just phylo worm tra-2` was NOT run (would require ~1.3 GB PANTHER release download; not done without noting). No REMOVE/MODIFY rests on a propagated row: IBA receptor/plasma-membrane rows ACCEPT on direct evidence, IBA germ-line parent TOO_GENERAL on term precision. Phylo summary therefore not quoted; run phylo when cache available to confirm node placement/seeds.
- Fetch side effect: `just fetch-gene` created `interpro/panther/PTHR39365/` family metadata/entries (outside gene folder); not curated here.

## Verdict summary
24 seeded rows: 10 ACCEPT, 6 REMOVE (bare GO:0005515), 6 TOO_GENERAL (signaling receptor parent, membrane x2, cytoplasm, sex determination, germ-line sex determination), 2 KEEP_AS_NON_CORE (nucleus, perinuclear). No NEW rows. Core: GO:0004888 at plasma membrane, hermaphrodite somatic + germ-line sex determination.

## Phylo update 2026-12-31
- PANTHER 19.0 cache restored and `just phylo worm tra-2` run; `tra-2-phylo.yaml` added (PTHR39365, 3 IBA rows). Node PTN002217563 is a Caenorhabditis speciation node with 3 leaves; tra-2 is sole seed for receptor/plasma-membrane rows and co-seed with C. briggsae Q17307 for germ-line sex determination, seeds bracketing the node. Summaries quoted on all three IBA rows. Verdicts unchanged.
