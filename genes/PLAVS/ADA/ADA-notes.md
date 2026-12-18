# Sal-1 adenosine deaminase (ADA, PVX_111245, A5KE01)

Ho et al. name Sal-1 as the source of the *P. vivax* enzyme. Table 2 reports turnover of both adenosine and 5′-methylthioadenosine (MTA) by PvADA. The products are inosine and 5′-methylthioinosine (MTI), respectively. The paper describes their subsequent conversion by PNP to hypoxanthine, followed by IMP formation by HGXPRT. The direct Sal-1 evidence establishes both ADA reactions and zinc coordination. Pathway participation is inferred from the sequence of reactions. The paper offers no assay of endogenous PvADA localization or adenosine receptor signaling. [Ho et al., PMID:19728741](https://pubmed.ncbi.nlm.nih.gov/19728741/)

Larson et al. also resolved PvADA structures with bound adenosine and guanosine. A bound guanosine molecule establishes ligand occupancy. It does not establish guanosine turnover, so the two core activities above follow the substrate assays. [Larson et al., structural study](https://doi.org/10.1016/j.jmb.2008.06.048)

## Annotation snapshot

On 2026-12-18 the repository QuickGO fetcher returned all 12 annotations for A5KE01, including the current display label for GO:0043103. The initial snapshot had used a local label fallback during a display-field outage. The GO IDs, qualifiers, evidence, references and supporting identifiers match across the two snapshots. Two rows are IDA, ten are electronic, and none is IBA. The UniProt snapshot is Swiss-Prot entry version 97, sequence version 1. [QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A5KE01)

The following fields are transcribed from the two indicated GO stanzas, in source order, with intervening fields omitted. [GO source at 1eb11410aabdc8a90aeb1bfd46bda615410b9f55](https://github.com/geneontology/go-ontology/blob/1eb11410aabdc8a90aeb1bfd46bda615410b9f55/src/ontology/go-edit.obo)

```obo
id: GO:0043103
name: obsolete hypoxanthine salvage
is_obsolete: true
replaced_by: GO:0032264

id: GO:0006166
name: obsolete purine ribonucleoside salvage
is_obsolete: true
replaced_by: GO:0106380
```

GO:0046103 captures formation of inosine by ADA. GO:0032264 captures the inferred pathway to IMP through PNP and HGXPRT. GO:0006166 is obsolete, and its replacement GO:0106380 describes purine ribonucleotide salvage at a broader level than IMP salvage.

## PAINT requests

- The PTHR11409 membership table places Sal-1 A5KE01 and 3D7 Q8IJA9 in SF43. The Sal-1 WITH/FROM is the TreeGrafter node PTN000892432. By comparison, QuickGO returns seven IBA rows for reference-proteome 3D7 ADA. Five cite PTN000150817 (adenosine deaminase, adenosine catabolism, inosine biosynthesis, cytosol and the obsolete salvage term). The other two cite PTN000150939. This comparison identifies the likely transfers without assigning IBA to Sal-1. The cytosol call rests on SF43 and the root localization inference. [3D7 QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8IJA9)
- Use the direct Sal-1 MTA assay alongside the *P. berghei* result to assess a narrower GO:0090614 PAINT gain. Human ADA and the avian-parasite ADA tested by Ho et al. do not share this activity. The scope must follow substrate evidence within the tree. The ANKA review covers the *P. berghei* experiment separately. [ANKA ADA review](../../PLABA/ADA/ADA-ai-review.yaml)
- Check the scope of GO:0009897 and GO:0060169 at PTN000150939. Its sole seed for both assertions is human P00813, 17 edges below the eukaryotic node. The node spans Unikonts and Bikonts. Placement in the same enzyme family supports conserved chemistry but does not establish external plasma-membrane localization or receptor regulation in Sal-1. Revisit the obsolete GO:0043103 root assertion and associated loss records when updating the salvage mapping. [Family node evidence](../../../interpro/panther/PTHR11409/PTHR11409-tree-nodes.yaml)

The human ADA review accepts GO:0043103 as live and the PTHR11409 review rates its PTN000150817 assertion SOUND. Those judgements predate the ontology correction documented above. The ANKA ADA review recognizes the obsolete term but requests a CHECK on its graft and retains the broader GO:0009168 as core. Sal-1 resolves the graft to the ancestral assertion and retains GO:0032264 for the upstream pathway contribution. That choice entails GO:0009168 via GO:0006188, so the identical IPR006650 row is TOO_GENERAL here. The difference reflects the retained pathway annotation, with no proposed biochemical difference between the orthologs. [Human ADA](../../human/ADA/ADA-ai-review.yaml) · [PTHR11409 family](../../../interpro/panther/PTHR11409/PTHR11409-review.yaml) · [ANKA ADA](../../PLABA/ADA/ADA-ai-review.yaml) · [QuickGO is_a path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0032264/paths/GO:0009168?relations=is_a)

The two losses at PTN000150819 concern a different subtree. Sal-1 is assigned to SF43, represented under PTN000150939, and the 3D7 comparator retains both cytosol and the legacy salvage term. The cytosol assignment for both Sal-1 core activities is phylogenetic. The two human ecto-ADA assertions at PTN000150939 each have seeds in just one of its two child branches. The Bikont child lacks seed support for those roles. [Node and branch evidence](../../../interpro/panther/PTHR11409/PTHR11409-tree-nodes.yaml)

For taxon 126793 the ontology label is *Plasmodium vivax Sal-1*. The GOA and UniProt display label *Plasmodium vivax (strain Salvador I)* refers to the same strain.

The A5KE01 feature table annotates neither a signal peptide nor a transmembrane segment. This provides no positive support for conventional surface targeting. An extracellular binding partner could in principle recruit a soluble protein, but the Sal-1 study identifies neither a surface partner nor a receptor-signaling readout. The human seed therefore gives insufficient grounds for either transfer. [Swiss-Prot A5KE01](https://www.uniprot.org/uniprotkb/A5KE01/entry)

The native enzyme has a lower turnover number for MTA than for adenosine, but its lower measured Km for MTA partly offsets this difference. From the rounded Table 2 values curated in Swiss-Prot, the catalytic efficiencies are approximately 14,000 and 30,000 per molar per second, respectively. Both reactions have an identified product and a downstream purine salvage route. These observations support physiological substrate specificity while leaving their relative contributions to the cellular purine pool open. [Ho et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2771402/#T2) · [Swiss-Prot A5KE01](https://www.uniprot.org/uniprotkb/A5KE01/entry)
