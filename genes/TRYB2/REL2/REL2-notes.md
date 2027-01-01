# REL2 (TbMP48, RNA-editing ligase 2) - Trypanosoma brucei TREU927 - curation notes

## Deep research

Automated deep research was unavailable in this workspace. `falcon` was not an
available provider, the `perplexity-lite` fallback could not run, and the
`claude_code` provider exited before producing `REL2-deep-research-claude-code.md`
because it was not logged in. These notes are a manual literature review based on
the UniProt record (P86925), the cached GOA-cited publications, and the REL1
subcomplex paper already used by the existing T. brucei REL1 review.

## Identity and PANTHER coverage

- UniProt P86925 (RLGM2_TRYB2), 416 aa, gene `REL2`, ORF
  `Tb927.1.3030`, synonym TbMP48. The entry has an N-terminal mitochondrial
  transit peptide at residues 1-17 and RNA ligase 2 family signatures
  InterPro:IPR012647, InterPro:IPR021122, Pfam:PF09414 and Pfam:PF18043.
- The entry currently has no `DR   PANTHER` line. REL2 is therefore a
  PANTHER-classification/family-coverage candidate rather than an
  already-classified terminal PAINT propagation/export candidate.

## Function

- RNA editing in kinetoplastid mitochondria inserts and deletes uridylates in
  pre-mRNAs under guide RNA direction [source: PMID:11134327 "RNA editing in kinetoplastid mitochondria inserts and deletes uridylates at multiple sites in pre-mRNAs as directed by guide RNAs."].
- Panigrahi et al. identified TbMP48 together with TbMP52 in the enriched RNA
  editing complex [source: PMID:11134327 "Another novel protein, TbMP48, which is similar to TbMP52, and its gene were also identified in the enriched complex."]
  and concluded that both proteins are editosome components
  [source: PMID:11134327 "These results suggest that TbMP52 and TbMP48 are components of the RNA editing complex."].
- McManus et al. identified 48 and 52 kDa candidate RNA ligases as editosome
  catalytic components [source: PMID:11233974 "Here we describe the identification of two candidate RNA ligases (48 and 52 kDa) that are core catalytic components of the T. brucei ribonucleoprotein editing complex."] and showed that tagged
  48 kDa REL2 localizes to the mitochondrion, associates with RNA editing
  complexes, and adenylates with ATP [source: PMID:11233974 "When expressed in trypanosomes as an epitope-tagged fusion protein, the recombinant ligase localizes to the mitochondrion, associates with RNA editing complexes, and adenylates with ATP."].
- Tagged-ligase purification separated the ligase paralogs into functional
  subcomplexes: the REL1 subcomplex catalyzed precleaved deletion editing,
  whereas the REL2 subcomplex catalyzed precleaved insertion editing
  [source: PMID:14536071 "A purified TbREL1 subcomplex catalyzed precleaved deletion editing in vitro, while a purified TbREL2 subcomplex catalyzed precleaved insertion editing in vitro."]. The REL2 subcomplex contained the TbMP57
  terminal uridylyl transferase and was coordinated by TbMP81
  [source: PMID:14536071 "The TbREL2 subcomplex had a different composition, contained the TbMP57 terminal uridylyl transferase, and appeared to be coordinated by the TbMP81 zinc finger protein."].
- Gao and Simpson then found that REL1 down-regulation inhibited both insertion
  and deletion editing and summarized prior REL2 genetics as nonessential in
  procyclic cells [source: PMID:12748175 "Together with the evidence that down-regulation of REL2 has no effect on cell growth or on RNA editing in vivo or in vitro, these data suggest that the REL1 RNA ligase may be active in vivo in both U-insertion and U-deletion editing. The in vivo biological role of REL2 remains obscure."].
- A later protein-protein interaction map of ~20S editosomes is consistent with
  this architecture: the common set includes two RNA ligases and OB-fold
  subunits that connect the U-addition/removal and ligation subcomplexes
  [source: PMID:20018860 "These ~20S editosomes have a common set of 12 proteins, including enzymes for uridylyl (U) removal and addition, 2 RNA ligases, 2 proteins with RNase III-like domains, and 6 proteins with predicted oligonucleotide binding (OB) folds."].

## Localization

- REL2 is mitochondrial by direct epitope-tagged localization in the 48 kDa RNA
  ligase paper and by TrypTag genome-wide fluorescent tagging
  [source: PMID:36804636 "Here, using fluorescence microscopy and cell lines expressing endogenously tagged proteins, we mapped the subcellular localization of 89% of the T. brucei proteome, a resource we call TrypTag."]. It also has a predicted
  N-terminal mitochondrial transit peptide.
- The live TrypTag JSON record for `Tb927.1.3030` lists one successful
  C-terminal localization call, `mitochondrion`, and no `kinetoplast` call;
  its N-terminal tag failed at growth. The old GeneDB/TrypTag kinetoplast row
  therefore needs a named source before it can be kept.
- The live TrypTag JSON records retrieved from `tryptag.org` on 2026-12-04 list
  a C-terminal `antipodal sites` call for REL1/Tb927.9.4360 but only a
  C-terminal `mitochondrion` call for REL2/Tb927.1.3030. REL2 therefore
  legitimately differs from the merged REL1 review, which keeps the same old
  GeneDB/TrypTag and ARBA kinetoplast rows as non-core.
