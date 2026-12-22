# Rat Atp5mk (`UniProtKB:Q9JJW3`) Curation Notes

## Identity, Discovery Species, and Orthology
- **UniProtKB**: `Q9JJW3` (`ATPMK_RAT`, 58 aa, sequence version 1; `RGD:631426`, gene symbol `Atp5mk`, synonyms `Atp5md`, `Dapit`, `Usmg5`).
- **Original `DAPIT` discovery species**: Päivärinne & Kainulainen 2001 (`PMID:11757806`) originally cloned the 58-aa single-transmembrane protein **DAPIT** (*diabetes-associated protein in insulin-sensitive tissues*) from Sprague-Dawley rat skeletal muscle cDNA, showing marked mRNA downregulation in streptozotocin-diabetic rat skeletal and cardiac muscle but preserved expression in brain.
- **PANTHER 19.0**: Leaf `PTN002145725` in `PANTHER:PTHR34038:SF1` and one of the three experimental PAINT seeds (`RGD:631426`) on root `PTN002145699` (`GO:0045259`). Shares 98.3% identity (57/58 aa) with mouse `Atp5mk` (`Q78IK2`) and 91.4% identity (53/58 aa) with human `ATP5MK` (`Q96IX5`), conserving `Lys16`/`Lys17`, `Phe19`-`Asn20`, `Gly26-Arg27`, `Ala33-Thr34-Tyr35-Gly36`, hydrophobic `Leu41` (`KD18 = 1.822`), `Tyr44-Phe45`, and IMS basic `Lys46`/`Arg48`/`Lys50`/`Lys51`.

## Key Rat Experimental Evidence & Source-Defect Audit
1. **Complex V association (`PMID:17575325` vs `PMID:17570365`)**:
   - Meyer et al. 2007 (`PMID:17575325`, Schägger lab) isolated dimeric/oligomeric mammalian (bovine and rat) mitochondrial ATP synthase by digitonin solubilization and blue-native PAGE/MALDI-MS, identifying DAPIT (`<7 kDa`, pI ~10) as quantitatively bound to native Complex V (`RN [2]` in `Atp5mk-uniprot.txt`).
   - By contrast, Chen et al. 2007 (`PMID:17570365`, Walker lab) purified Complex V exclusively from **bovine heart mitochondria** (`UniProtKB:Q3ZBI7`), not rat. UniProt's `IDA` row on rat `Q9JJW3` citing `PMID:17570365` is therefore an ortholog transfer misannotated with an experimental code (`WRONG_GENE_PRODUCT` / `ORTHOLOG_TRANSFER_AS_EXPERIMENTAL` recorded in `source_defects`), although the `GO:0045259` claim itself is true and `ACCEPT`ed.
2. **Direct rat functional genetics in pancreatic β-cells (`PMID:32664368`)**:
   - Leguina-Ruzzi et al. 2020 (`PMID:32664368`) silenced endogenous `Dapit` (`Usmg5`/`Atp5mk`) in rat `INS-1E` pancreatic β-cells: `Dapit` knockdown abolished the glucose-stimulated ATP increment (retaining only 6% of the ATP rise) and reduced the phosphorylating/non-phosphorylating respiration ratio to ~70% at 20 mM glucose. This provides direct rat loss-of-function (`IMP`) support for `NEW` `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).

## Review of 9 Existing GOA Annotations + `NEW` Row
- `GO:0045259` (`proton-transporting ATP synthase complex`, 5 rows: `IBA`, `ISO`, `IDA` `PMID:17570365`, `IDA` `PMID:17575325`): `ACCEPT` (with `source_defects` on `IDA` `PMID:17570365` for bovine-to-rat species conflation).
- `GO:0031966` (`mitochondrial membrane`, 3 rows: `IEA` `SL-0171`, `ISS` `Q96IX5`, `ISO` `Q96IX5`): `ACCEPT` (no `GO:0005743` row is present in `Atp5mk-goa.tsv`, and each row's evidence supports `GO:0031966`).
- `GO:0005739` (`mitochondrion`, 2 rows: `ISO` `Q96IX5` and `ISO` `MGI:1891435`): `ACCEPT` per Root Organelle Policy.
- `NEW` `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`, `IMP`, `PMID:32664368`): supported by `Dapit` RNAi in rat `INS-1E` β-cells.
- UniProt `CC:FUNCTION` typo (`"and a membrane F(1) domain - the membrane proton channel"`) recorded as `WRONG_STATEMENT` on `file:rat/Atp5mk/Atp5mk-uniprot.txt`.
