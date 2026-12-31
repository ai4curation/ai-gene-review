# Anopheles gambiae FucTC

AGAP000365 corresponds to reviewed UniProtKB Q7QF91 (FUTC_ANOGA). Europe PMC on 2026-12-29 returned PMID:26617287 for Anopheles and FucTC, AgFucTC, AGAP000365 or antennal fucosylation. Read the cached full text. The requested Perplexity provider was unavailable.

## Substrate and native product

The study expressed the three mosquito proteins separately in yeast. [source: PMID:26617287 "The three mosquito fucosyltransferase open reading frames (FucT6, FucTA and FucTC) required for the in vivo biosynthesis of the fucosylated N-glycan epitopes were identified in the Anopheles gambiae genome, cloned and recombinantly expressed in Pichia pastoris."]

Purified FucTC distinguishes the two outer-branch acceptors from substrates for the core enzymes. [source: PMID:26617287 "In the case of the purified Lewis-type fucosyltransferase (AgFucTC), the stronger preference for the LacdiNAc (GalNAcβ1,4GlcNAc) over the LacNAc (Galβ1,4GlcNAc) motif was verified and no activity was determined towards GnGn, GnGnF3 or GnGnF6."]

Larval glycomics identified the native epitope. [source: PMID:26617287 "Thus, we demonstrate the presence of a sulphated N-glycan with an antennal β1,3-galactose capping the α1,3-fucosylated LacdiNAc motif."]

Sulphation order remains open. [source: PMID:26617287 "Also, due to a lack of the relevant sulphotransferase, we were also not able to investigate the recombinant AgFucTC activity towards acceptor substrates carrying anionic N-glycans in vitro in order to mimic the in vivo products observed in the glycomic analysis."]

## Mapping and phylogeny

QuickGO on 2026-12-29 returned GO:0017083 and GO:0018392 as the two descendants of GO:0046920 apart from the term itself. Neither names the preferred LacdiNAc reaction. UniProt maps EC 2.4.1.152 and RHEA:14257 specifically to the LacNAc chemistry. The type II topology and Golgi-stack assignment are predictions.

The gene-specific PAINT extract places Q7QF91 in the PANTHER 19.0 PTHR11929 tree at PTN000231818. UniProt cross-references PTHR48438:SF1. Read the IBA against its actual IBD node, PTN000231531. The 16 seeds map below one branch of that node. The nearest seed is the Drosophila core enzyme across duplication PTN008986101. The 2026-08-28 IBD.gaf has no loss of GO:0046920 on this lineage. Neither family annotation establishes antennal specificity.

The accompanying source file preserves the current InterPro2GO, EC2GO and subcellular-location mapping lines and the ancestral IBD record. The current InterPro2GO line for IPR001503 uses GO:0009101. The older shared mapping cache instead lists obsolete GO:0006486.

The rule extracts record one matching input condition set for each ARBA rule. ARBA00085834 includes IPR001503, IPR031481 and PTHR48438:SF1. ARBA00028892 includes IPR001503, IPR031481 and IPR038577. These explain how the annotation was generated. The biochemical and native-glycan observations support the decisions.

The expression host was Pichia pastoris GS115, and AgFucTC was purified from the His/FLAG construct. [source: PMID:26617287 "pPICZα vector constructs were linearised and used to transform Pichia pastoris GS115 competent cells followed by selection on YPDZeo plates [1% (w/v) yeast extract, 2% (w/v) peptone, 2% (w/v) agar, 2% (w/v) glucose, 100 μg/mL zeocin] plates."] [source: PMID:26617287 "The concentrates were either mixed with pre-equilibrated 1 mL of Ni-NTA resin (Qiagen) in case of pPICZαHisFLAG constructs (AgFucT6 and AgFucTC) or with 6 mL of Affi-Gel Blue sepharose (Biorad) for the pPICZαFLAG construct (AgFucTA)."]

## LacNAc as a secondary acceptor

Table I reports relative conversion of the two antennal substrates by purified AgFucTC. The column order is AgFucTA, AgFucT6, AgFucTC. [PMID:26617287, Table I; not found word for word in our copy: GalGal ND 1% 59% (1F) βGNβGN 1% 1% 70% (2F)]. The 59% LacNAc conversion and the much lower activity of the core enzymes on that acceptor support a genuine secondary activity. The percentages describe product formation at the assay endpoint.

UniProt Q7QF91 also records the experimental EC assignment in its description, `DE            EC=2.4.1.152 {ECO:0000269|PubMed:26617287};`. The FUNCTION and CATALYTIC ACTIVITY passages give the corresponding substrate and reaction.

On 2026-12-29 the Rhea SPARQL endpoint returned 79 distinct master reaction equations containing GDP-beta-L-fucose. The search recovered RHEA:14257 on terminal Gal. Screening the equations for terminal GalNAcβ1,4GlcNAc and fucose addition to O-3 of GlcNAc found no exact reaction for the proposed term. QuickGO confirmed GO:0009101 among the ancestors of GO:0006491.
