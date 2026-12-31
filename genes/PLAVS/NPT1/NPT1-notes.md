# NPT1 (ApiAT8), P. vivax Sal-1

PVX_081515 encodes Swiss-Prot A5K9W3, a 571-residue protein on chromosome 2. QuickGO returned one Sal-1 annotation on 2026-12-26, a located_in membrane IEA from UniProt SubCell SL-0162. The source maps to GO:0016020. The gene-specific mappings file contains this map and the OMA ortholog record, with their retrieval URLs.

## Assay provenance and substrate range

Lee et al. used PvApiAT8 from a Korean clinical sample for the oocyte experiment. Their P01 structure prediction concerns a different source. Neither establishes that the assayed allele was Sal-1. [PMID:39905186, methods] “Total RNA was extracted as described previously from 1 mL of whole blood of a vivax malaria patient from Republic of Korea4.” [PMID:39905186, abstract] “PvApiAT8 was expressed in Xenopus laevis oocytes and shown to selectively uptake cationic amino acids.” [PMID:39905186, methods] “The tertiary structure of PvApiAT8 was predicted using AlphaFold based on the protein ID (PVP01_0209900)15,16.”

Figure 2A measures arginine uptake into oocytes. Figure 3A supports sodium independence. [PMID:39905186, results] “The uptake rate of [3H] L-arginine in oocytes expressing PvApiAT8 (231.0 ± 28.0 fmol/oocyte/hr) was significantly higher than that observed in control oocytes (60.0 ± 9.0 fmol/oocyte/hr) (Fig. 2A).” [PMID:39905186, results] “After 1 h, the uptake of [3H] L-arginine by PvApiAT8 remained unchanged, confirming its sodium-independent properties (Fig. 3A).”

Figure 4B tests which amino acids compete with arginine. UniProt CC:FUNCTION lists lysine, histidine and ornithine as transported substrates. Competition supports recognition of all three, but lysine has independent ortholog flux evidence and the other two remain open. [PMID:39905186, results] “Significant selectivity was observed for L-arginine, L-lysine, L-ornithine, and L-histidine which significantly inhibited [3H] L-arginine uptake by 99.3%, 98.7%, 70.3%, and 57.5%, respectively (Fig. 4B).”

Swiss-Prot A5K9W3 cites PMID:39905186 for sodium-independent transport, the arginine reaction RHEA:32143 and the apparent Km of 1.5 µM. The oocyte assay establishes the inward direction under the tested conditions. [PMID:39905186, abstract] “PvApiAT8 was sodium-independent and functioned at pH levels between 6.5 and 8.5, with no efflux activity observed.” [PMID:39905186, Results] “Nonlinear regression analysis yielded a Km value of 1.5 ± 0.3 µM and a Vmax of 25.0 ± 4.8 pmol/oocyte/hr (Fig. 4A).”

## Transfer to Sal-1

OMA lists AT8_PLABA (A0A509AE54) as a one-to-one ortholog of A5K9W3. Rajendran et al. measured transport by PbNPT1 in oocytes. Lysine transport is inferred by ISO from PbNPT1. For arginine, PbNPT1 corroborates the direct P. vivax activity and import measurements. Both arginine proposals use IDA on PMID:39905186. [PMID:28205520, results] “To investigate whether the P. berghei homologue of TgNPT1 (PbNPT1) can also transport arginine, we expressed HA-tagged PbNPT1 in Xenopus oocytes (Supplementary Fig. 5d), and measured the uptake of [14C]Arg over 30 min.” [PMID:28205520, results] “Under the conditions of the experiment, oocytes expressing PbNPT1-HA showed a significant, ∼4-fold increase in the uptake of [14C]Arg, relative to uninjected control oocytes (Fig. 8a, P<0.05, Student's t test, n=3; Supplementary Fig. 5e), consistent with PbNPT1 functioning as an arginine transporter.” [PMID:28205520, results] “Uptake of [14C]Lys into oocytes expressing PbNPT1 was increased 4-fold relative to that into uninjected control oocytes (Fig. 8a, P<0.05, Student's t test, n=3; Supplementary Fig. 5f), consistent with PbNPT1 also functioning as a lysine transporter.”

Boisson et al. are the primary source for the P. berghei localization (PMID:21752110, Figure 2B and Discussion). The donor UniProt entry cites that paper for cell membrane. The tracked Boisson abstract covers the phenotype, and the review requests verification of the publisher localization passage. The Sal-1 plasma-membrane row uses ISO. Rajendran et al. cite Boisson for localization and independently corroborate inward flux. The imported generic membrane IEA is TOO_GENERAL. [PMID:28205520, introduction] “PbNPT1 was shown previously to be a plasma membrane protein that is essential for the development of sexual-stage gametocytes14.” [PMID:28205520, results] “The uptake of both [14C]Arg and [14C]Lys into asexual-stage ΔPbnpt1 parasites (isolated from their host erythrocytes by saponin permeabilisation of the host cell and parasitophorous vacuole membranes) was significantly decreased, to 12±3% and 13±1% (mean±s.e.m.; P<0.05, ANOVA, n=3) respectively, of uptake into WT parasites (Fig. 9b).”

Two observations contextualize the transporter. Lee et al. report, “Notably, no homologous transporter was identified in the human genome.” [PMID:39905186, Results] The gametocyte phenotype concerns the rodent parasite. [PMID:21752110, abstract] “Here, we show that a gene coding for a novel putative transporter, NPT1, plays a crucial role in the development of Plasmodium berghei gametocytes.”

## PAINT candidate

UniProt lists PTHR20772:SF2 for A5K9W3. The project’s Sal-1 export survey found no PAINT reference-proteome representation, and the current NPT1 GOA file has no IBA. The PANTHER 19.0 release leaf index returned no exact A5K9W3 leaf. The PTHR20772 entries table places both NPT1 proteins and the Toxoplasma ApiAT5-3 aromatic/neutral amino acid transporter in SF2. A representative to inspect in PAINT is the 3D7 one-to-one ortholog Q8I291 (PF3D7_0104800), the PTHR20772:SF2 leaf AN54 / PTN001462269. Its QuickGO record on 2026-12-26 contains only the generic membrane IEA. A curator could evaluate GO:0061459 for the Plasmodium ApiAT8 lineage using the two uptake studies above. This is a candidate for review, and the leaf identifier does not designate an inferred gain. SF2 membership alone does not resolve substrate specificity or identify an ancestral gain.

To reproduce the leaf lookup, run the following statement against the PANTHER 19.0 release SQLite index. The OMA pairwise ortholog endpoint for A5K9W3 returns Q8I291 with `rel_type` equal to `1:1`. The accession-filtered QuickGO annotation search for Q8I291 returned one row.

```sql
SELECT l.accession, l.family, l.an, n.ptn, n.subfamily
FROM leaf AS l JOIN node AS n USING (family, an)
WHERE l.accession IN ('A5K9W3', 'Q8I291');
```

The configured Perplexity deep-research provider was unavailable. Both transport studies were read in the tracked full-text records.
