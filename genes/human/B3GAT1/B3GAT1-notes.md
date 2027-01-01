# Curation Notes — human `B3GAT1` (`UniProtKB:Q9P2W7`)

## 2027-01-01 — Batch 94 (`PANTHER:PTHR10896` / `PTHR10896:SF21`) Curation

### 1. Nomenclature Hazard & Paralog Separation (`B3GAT1` vs `B3GAT3`)
- Despite its legacy HGNC/UniProt full name (*Galactosylgalactosylxylosylprotein 3-beta-glucuronosyltransferase 1*), `B3GAT1` encodes **GlcAT-P** (EC `2.4.1.226`), the major neural human natural killer-1 (HNK-1 / CD57) beta-1,3-glucuronosyltransferase (`PMID:10783264`, `PMID:14993226`), NOT proteoglycan GAG-linkage GlcAT-I (`B3GAT3`, EC `2.4.1.135`).
- In `Q9P2W7` (334 aa, SV 2), N-terminal transmembrane helix `7..27` anchors a luminal GT-A catalytic domain containing uridine-binding `Tyr93` and `Asp122`, diphosphate-binding `Arg165`/`Arg170`, Mn2+-coordinating `195-DDD-197`, catalytic general base `Glu284`, donor loop `Arg313`, acceptor-stacking `Phe245` (replacing `B3GAT3` `Trp243`), `Gly280` (replacing `B3GAT3` `Arg277`), and trans-dimer C-terminal loop residues `Val320` and `Asn321` (`PMID:14993226`, `PDB:1V83`, `PDB:1V84`).
- `B3GAT1` strictly transfers GlcA onto terminal type II `Galbeta1-4GlcNAc` (*N*-acetyllactosamine) on glycoproteins and paragloboside glycolipids (`PMID:14993226`, `PMID:15039073`, `PMID:15470230`), is inhibited by bisecting GlcNAc (`PMID:34500611`), and does not synthesize the aggrecan `HSO3-GlcA-Gal-Gal-Xyl-R` GAG linkage epitope (`PMID:26659409`) or rescue `B3gat3`-null GAG deficiency (`PMID:20164174`).
- Consequently, all `GO:0015018`, `GO:0006024`, and `GO:0050650` annotations on `B3GAT1` are `REMOVE`d (with explicit `B3GAT1-phylo.yaml` tree quotes noting that two rodent `B3gat1` orthologs were themselves mis-curated as `GO:0015018` seeds in PAINT), while `GO:0046987` (*N-acetyllactosamine beta-1,3-glucuronosyltransferase activity*) and `GO:0042803` (*protein homodimerization activity*) are added as `NEW`, and `GO:0005975` is refined (`MODIFY`) to `GO:0009101` + `GO:0009247`.

### 2. Isoform-Specific Localization & Affinage Audit
- Canonical 334-aa `B3GAT1` (`sGlcAT-P`) exits the ER via `SAR1A` binding to cytoplasmic `3-KRR-5` and localizes strictly to the Golgi (`GO:0000139` `ACCEPT`), whereas alternative 347-aa isoform 2 (`lGlcAT-P`, `Q9P2W7-2`) bears a 13-aa N-terminal extension that interferes with `SAR1A` binding and partially retains `lGlcAT-P` in the ER membrane (`GO:0005789` `KEEP_AS_NON_CORE`, `PMID:19181664`).
- `B3GAT1-deep-research-affinage.md` is audited in `reference_review` with `source_defects` for its `goslim_generic` `GO:0016740` grounding and un-qualified `GO:0005783` ER localization.
