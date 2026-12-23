# Leash Curation Notes (Drosophila melanogaster, UniProtKB:Q9VGU4)

## Gene & Family Placement
- **Symbol / FlyBase / UniProt / Taxon**: `Leash` (`CG4674`, `FB:FBgn0037856`) / `UniProtKB:Q9VGU4` (`sv=2`, 520 aa) / `NCBITaxon:7227` (*Drosophila melanogaster*).
- **PANTHER 19.0**: `PANTHER:PTHR11188` (*ARRESTIN DOMAIN CONTAINING PROTEIN*), subfamily `PANTHER:PTHR11188:SF167` (*ARRESTIN C-TERMINAL-LIKE DOMAIN-CONTAINING PROTEIN-RELATED*).
- **Domain & Motif Architecture (verified on `Q9VGU4` `sv=2`, 520 aa)**:
  - N-terminal and C-terminal arrestin-like domains sufficient to bind Hippo coactivator Yorkie (`Yki`) (`PMID:24114784`).
  - Proline-rich C-terminal tail harboring canonical WW-domain HECT E3 ligase binding motif **`502-PPSY-505`** (`Tyr505`) alongside extended PY-like motifs `342-LPVY-345` and `437-LPAY-440`.

## Synthesized Biological Function
1. **Endolysosomal Restriction of Hippo Coactivator Yorkie (`Yki`)**: Kwon et al. 2013 (`PMID:24114784`) identified `CG4674` (`Leash`) in the *Drosophila* S2R+ Hippo pathway AP-MS interactome as a high-confidence binding partner of `Yorkie` (`Yki`, `Q4V3D8`) and `Nedd4`-family HECT E3 ubiquitin ligases. `Leash` localizes predominantly to `Rab9`/`Lamp1`-associated cytoplasmic vesicles (`GO:0031410`), recruits `Yki` into vesicular puncta via its N-terminal arrestin domains, and promotes Bafilomycin-sensitive lysosomal degradation of `Yki`, thereby positively regulating Hippo pathway growth restriction (`GO:0035332`) in wing imaginal discs and midgut intestinal stem cells.
2. **Conserved Binary & AP-MS Interactions**: Large-scale *Drosophila* Y2H (`FlyBi`, `PMID:37061542`) and comparative alpha-arrestin AP-MS (`PMID:38270169`) independently detected interaction of `Leash` (`Q9VGU4`) with `Tctp` (`UniProtKB:O62530`).

## External Provider & Upstream Source Defect Audit
- **FlyBase MOD Gene Description (`Leash-deep-research-flybase.md`)**: Concise, accurate hand-written summary of Kwon et al. 2013 (`PMID:24114784`) (`correctness: VERIFIED`), though uncited, undated, and omitting `Leash`'s physical recruitment of `Nedd4` HECT E3 ubiquitin ligases.
- **GOA / FlyBase Experimental Ortholog-Transfer Defect on `GO:0035332` (`PMID:29364502`)**:
  - `Leash-goa.tsv` carries two `IMP` rows for `GO:0035332` (`positive regulation of hippo signaling`) assigned by `FlyBase`:
    1. `PMID:24114784` (Kwon et al. 2013): Genuine *Drosophila* `Leash` RNAi/overexpression evidence.
    2. `PMID:29364502` (Shen et al. 2018, *FEBS Lett*, `full_text_available: false`): Abstract characterizes **human `ARRDC3` and `YAP`** in human colorectal cancer cells while stating `"The regulation of the Hippo pathway by ARRDC3 is conserved from Drosophila to mammals."` Because the unread full text could contain a *Drosophila* `Leash` experiment supporting `IMP`, this is queried rather than asserted as confirmed.
  - Per `action_consistency.yaml`, because `GO:0035332` IS a core function of `Leash`, BOTH `GO:0035332` rows receive `action: ACCEPT`, while the `PMID:29364502` row carries a `source_defects` entry (`resource: FLYBASE`, `defect_type: WRONG_EVIDENCE_CODE`, `cause: ORTHOLOG_TRANSFER_AS_EXPERIMENTAL`, `slot: Evidence_Code`, `asserted_value: ECO:0000315`, `corrected_value: ECO:0000266`, `requested_change: CHECK`, `confidence: PROBABLE`) noting the abstract-only cache and requesting verification of the full text or conversion from `IMP` to `ISO` with `With/From: UniProtKB:Q96B67` (human `ARRDC3`).

## Key Annotation Review Decisions
- **`ACCEPT`**: `GO:0031410` (`cytoplasmic vesicle`, `PMID:24114784` IDA), `GO:0031625` (`ubiquitin protein ligase binding`, `ISS`, `with=UniProtKB:Q02805` reinforced by `Nedd4` AP-MS in `PMID:24114784`), and both `GO:0035332` (`positive regulation of hippo signaling`) rows (with `source_defects` on `PMID:29364502`).
- **`MODIFY`**: `GO:0060090` (`molecular adaptor activity` IBA) -> `GO:1990756` (`ubiquitin-like ligase-substrate adaptor activity`), supported by `PMID:24114784` (`Leash` bridges `Yki` cargo to `Nedd4` HECT E3 ubiquitin ligases).
- **`TOO_GENERAL`**: `GO:0005737` (`cytoplasm` IBA, entailed by kept `GO:0031410` `cytoplasmic vesicle`).
- **`REMOVE`**: Both bare `GO:0005515` (`protein binding` with `Tctp` `O62530`, `PMID:37061542` & `PMID:38270169`) rows as uninformative per `protein_binding_policy` (with no functional role of a `Leash`–`Tctp` complex established).
