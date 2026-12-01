# Curation Notes for Rat *As3mt* (`UniProtKB:Q8VHT6`)

## External Deep-Research Provider Scope
No external provider `-deep-research-<provider>.md` file applies to rat *As3mt* because `mod-description-deep-research` covers only worm, fly, and yeast (`projects/MOD_DESCRIPTIONS.md`) and the Affinage campaign evaluation targets human genes.

## Gene & Protein Identity
- **Organism**: *Rattus norvegicus* (`NCBITaxon:10116`)
- **Gene symbol / RGD**: `As3mt` (`RGD:621325`, synonym `Cyt19`)
- **UniProtKB**: `Q8VHT6` (`sv=1`, `369 aa`, `PE=1`)
- **PANTHER 19.0**: `PTHR43675:SF8` (*ARSENITE METHYLTRANSFERASE*), leaf `PTN000011420`, experimental PAINT seed for `PTN001289218` (`GO:0030791`, `GO:0005829`, `GO:0009404`, `GO:0018872`) and `PTN001602917` (`GO:0008168`).
- **Exact residue numbering (`Q8VHT6` `sv=1` matches human `Q9HBK9` `sv=3` throughout the catalytic core)**:
  - `Cys32`, `Cys61` (N-terminal redox-relay cysteines), `74-ILDLGSGSG-82` (`Asp76`, `Gly78`, `Gly82` SAM motif I), and `Cys156`/`Cys206` (active-site As(III)/MAs(III) dithiol; `C156S` abolishes activity per `PMID:15808521` / `As3mt-uniprot.txt`). Rat Q8VHT6 is 6 aa shorter than human Q9HBK9 solely within the extreme C-terminal tail downstream of residue 350.

## Key Experimental Literature
1. **Purification & molecular cloning from rat liver cytosol (`PMID:11790780`)**:
   - Lin et al. (`PMID:11790780`) purified native S-adenosyl-L-methionine:arsenic(III) methyltransferase (~42 kDa) from adult male Fischer 344 rat liver cytosol, cloned the 369-aa `Cyt19`/`As3mt` cDNA, and demonstrated SAM-dependent methylation of arsenite and methylarsonous acid (`MAs(III)`) to mono- and dimethylated arsenicals in the presence of dithiothreitol or physiological reductants.
2. **Physiological reductant coupling & reaction pathway (`PMID:15025511`, `PMID:15276411`, `PMID:15808521`)**:
   - Waters et al. (`PMID:15025511`, `PMID:15276411`) demonstrated that recombinant rat Cyt19/As3mt (`rrcyt19`) utilizes endogenous cytosolic dithiol reductant systems—most potently thioredoxin / thioredoxin reductase / NADPH, as well as glutaredoxin / GSH / glutathione reductase / NADPH or lipoic acid—to drive the complete conversion of inorganic arsenite to methylated metabolites.
   - Li et al. (`PMID:15808521`) compared rat (369 aa), mouse (376 aa), human (375 aa), and truncated chimpanzee As3mt and established active-site `Cys156` as essential (`C156S` complete loss of activity).

## Summary of Annotation Decisions (18 Stub Rows; 20 GOA Rows Including MGI/UniProt Source Duplicates on `PMID:11790780`)
- **`ACCEPT` (8 rows)**:
  - `GO:0030791` `arsenite methyltransferase activity` (`IBA`, `IDA` `PMID:11790780`, `IDA` `PMID:15276411`, `IEA`, `ISO`) — core enzymatic function; `IBA` row carries `RETAINED` `residue_claims` (`Cys156`, `Cys206`, `Cys61`).
  - `GO:0005829` `cytosol` (`IBA`, `IDA` `PMID:11790780`, `IEA`) — directly purified from rat liver cytosol.
- **`TOO_GENERAL` (1 row)**:
  - `GO:0008757` `S-adenosylmethionine-dependent methyltransferase activity` (`TAS` `PMID:11790780`) — true of `Q8VHT6` (which uses SAM as methyl donor) and strictly entailed by `GO:0030791` (`arsenite methyltransferase activity`) asserted as `ACCEPT` in this review.
- **`KEEP_AS_NON_CORE` (2 rows)**:
  - `GO:0046685` `response to arsenic-containing substance` (`IDA` `PMID:11790780`, `IDA` `PMID:15276411`) — non-core organismal xenobiotic response context upstream/around enzymatic methylation.
- **`REMOVE` (7 rows)**:
  - `GO:0008276` `protein methyltransferase activity` (`TAS` `PMID:11790780`, `assigned_by=RGD`) — legacy curation error from the provisional `Cyt19` methyltransferase motif annotation; `PMID:11790780` demonstrates methylation of trivalent arsenicals (`EC 2.1.1.137`), not protein substrates (`source_defect` on `RGD`, `PROBABLE`/`CHECK` because only the abstract of `PMID:11790780` is cached).
  - `GO:0009404` `toxin metabolic process` (`IBA`, `IDA` `PMID:11790780`, `ISO` `GO_REF:0000121`) — inorganic arsenite is an abiotic metalloid toxicant, not an organism-synthesized biological toxin (`source_defects` on `GO_CENTRAL`, `UNIPROT`, and `RGD`).
  - `GO:0018872` `arsonoacetate metabolic process` (`IBA`, `IDA` `PMID:11790780`, `ISO` `GO_REF:0000121`) — rat As3mt produces methylarsonate/methylarsonite and dimethylarsinate/dimethylarsinite, never arsonoacetate (`source_defects` on `GO_CENTRAL`, `UNIPROT`, and `RGD`).
- **Core biological process**: `GO:0032259` `methylation` (present on rat `Q8VHT6-uniprot.txt` as `ISO:RGD` and supported directly by `PMID:11790780` and `PMID:15276411`).
