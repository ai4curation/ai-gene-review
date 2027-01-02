# Drosophila Tab2 (dTAB2, CG7417, galere; A1ZBJ1) curation notes

Manual research with PubMed and the cached `publications/` files; no deep-research provider was
used. `just phylo` was unavailable offline (no IBA rows exist for this gene anyway).

## Identity

- Single fly ortholog of mammalian TAB2/TAB3. UniProt (TrEMBL) lists an N-terminal CUE domain
  (97-141) and a C-terminal RanBP2-type (NZF) zinc finger (763-792), the K63-ubiquitin-binding
  module of human TAB2/TAB3. No curated comment text exists in the entry.

## Imd (PGRP) pathway

- RNAi screen for Attacin induction: [source: PMID:16163390 "We identified seven gene products required for the Attacin response in vitro, including two novel Imd pathway components: inhibitor of apoptosis 2 (Iap2) and transforming growth factor-activated kinase 1 (TAK1)-binding protein (TAB)."]; [source: PMID:16163390 "Neither TAB nor Iap2 is required for Relish cleavage, but may be involved in Relish nuclear localization in vitro"]. The same paper notes an effect on a
  Toll-pathway reporter: [source: PMID:16163390 "TAB RNAi also decreased the Drs reporter activity via the Toll10b-induced Toll pathway"].
- Genome-wide kinetics: [source: PMID:17343912 "Tab2 RNAi abolished the induction of all immune response genes in S2 cells indicating its requirement for signaling both via the Imd and the JNK pathway."]
- Relish phosphorylation: [source: PMID:19497884 "Peptidoglycan recognition protein LC (PGRP-LC), IMD, Fas-associated death domain protein (FADD), DREDD, Uev1a/Ubc13, DIAP2, TAB2, TAK1, and IKKγ were all required for phosphorylation of Relish on serines 528 and 529"].
- PGN-induced JNK and NF-kB: [source: PMID:16311020 "dTAB2 can interact with dTAK1, and stimulate the activation of the JNK and NF-kB signaling pathway."]; [source: PMID:16311020 "silencing of dTAB2 expression by dsRNAi inhibits JNK activation by peptidoglycans (PGN), but not by NaCl or sorbitol."]; [source: PMID:16311020 "These results suggest that dTAB2 is specifically required for PGN-induced activation of JNK and NF-kappaB signaling pathways."]

## Eiger (TNF) - JNK pathway

- [source: PMID:16079232 "In a large-scale screen the Drosophila homolog of TAB2/3 (dTAB2) was identified as an essential component of the Eiger-JNK pathway."]; [source: PMID:16079232 "Genetic epistasis and biochemical protein-protein interaction assays assign an adaptor role to dTAB2, linking dTRAF1 to the JNKKK dTAK1"].
- [source: PMID:20933214 "POSH is likely to act downstream of dTAB2 and upstream of dTAK1 in the TNF-JNK signaling pathway."]

## Antiviral

- Sindbis replicon replication was modestly higher in tab2 heterozygotes: [source: PMID:19763182 "nsP1 mRNA levels were also higher by 1.5, 3.6 and 3.1- folds in flies heterozygous for tab2, ird5 and key respectively compared to levels in wt flies"].

## Decisions

- Accept Imd/PGRP pathway, Gram-negative AMP induction, TNF (Eiger) signaling, signaling adaptor
  activity and the NZF-based ubiquitin binding IEA.
- Non-core: antiviral defense (heterozygote effect, modest) and acts_upstream_of programmed cell
  death (Eiger-induced eye apoptosis is a JNK output).
- NEW: positive regulation of JNK cascade (PMID:16311020, RNAi blocks PGN-induced JNK activation).
