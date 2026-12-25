# Curation Notes for *Salmonella* `yafS` (`UniProtKB:Q8ZRM1`)

## External Deep-Research Provider Scope
No external provider `-deep-research-<provider>.md` file applies to *Salmonella* `yafS` because `mod-description-deep-research` covers only worm, fly, and yeast (`projects/MOD_DESCRIPTIONS.md`) and the Affinage campaign evaluation targets human genes.

## Gene & Protein Identity
- **Organism**: *Salmonella enterica* subsp. *enterica* serovar Typhimurium str. LT2 (`NCBITaxon:99287`)
- **Gene symbol / Locus**: `yafS` (`STM0262`)
- **UniProtKB**: `Q8ZRM1` (`sv=1`, `240 aa`, `PE=4: Predicted`, unreviewed TrEMBL)
- **PANTHER Classification Divergence (`PTHR43675:SF8` vs `PTHR43036:SF2`)**:
  - In **PANTHER 19.0** (`PTHR43675-entries.csv` / `yafS-phylo.yaml`), `SALTY|EnsemblGenome=STM0262|UniProtKB=Q8ZRM1` (`PTN001602896`) sits in the 4-leaf basal `Eubacteria` branch (`PTN008684078`) directly beneath LUCA root `PTN001602917`, where PANTHER's subfamily-assignment algorithm inherits default subfamily label `PTHR43675:SF8` (*ARSENITE METHYLTRANSFERASE*) across root speciation nodes.
  - In **UniProtKB** (`yafS-uniprot.txt`), a newer InterPro/PANTHER HMM scan classifies `Q8ZRM1` under `PTHR43036:SF2` (*OS04G0481300 PROTEIN*) along with `Pfam:PF08241` / `InterPro:IPR013216` (*Methyltransf_11*, aa 63–125) and `CDD:cd02440` (*AdoMet_MTases*).
- **Sequence & Catalytic-Site Comparison Against ArsM / AS3MT**:
  - Unlike genuine prokaryotic arsenite *S*-methyltransferases (`ArsM`, e.g., *Rhodopseudomonas palustris* `Q6N7B9` `PTHR43675:SF44` `PMID:16452170`, *Methanosarcina acetivorans* `Q8TJK1`, and *Cyanidioschyzon merolae* CmArsM `PMID:22712827`), which conserve all active-site As(III)-coordinating cysteines and a C-terminal vicinal/adjacent cysteine tail, `Q8ZRM1` (`240 aa`) aligns across only 73 columns (28% of its length, ~19% identity to human `Q9HBK9` and ~24% to `Q8TJK1`), substitutes `His98` (`94-VCLLAHTLPW-103`) at the aligned column of human `AS3MT` `Cys156`, has alignment gaps at `Cys61` and `Cys206`, and completely lacks the ~130-aa AS3MT C-terminal domain (`PF31200`).
  - Consequently, `Q8ZRM1` is a generic uncharacterized bacterial class I Rossmann-fold SAM-dependent methyltransferase (`GO:0008757`), **not** an arsenite methyltransferase (`GO:0030791`), and is explicitly listed as a `member_exception` on all `PTHR43675:SF8`-scoped vertebrate `AS3MT` `term_assessments` in `PTHR43675-review.yaml` (`GO:0030791`, `GO:0006805`, `GO:0046685`, and eukaryotic `GO:0005829`).

## Literature Check
- Literature searches across cached bacterial `ArsM` publications (`PMID:16452170`, `PMID:27166860`) and UniProt/STRING/KEGG records for `STM0262` / *E. coli* `yafS` (`b0213`) show zero biochemical substrate assays or mutant phenotypes establishing the physiological methyl acceptor or biological pathway of YafS.

## Summary of Annotation Decisions (3 Stub Rows)
- **`ACCEPT` (1 row)**:
  - `GO:0008757` `S-adenosylmethionine-dependent methyltransferase activity` (`IEA` `GO_REF:0000002` `InterPro:IPR013216`) — most specific supported molecular function based on conserved `Pfam:PF08241` (*Methyltransf_11*) and `CDD:cd02440` (*AdoMet_MTases*) Rossmann-fold SAM-methyltransferase signatures.
- **`TOO_GENERAL` (2 rows)**:
  - `GO:0008168` `methyltransferase activity` (`IBA` `PTN001602917` and `IEA` `GO_REF:0000117` `ARBA:ARBA00028302`) — true of `Q8ZRM1` and strictly entailed by `GO:0008757` asserted as `ACCEPT` in this review (`GO:0008168` is a direct `is_a` ancestor of `GO:0008757`). Note that in the PANTHER 19.0 family MSA (`yafS-phylo.yaml`), `Q8ZRM1`'s N-terminal Rossmann β1-loop is gapped at the human `Q9HBK9` `74-ILDLGSGSG-82` columns because `yafS` belongs to a divergent `PF08241` fold variant aligned only across β2–β4 (`aa 63–125`), so SAM-dependent methyltransferase activity is anchored directly by `InterPro:IPR013216` / `CDD:cd02440`.
- **`knowledge_gaps`**:
  - Recorded `BP_DARK` (`BIOLOGY`) knowledge gap documenting that the physiological methyl acceptor, biological process, and cellular role of *Salmonella* YafS (`STM0262`) are experimentally unknown.
