# TYSND1 evidence notes

## Substrates and catalytic activity

Kurochkin and colleagues demonstrated PTS2 leader removal and limited internal cleavage of PTS1 proteins. Their suggestion that the N-terminal fragment inhibits TYSND1 was subsequently tested. Okumoto and colleagues found that full-length TYSND1 was active, intermolecular self-cleavage inactivated it, and LONP2 bound and preferentially degraded the products. Human S481A lost proteolytic activity in their cellular assays (Fig. 4). The cached paper includes the processing and turnover results in its abstract and introduction. The UniProt mutagenesis record independently indexes the site from that same paper. [Kurochkin et al., PMID:17255948](https://pubmed.ncbi.nlm.nih.gov/17255948/) · [Okumoto et al., PMID:22002062](https://pubmed.ncbi.nlm.nih.gov/22002062/)

Mouse knockout and substrate experiments extend the spectrum to AGPS and PHYH. The earlier cysteine-protease classification quoted in the mouse paper came from inhibitor sensitivity. Human Ser481 mutagenesis and independent mutations of the homologous Arabidopsis DEG15 catalytic triad provide residue-specific evidence for the serine mechanism. The mouse fertility and lipid phenotypes give physiological context for impaired peroxisomal enzyme maturation. [Mizuno et al., PMID:23459139](https://pubmed.ncbi.nlm.nih.gov/23459139/) · [Schuhmann et al., PMID:18952862](https://pubmed.ncbi.nlm.nih.gov/18952862/)

## Location and interactions

Reactome lists the cytosolic protein among PEX5 cargos in both the docking and translocation reactions. The transported protease acts in the matrix. The YTS membrane proteome establishes recovery after fractionation, but the available abstract gives no TYSND1-specific membrane-association test. The BioPlex ARHGEF39 interaction and LONP2-mediated turnover come from different experiments. [Reactome cytosolic TYSND1](https://reactome.org/content/detail/R-HSA-9033586) · [Ghosh et al., PMID:19946888](https://pubmed.ncbi.nlm.nih.gov/19946888/) · [Huttlin et al., PMID:33961781](https://pubmed.ncbi.nlm.nih.gov/33961781/)

## Family alignment and isoforms

The active-site table maps human canonical H372, D408 and S481 to alignment columns 387, 469 and 546 (one-based) of PANTHER 19.0. Each leaf row was embedded in its release sequence to recover residue numbering. A gap denotes an unaligned position. For the two Paramecium sister copies, the release sequences were also checked against the corresponding UniProt FASTA records. The sequence argument applies to the catalytic activity. A possible noncatalytic role in processing remains open for the divergent copy. The canonical human protein retains the triad and ends in SKL. The alternative splice product annotated by UniProt lacks residues 399–566 of the canonical sequence, including Ser481 and the targeting signal. Its localization and activity have not been established by the canonical-protein experiments. [UniProt Q2T9J0](https://www.uniprot.org/uniprotkb/Q2T9J0/entry)

## Sources and reproducibility

The [manual research synthesis](TYSND1-deep-research-manual.md) records the assays behind the positive effect on oxidation, PEX5 cargo association, membrane-fraction recovery and plant substrate processing. The human S481A annotation cites the loss of self-cleavage that can be checked in the committed sources.

To reproduce the [active-site comparison](../../../interpro/panther/PTHR21004/PTHR21004-active-site.yaml), run `just fetch-panther-release` and then `uv run python interpro/panther/PTHR21004/active_site_check.py` from the repository root. Each leaf includes the persistent identifier and event of its immediate parent. A question mark after a residue denotes an unresolved full-length position. Of the 74 leaves with H/D/S, 73 have unambiguous positions for all three residues.
