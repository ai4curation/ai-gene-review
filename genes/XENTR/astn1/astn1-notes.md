# Curation Notes: *Xenopus tropicalis* `astn1` (`UniProtKB:Q0P4N7`)

## Gene Identity & Phylogenetic Placement
- **UniProtKB**: `Q0P4N7` (`SV=1`, TrEMBL, 1,302 aa; `Xenbase:XB-GENE-996348`).
- **PANTHER 19.0**: `PANTHER:PTHR16592:SF8` (*ASTROTACTIN-1*), tree leaf `PANTHER:PTN008564961` under Tetrapoda speciation node `PANTHER:PTN008564960` within the jawed-vertebrate `ASTN1` clade `PANTHER:PTN002703251`.
- **Orthology**: One-to-one tetrapod ortholog of mouse `Astn1` (`UniProtKB:Q61137`, `MGI:MGI:1098567`, 83% sequence identity over 1,254 aligned columns spanning 96% of both proteins) and human `ASTN1` (`UniProtKB:O14525`, full-sequence BLOSUM62 alignment score `5,734.5` vs `3,298.5` against human `ASTN2` `O75129`). Sister paralog in *X. tropicalis* is `astn2` (`UniProtKB:F6WAB2`, `PTHR16592:SF2`).

## Literature Search
- Targeted PubMed queries (`"astn1" AND ("Xenopus" OR "tropicalis")`, `"Q0P4N7"`, `"XB-GENE-996348"`, and `"astrotactin" AND "Xenopus"`) returned 0 primary functional studies directly assaying *Xenopus tropicalis* `astn1`. All functional inferences rely on conserved 1:1 orthology and domain/residue conservation with mammalian `Astn1`/`ASTN1` (`PMID:1821847`, `PMID:8602532`, `PMID:11861479`, `PMID:20573900`, `PMID:27249642`, `PMID:30696770`).

## Structural & Residue Conservation (`PTHR16592-bioinformatics/RESULTS.md`)
- **Dual-pass transmembrane topology & ER signal-peptidase cleavage**:
  - Annotated N-terminal signal segment `1..22` (`FT   SIGNAL`) and first transmembrane helix `148..172` (`FT   TRANSMEM`, Kyte-Doolittle `153..171`, `KD = 3.05`), plus a second hydrophobic transmembrane segment `391..409` (`KD = 1.80`) ending at the conserved `SF8` ER signal-peptidase cleavage dipeptide `Ser408/Ser409` (orthologous to `Ser401/Ser402` in human `O14525` and mouse `Q61137`; `PMID:30696770`).
- **Surface-exposed C-terminal ectodomain cassette**:
  - Conserves EGF-like repeats, the non-pore-forming MACPF domain (`FT   DOMAIN 810..999`), EGF-4, FnIII, annexin-like domain, and C-terminal beta-hairpin (`Trp1273`), with all `8/8` (`16` cysteines) crystallographic ectodomain disulfide bridges and both essential MACPF N-glycosylation sequons (`Asn728` and `Asn741`) intact (`PMID:27249642`).
  - Carries the invariant `SF8` MACPF/FnIII interface motif (`Met801/Asn803/Thr1148`) and **`Thr1138`** at aligned `O75129:Arg1175`, confirming absence of the `SF2` inositol-polyphosphate-binding pocket (`PMID:27249642`).

## Annotation Decisions
- **`GO:0001764` (`neuron migration`, `IBA`, `IEA`)**: `ACCEPT` — core function conserved across 1:1 vertebrate `SF8` orthologs (`PMID:8602532`, `PMID:11861479`).
- **`GO:0007158` (`neuron cell-cell adhesion`, `IBA`)**: `ACCEPT` — `Q0P4N7` sits inside `SF8` (`PTN002703251`) as a 1:1 ortholog of seed mouse `Astn1` (`MGI:MGI:1098567`).
- **`GO:0016020` (`membrane`, `IBA`)**: `TOO_GENERAL` — true of this dual-pass integral membrane glycoprotein (`148..172` and `391..409`), but uninformative because it is entailed by the specific `GO:0005886` (`plasma membrane`) annotation asserted in this review.
- **`GO:0005768` (`endosome`, `IBA`, `is_active_in`)**: `MARK_AS_OVER_ANNOTATED` — consistent with `human/ASTN1` and `mouse/Astn1`, endosome localization for `SF8` rests solely on ectopic RhoB-GFP co-transfection in HEK293T cells (`PMID:20573900`), and `is_active_in` misplaces `ASTN1`'s plasma-membrane adhesion function (`WRONG_QUALIFIER` recorded).
- **`NEW` `GO:0098632` (`cell-cell adhesion mediator activity`, `ISS` from `PMID:8602532`, `UniProtKB:Q61137`)**: Proposed to capture the conserved core neuronal surface adhesion-ligand activity missing from GOA on `Q0P4N7`, matching `human/ASTN1` (`ISO`) and `mouse/Astn1` (`IDA`).
