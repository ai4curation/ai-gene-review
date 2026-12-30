# Kynurenine aminotransferase in Aedes aegypti

KAT (Q17CS8, AAEL004435) produces kynurenic acid from L-kynurenine. Fang et al. detected kynurenic acid with pyruvate as the amino acceptor in the 2002 study. Table 1 also reports activity with 2-oxoglutarate, at 31% of the pyruvate activity under the assay conditions (PMID:12110301, Table 1, “KAT activity, % 25 31 11 90 100”). The protein did not transaminate 3-hydroxykynurenine in that assay. This distinguishes KAT from the mosquito 3-hydroxykynurenine transaminase HKT. The authors detected the KAT transcript throughout development, with higher levels in pupae and adults. [Fang et al., 2002](https://pubmed.ncbi.nlm.nih.gov/12110301/)

The keto-acid screen examined acceptors for kynurenine transamination and their concentration dependence. Assays establish which reactions KAT can catalyze. They do not establish which acceptor carries the most flux in an intact mosquito. The PLP and PMP crystal structures provide direct evidence of cofactor binding by this gene product. [Han and Li, 2004](https://pubmed.ncbi.nlm.nih.gov/15556614/) · [Han et al., 2005](https://pubmed.ncbi.nlm.nih.gov/15853804/)

## Location

The authors predicted a mitochondrial targeting sequence at the N-terminus. The expression experiments tested soluble enzyme activity. They did not localize native AeKAT to a mitochondrial subcompartment. [Fang et al., 2002](https://pubmed.ncbi.nlm.nih.gov/12110301/)

## Candidate PAINT request

The nine Aedes GOA records lack IBA evidence. Aedes KAT and yeast Bna3 (P47039) both map to PTHR43807:SF20. Bna3 carries IBA for GO:0016212 from PTN000203188 and for mitochondrion from PTN000203187. Ask PAINT to check the mosquito placement relative to those nodes. The acceptor-specific mosquito biochemistry and targeting prediction can be evaluated separately. [PTHR43807 entries](../../../interpro/panther/PTHR43807/PTHR43807-entries.csv) · [Bna3 GO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P47039)

## Comparing acceptor assays

Pyruvate was the reference condition for the 2002 comparison. Han and Li varied the concentration of each acceptor and observed inhibition with several, including glyoxylate. The two assays do not establish the most important acceptor in vivo. Figure 1 of the 2004 study reports this acceptor series. Han and Li describe pyruvate and ketoglutarate as “apparently not efficient amino group acceptors for AeKAT” (PMID:15556614, Results). Its Table 1 measures amino-acid donors, generally with 2-oxobutanoate, a separate screen of substrate range. The pyruvate reaction is RHEA:65916, one member of the acceptor series. [Fang et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855842/) · [Han and Li, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855840/) · [Rhea 65916](https://www.rhea-db.org/rhea/65916)


## Donor range and ontology scope

The 2004 enzyme work reported amino-acid donor turnover, including cysteine, tyrosine, glutamine and methionine. The kinetic measurements establish activity in vitro. They do not identify a physiological role for each donor. The review therefore treats this range as in vitro substrate promiscuity and retains kynurenine conversion as the core. Glutamine, methionine and histidine compete with kynurenine, and cysteine changes from stimulation to inhibition with increasing concentration. [Han and Li](https://pubmed.ncbi.nlm.nih.gov/15556614/)

On 2026-12-21 QuickGO searches for both “kynurenine aminotransferase” and “kynurenine transaminase” returned GO:0016212 and GO:0047315. Neither search identified a class for L-kynurenine with the full series of 2-oxo acid acceptors. GO:0140385 provides an amino-acid-specific parent for the proposed grouping. The pyruvate normalization point in Fang et al. does not establish a preferred acceptor in vivo. [Amino acid transaminase activity](https://www.ebi.ac.uk/QuickGO/term/GO:0140385)
