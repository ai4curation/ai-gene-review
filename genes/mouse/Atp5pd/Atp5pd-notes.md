# Curation Notes for Mouse `Atp5pd` (`UniProtKB:Q9DCX2`)

## Gene Identity & Phylogenetic Placement
- **Gene symbol**: `Atp5pd` (synonym `Atp5h`; `MGI:1918929`; mouse chromosome 11).
- **Protein**: `UniProtKB:Q9DCX2` (`sequence_version: 3`, 161 aa; mature chain residues 2–161 after initiator Met1 removal and N-acetylalanine-2 modification; reversible acetylation/succinylation sites mapped at Lys32, Lys48, Lys63, Lys72, Lys78, Lys85, Lys95, Lys117, Lys144, and Lys149 in `PMID:16916647`, `PMID:23576753`, `PMID:23806337`).
- **PANTHER 19.0 placement**: `PANTHER:PTHR12700:SF12` (`PTN000294672`), 15 speciation steps below Eukaryota root `PTN000294648`, with 89.2% sequence identity to rat `Atp5pd` (`P31399`), 81.6% identity to bovine Complex V cryo-EM structure `P13620` (`PMID:32900941`), and 81.0% identity to human `ATP5PD` (`O75947`, `PMID:37244256`).
- **Conserved structural clamp sites & transmembrane absence**:
  - Max 18-residue Kyte-Doolittle hydropathy `KD18 = 0.517` (`file:interpro/panther/PTHR12700/PTHR12700-bioinformatics/RESULTS.md`): hydrophilic matrix-facing peripheral-stalk subunit with zero transmembrane helices.
  - Conserves both family anchor sites: `Trp54` (`PANTHER:PTHR12700#dh2_stator_clamp_trp54`, `RETAINED`) in peripheral-stalk clamp helix dH2 and `Pro141` (`PANTHER:PTHR12700#cterm_stator_foot_pro141`, `RETAINED`) in the C-terminal stator foot wrapping around subunits b and 8.

## Key Experimental & Structural Evidence
1. **Mitochondrial and inner-membrane residence**:
   - Directly identified in purified mouse liver mitochondrial inner membranes (`PMID:12865426`, `"To achieve this goal we have used a novel approach combining the use of highly purified mouse liver mitochondrial inner membranes, extraction of membrane proteins with organic acid, and two-dimensional liquid chromatography coupled to tandem mass spectrometry."`), multi-tissue mouse mitochondrial proteomics (`PMID:14651853`), and the 14-tissue mouse MitoCarta compendium (`PMID:18614015`).
   - Cardiolipin-bead pull-down in mouse heart interfibrillar mitochondria (`PMID:23872101`) confirms association of mouse `Atp5pd` (`ATP5H`) and `Atp5pb` (`ATP5F1`) with inner-membrane cardiolipin, reduced in type 1 diabetic hearts.
   - Transcriptional downregulation of mouse `Atp5h` (`Atp5pd`) in immune-edited tumor models triggers mitochondrial ROS accumulation and normoxic HIF-1α stabilization (`PMID:30124467`).
2. **Heme-regulated MFSD7C (`FLVCR2`, `UniProtKB:Q91X85`) interaction (`PMID:32973183`)**:
   - Endogenous `MFSD7C` co-immunoprecipitates with endogenous mouse `ATP5h` (`Atp5pd`), `SERCA2b`, and `HMOX1` in `Mfsd7c(fl/fl)` bone marrow-derived macrophages (`PMID:32973183`), and heme dissociates `MFSD7C` from `ATP5h` and other ETC complexes to switch coupled mitochondrial ATP synthesis toward uncoupled thermogenesis. Per GOA bare `GO:0005515` policy, the `IPI` row on `GO:0005515` is `REMOVE`d while retaining `PMID:32973183` in `references`.
3. **CNS myelin fraction proteomics artifact (`PMID:17634366`, `GO:0043209` `myelin sheath`)**:
   - Gel-based proteomics of purified CNS myelin membranes (`PMID:17634366`) co-detected >160 proteins including abundant axonal/oligodendroglial mitochondrial inner-membrane OXPHOS subunits; `Atp5pd` is an integral subunit of mitochondrial Complex V (`PMID:12865426`, `PMID:18614015`) rather than a resident myelin sheath component (`MARK_AS_OVER_ANNOTATED`, given high-throughput proteomics co-isolation and abstract-only availability of `PMID:17634366`).
4. **UniProtKB `Q9DCX2` `source_defects`**:
   - `CC:FUNCTION` repeats the same typographical error as human `O75947` (`"a membrane F(1) domain - the membrane proton channel"` instead of `"a membrane F(0) domain - the membrane proton channel"`), duplicates `"Part of the complex F(0) domain"`, and carries chloroplast keyword `CF(0)` in `KW`.
   - `InterPro:IPR008689` propagates false `GO:0015078` (`proton transmembrane transporter activity`, `REMOVE`) and downstream `GO:1902600` (`proton transmembrane transport`, `MARK_AS_OVER_ANNOTATED`).