- The Zhang et al. MitoCarta SVM row and the Gazestani et al. co-fractionation
  row are accepted only as secondary, genome-scale support that agrees with
  stronger direct editosome evidence [source: PMID:26991453 "The TbCFHC net suggested the physical association of 49 protein groups (50 proteins) with the RNA editing machinery of T. brucei in the procyclic life stage (S6 Table)."].

## Curation decisions

- `GO:0003972 RNA ligase (ATP) activity`: ACCEPT for both the Rnl2/EC IEA and
  the direct TAS row; ATP adenylation of REL2, REL2-subcomplex insertion editing
  in vitro, and later REL1/REL2 knockdown genetics support a real REL2 ligase
  whose nonredundant in vivo role remains unresolved.
- `GO:0005524 ATP binding`: KEEP_AS_NON_CORE because ATP binding is part of the
  ligase reaction.
- `GO:0005739 mitochondrion`: ACCEPT for the HTP, IDA, IEA, and RCA rows.
- `GO:0020023 kinetoplast`: UNDECIDED for both the old GeneDB/TrypTag row and
  the ARBA row because exact row-level REL2 kinetoplast support was not
  available and the live TrypTag JSON record reports only mitochondrion.
- `GO:0009451 RNA modification`: TOO_GENERAL for the ARBA row because the
  specific process is mitochondrial mRNA modification but the ARBA row's own
  evidence stops at the broader term.
- `GO:0016556 mRNA modification`: MODIFY to `GO:0080156 mitochondrial mRNA
  modification`.
- `GO:0016874 ligase activity`: MODIFY to `GO:0003972 RNA ligase (ATP)
  activity`.
- `GO:0045293 mRNA editing complex`: MODIFY to the more specific
  `GO:0031019 mitochondrial mRNA editing complex`.
- `GO:0031019 mitochondrial mRNA editing complex`: ACCEPT for direct, ARBA, and
  co-fractionation rows.

## 2026-12-26 — REL2 in the editosome ligase module

The 48 kDa fusion provides the direct link between REL2, ATP adenylation and mitochondrial localization. [PMID:11233974](https://pubmed.ncbi.nlm.nih.gov/11233974/) “Here we describe the identification of two candidate RNA ligases (48 and 52 kDa) that are core catalytic components of the T. brucei ribonucleoprotein editing complex. Both enzymes share homology to the covalent nucleotidyl transferase superfamily and contain five key signature motifs, including the active site KXXG. In this report, we present data on the proposed 48 kDa RNA editing ligase. We have prepared polyclonal antibodies against recombinant 48 kDa ligase that specifically recognize the trypanosome enzyme. When expressed in trypanosomes as an epitope-tagged fusion protein, the recombinant ligase localizes to the mitochondrion, associates with RNA editing complexes, and adenylates with ATP.”

The module's [insertion-editing variant](../../../modules/kinetoplastid_mitochondrial_rna_editing_ligases.yaml) captures the activity of a purified subcomplex. [PMID:14536071](https://pubmed.ncbi.nlm.nih.gov/14536071/) “The Trypanosoma brucei editosome catalyzes the maturation of mitochondrial mRNAs through the insertion and deletion of uridylates and contains at least 16 stably associated proteins. We examined physical and functional associations among these proteins using three different approaches: purification of complexes via tagged editing ligases TbREL1 and TbREL2, comprehensive yeast two-hybrid analysis, and coimmunoprecipitation of recombinant proteins. A purified TbREL1 subcomplex catalyzed precleaved deletion editing in vitro, while a purified TbREL2 subcomplex catalyzed precleaved insertion editing in vitro.” Its partner composition is reported separately. [PMID:14536071](https://pubmed.ncbi.nlm.nih.gov/14536071/) “The TbREL2 subcomplex had a different composition, contained the TbMP57 terminal uridylyl transferase, and appeared to be coordinated by the TbMP81 zinc finger protein.” Whether individual insertion sites specifically require REL2 in vivo remains open. [PMID:12748175](https://pubmed.ncbi.nlm.nih.gov/12748175/) “Together with the evidence that down-regulation of REL2 has no effect on cell growth or on RNA editing in vivo or in vitro, these data suggest that the REL1 RNA ligase may be active in vivo in both U-insertion and U-deletion editing. The in vivo biological role of REL2 remains obscure.”

The localization atlas used the TREU927 SmOxP9 line. [PMID:36804636](https://pubmed.ncbi.nlm.nih.gov/36804636/) “Trypanosoma brucei brucei TREU927 was selected for our protein localization database as it is the original genome strain72 with a high-quality reference genome supported by community annotation11,73. We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” In [PMID:36804636, Supplementary Data 2, TableS3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx), A5494 is “Tb927.1.3030”, N5494 is “mitochondrion”, O5494 (fainter than parental) and P5494 (classified as faint) are both “y”. Q5494 is “tagging attempted” and Y5494 is empty. The [TrypTag locus record](https://tryptag.org/database/Tb927.1.3030.json) agrees and links the C-terminal image data to plate L3937, imaging well D2. The atlas does not settle the older kinetoplast call.

The [ARBA rule](https://rest.uniprot.org/arba/ARBA00092067) uses a FunFam and taxon condition. The experimental kinetoplast annotation predates the published atlas, and its original evidence remains unresolved. The [gene evidence file](REL2-evidence.yaml) gives the atlas cells and the EC and subcellular-location mappings. The review accounts for all 17 deposited annotations, including the two separate kinetoplast rows.
