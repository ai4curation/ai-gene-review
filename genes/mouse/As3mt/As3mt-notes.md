# Curation Notes for Mouse *As3mt* (`UniProtKB:Q91WU5`)

## External Deep-Research Provider Scope
No external provider `-deep-research-<provider>.md` file applies to mouse *As3mt* because `mod-description-deep-research` covers only worm, fly, and yeast (`projects/MOD_DESCRIPTIONS.md`) and the Affinage campaign evaluation targets human genes.

## Gene & Protein Identity
- **Organism**: *Mus musculus* (`NCBITaxon:10090`)
- **Gene symbol / MGI**: `As3mt` (`MGI:1929882`, synonym `Cyt19`)
- **UniProtKB**: `Q91WU5` (`sv=2`, `376 aa`, `PE=1`)
- **PANTHER 19.0**: `PTHR43675:SF8` (*ARSENITE METHYLTRANSFERASE*), leaf `PTN000011419`, one-to-one ortholog of rat `As3mt` (`Q8VHT6`, 88% identity over 273 aligned columns) and human `AS3MT` (`Q9HBK9`, 80% identity over 271 aligned columns).
- **Conserved catalytic residues (`Q91WU5` `sv=2` vs human `Q9HBK9` `sv=3` +1 offset)**:
  - `Cys33` (human `Cys32`) and `Cys62` (human `Cys61`): N-terminal mobile-loop disulfide-relay cysteines required for initial As(III) methylation; also undergo slow SAM-dependent *cis*-automethylation in the absence of arsenite (`PMID:35244730`).
  - `75-ILDLGSGSG-83` (human `74-ILDLGSGSG-82`): class I Rossmann-fold SAM-binding motif I (`Asp77`, `Gly79`, `Gly83`).
  - `Cys157` (human `Cys156`, `153-DIVISNCVINL-163`) and `Cys207` (human `Cys206`, `204-WGECLGG-210`): active-site As(III)/MAs(III)-coordinating thiolate dithiol (`PMID:35244730`).

## Key Experimental Evidence in *Mus musculus*
1. **Genetic proof of *in vivo* arsenic biomethylation & clearance (`PMID:19691357`, `PMID:28007165`)**:
   - Drobna et al. (`PMID:19691357`) disrupted *As3mt* in C57BL/6 mice and demonstrated severely impaired conversion of orally administered arsenate to dimethylated arsenicals, elevated hepatic inorganic and monomethylated arsenic, and markedly slowed whole-body clearance (~50% body burden retained at 24 h in *As3mt* knockouts vs ~6% in wild-type mice).
   - Matousek et al. (`PMID:28007165`) performed oxidation-state-specific arsenic speciation across wild-type and *As3mt*-knockout mouse tissues, showing that trivalent inorganic arsenite (`iAsIII`) accounted for 53%–74% of total arsenic across liver, pancreas, adipose, lung, heart, and kidney of *As3mt*-KO mice while tri- and pentavalent methylated arsenicals did not exceed 10%.
2. **Slow SAM-dependent *cis*-automethylation in absence of arsenite (`PMID:35244730`)**:
   - Biochemical characterization of recombinant mouse AS3MT (`PMID:35244730`) showed intramolecular SAM-dependent *S*-methylation on `Cys33` and `Cys62` in vitro and by Flag-AS3MT IP-MS/MS in cells when arsenite is absent, an event potently inhibited (`IC50` ~1.5 uM) by `iAs(III)` and `MAs(III)` binding. This reflects basal active-site reactivity rather than a physiological protein-methyltransferase function.
3. **MitoCarta organelle proteomics (`PMID:18614015`)**:
   - Pagliarini et al. (`PMID:18614015`) detected mouse AS3MT in purified/crude mitochondrial proteome surveys across 14 mouse tissues (`HDA` to `GO:0005739` `mitochondrion`). Because `Q91WU5` lacks a mitochondrial targeting peptide or transmembrane helix and its canonical arsenite methyltransferase activity operates in the cytosol (`PMID:19691357`), `GO:0005739` (`HDA`) is retained as `KEEP_AS_NON_CORE` under `projects/ORGANELLES.md` Rule 2 (high-throughput organelle proteomics that cannot resolve sub-compartments).

## Summary of Annotation Decisions (26 Stub Rows; 27 GOA Rows Including Date Duplicate on `GO:0030791` `ISS`)
- **`ACCEPT` (13 rows)**:
  - `GO:0030791` `arsenite methyltransferase activity` (`IBA`, `IEA`, 4 `ISO`, `ISS`) — core enzymatic activity, with `RETAINED` `residue_claims` on `Cys157`, `Cys207`, and `Cys62` on the `IBA` row.
  - `GO:0005829` `cytosol` (`IBA`, `IEA`, 2 `ISO`, `ISS`) — core compartment where canonical As3mt acts.
  - `GO:0032259` `methylation` (`ISO` from `Q9HBK9`) — retained alongside `GO:0006805` (`xenobiotic metabolic process`) as core reaction-class biological process because GO lacks a precomposed 'arsenite methylation' BP term.
- **`KEEP_AS_NON_CORE` (3 rows)**:
  - `GO:0005739` `mitochondrion` (`HDA` `PMID:18614015`) — MitoCarta organelle proteomics detection (`projects/ORGANELLES.md`).
  - `GO:0046685` `response to arsenic-containing substance` (2 `ISO` rows from rat `Q8VHT6`) — valid whole-organism/cellular xenobiotic response context demonstrated in *As3mt* knockout mice (`PMID:19691357`), downstream of the core methylation reaction.
- **`MODIFY` (5 rows -> `GO:0006805` `xenobiotic metabolic process`)**:
  - `GO:0009404` `toxin metabolic process` (`IBA`, `IEA`, 2 `ISO`, `ISS`) — lateral BP correction from organism-produced biological toxin metabolism (`GO:0009404`) to foreign xenobiotic biotransformation (`GO:0006805`), with `REPOINT` `source_defects` on `GO_CENTRAL`, `ENSEMBL`, and `UNIPROT`. `GO:0006805` is preferred over `GO:0071722` (`detoxification of arsenic-containing substance`) for the enzymatic/propagated rows because AS3MT methylation produces trivalent `MAs(III)` and `DMAs(III)` intermediates that are more cytotoxic than `iAs(III)` (cellular bioactivation, `PMID:29894638`), while whole-animal systemic arsenic clearance/retention in *As3mt*-null mice (`PMID:19691357`) is captured by `GO:0046685` (`KEEP_AS_NON_CORE`).
- **`REMOVE` (5 rows)**:
  - `GO:0018872` `arsonoacetate metabolic process` (`IBA`, `IEA`, 2 `ISO`, `ISS`) — wrong substrate/pathway (As3mt methylates arsenite and methylarsonite to methylarsenicals, never arsonoacetate); `source_defects` filed against `GO_CENTRAL`, `ENSEMBL`, and `UNIPROT`.
