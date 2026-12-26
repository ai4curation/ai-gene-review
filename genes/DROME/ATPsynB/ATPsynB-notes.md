# ATPsynB (Drosophila melanogaster, UniProtKB:Q94516) — Curator Notes

## 1. Identity, Paralog Distinction (`ATPsynB` vs `CG17300`), and Architecture (`PANTHER:PTHR12733:SF3`)
- **Gene / Protein**: *Drosophila melanogaster* `ATPsynB` (`FB:FBgn0019644`, `CG8189`, synonyms `ATPsyn-b`, `ATPsyn-beta` [historic FlyBase synonym — NOT catalytic beta subunit `ATPsynbeta`/`FBgn0010217`!]; `UniProtKB:Q94516`, sequence version 2, 243 aa; PANTHER 19.0 leaf `PTN000296542` in `PANTHER:PTHR12733:SF3`).
- **Critical paralog distinction**: *D. melanogaster* encodes a second `PTHR12733:SF3` locus, `CG17300` (`UniProtKB:Q9VU49`, `PTN000296541`, 152 aa), a testis-restricted insect OXPHOS duplicate (`PMID:15693940`, `PMID:18315839`) that substitutes the conserved `KEIYVMEHE` IMS loop to `GDCCAIKHE` (`Tyr83` -> `Cys66`) and truncates 64% of the matrix stator rod plus 100% of the `bH4` OSCP-binding helix (`PTHR12733-bioinformatics/RESULTS.md`). Canonical `ATPsynB` (`Q94516`, 243 aa) is the sole full-length Complex V peripheral-stalk subunit `b` in *Drosophila*, conserving:
  - Basic mitochondrial matrix-targeting transit peptide (`ntail_len = 46`, `nterm35_net_charge = +6`).
  - Dual-transmembrane Fo hairpin: `bH2` (`64-79`, `KD = 1.631`), conserved `KEIYVMEHE` IMS loop (`Glu81`, `Tyr83`), and `bH3` (`88-106`, `KD = 1.761`, N-capped by `Glu88` and carrying hydrophobic packing residue `Ile101` aligned to yeast `Atp4p` `Leu103`).
  - Full-length continuous matrix stator rod (`107-220`, carrying `Ile209` aligned to human `Val219`) and C-terminal `bH4` OSCP-binding helix (`221-243`, conserving hydrophobic triad `Leu230`/`Ile233`/`Leu236`).

## 2. *Drosophila* Experimental Literature
- **Comparative genomics of insect OXPHOS genes (`PMID:15693940`, `PMID:18315839`)**: Identified `CG8189` (`ATPsynB`) as the conserved soma-expressed Complex V subunit `b` ortholog carrying the nuclear respiratory gene (NRG) promoter motif across Drosophilidae and insects, contrasted with testis-biased duplicate `CG17300`.
- **Subcellular & native Complex V proteomics (`PMID:19317464`, `PMID:25550160`, `PMID:34386730`)**:
  - Mapped to *Drosophila* embryo mitochondria by LOPIT (`PMID:19317464`).
  - Co-purified in native *Drosophila* mitochondrial F1Fo ATP synthase resolved by blue-native PAGE (`PMID:25550160`, `PMID:34386730`, ComplexPortal `CPX-8618`).
- **In vivo RNAi genetics (`PMID:25336344`)**: Inducible Gal4/UAS RNAi knockdown of `ATPsynB` (*ATPsyn-b*) causes severe larval growth arrest at second-instar size upon ubiquitous knockdown, and complete male sterility with disrupted spermatid nuclear bundles, abnormal spermatid elongation, and absence of mature sperm in seminal vesicles upon testis knockdown (*"Ubiquitous knockdown of ATPsyn-b resulted in growth defects in larval stage as the larvae did not grow bigger than the size of normal second-instar larvae. Knockdown in testes did not interrupt the developmental excursion to viable adult flies, however, these male adults were sterile"*).

## 3. Audit of `ATPsynB-deep-research-flybase.md` (`FB:FBgn0019644`)
- **Verbatim FlyBase text**: *"ATP synthase, subunit B (ATPsynB) encodes a protein proposed to act in ATP synthesis and phagocytosis. Ubiquitous knockdown of ATPsynB results in larval growth defects, while knockdown in testes causes male infertility."*
- **Curatorial verdict (`correctness: DISPUTED`, `relevance: HIGH`)**:
  - The second sentence accurately summarizes the `PMID:25336344` RNAi phenotypes.
  - However, the first sentence (`OUTDATED_STATEMENT` on `FLYBASE` `MOD_provided_gene_description`) both understates an established biochemical role ("proposed to act in ATP synthesis", even though `ATPsynB` is a stoichiometric subunit of native *Drosophila* mitochondrial Complex V confirmed by `PMID:25550160` and `PMID:34386730`) and elevates an unvalidated cell-culture RNAi screen hit ("and phagocytosis", copied into the introduction of `PMID:25336344` from high-throughput S2-cell RNAi screens where housekeeping OXPHOS depletion secondarily impairs energy-intensive engulfment) to equal footing with its primary Complex V stator function.

## 4. GOA Annotation Review Summary (22 existing rows)
- **`ACCEPT` (Core)**:
  - `GO:0045259` (`proton-transporting ATP synthase complex`, `part_of`: `IBA`, `IDA PMID:34386730`, `NAS PMID:15693940`, `NAS PMID:18315839`, `NAS PMID:25550160`, `ISS UniProtKB:P05626`)
  - `GO:0046933` (`proton-transporting ATP synthase activity, rotational mechanism`, `contributes_to`: `IBA`, `NAS PMID:15693940`, `ISS UniProtKB:P05626`)
  - `GO:0005743` (`mitochondrial inner membrane`, `is_active_in`/`located_in`: `IBA`, `IEA`, `NAS PMID:15693940`, `NAS PMID:25550160`, `ISS UniProtKB:P05626`)
  - `GO:0005739` (`mitochondrion`, `located_in`: `IEA`, `HDA PMID:19317464`)
- **`TOO_GENERAL`**:
  - `GO:0015986` (`proton motive force-driven ATP synthesis`, `involved_in`: `IBA`, `IEA`, `NAS PMID:15693940`, `ISS SGD:S000005999`) — true compartment-neutral parent term subsumed by mitochondrial descendant `GO:0042776`.
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0015078` (`proton transmembrane transporter activity`, `enables`, `IEA InterPro`) and `GO:1902600` (`proton transmembrane transport`, `involved_in`, `ISS GO_REF:0000110` from `UniProtKB:P24539`) — peripheral-stalk stator subunit, not the `MT-ATP6`/`c`-ring proton channel.
- **`NEW` (Core mitochondrial process)**:
  - Propose `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`, `involved_in`) based on confirmed Complex V membership in *Drosophila* mitochondria (`PMID:34386730`, `PMID:25550160`) and severe bioenergetic larval growth arrest upon knockdown (`PMID:25336344`).
