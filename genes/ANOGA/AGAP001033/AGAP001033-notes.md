# AGAP001033 (Q7QHX4), Anopheles gambiae

QuickGO returned zero annotations for UniProtKB:Q7QHX4 on 2026-12-27. An exact-identifier search of Europe PMC found AGAP001033 in the X-island study, where the authors mapped differences across a chromosomal region. The GOA file contains only its header. Searching Europe PMC titles and abstracts for Anopheles together with AGAP001033, Q7QHX4, mab-21 or MAB21 returned zero hits. The unrestricted identifier search returned three records. No locus-specific assay of molecular function, process or localization was identified. The research providers were unavailable, so the search and primary-source checks were performed directly.

## Evidence in mosquitoes

Table 3 places the T339S difference at AGAP001033. The table lists the position, alleles, codon change and then gene name. The next change, T281M, belongs to AGAP001050. PMID:25880677, Table 3, “Protein coding changes identified between the RbMM and RbSS strains confirmed in sympatric field populations of An. coluzzii and gambiae s.s.” and “19815325ATAcg/Tcg (T339S)AGAP001033 (mab-21 like protein)”. The authors associated mating preference with the region as a whole. PMID:25880677 reports “We show through genetic analyses of transferred sperm that recombinant females consistently mated with matching island-type males thereby associating assortative mating genes with the X-island of divergence.” and “Within the island, 20 unique protein-coding changes affecting 12 genes were identified between the two sibling species.” The suggested sensory-development role of AGAP001033 in the Discussion was not tested at this locus.

## Comparative evidence

In nematodes, mab-21 influences the identity of a particular male sensory ray. PMID:11500979 states “The male tail sensory rays in Caenorhabditis elegans are complex copulatory structures, the normal patterning of which requires a number of regulatory genes. Among them, mab-21 specifies the identity of sensory ray 6.”

The human MAB21L1 study tested protein produced in bacteria. PMID:36413568, Methods, “Wild-type human MAB21L1 and the substitution p.(Arg51Leu) were amplified from control and patient DNA respectively and cloned in frame into the pGEX 6P1 vector (GE LifeSciences). Purified protein was isolated from induced E. coli strain BL21 cultures as outlined in Supplemental Materials and Methods. Human OAS1 protein was used as a positive control in the enzymatic assay.” The negative result is specific to the reaction conditions. PMID:36413568, Results, “However, no MAB21L1-associated nucleotidyltransferase activity was detected using various nucleoside triphosphates as a substrate along with DNA or RNA as activator molecules (Fig 2A).” This study supplies no mosquito activity assignment.

## PANTHER and the annotation gap

The reviewed UniProt entry reports a MAB-21 family protein with an uncertain start at Met-1 or Met-7. In the release-19 PTHR10656 tree, Q7QHX4 is leaf PTN001320014. Its sister mab-21 (Q5TW90) is PTN001320015. Their parent PTN008503027 is a duplication. Both fly leaves descend from a separate duplication, PTN008503026. The two species meet at Diptera speciation node PTN001639525. The worm leaf Q20054 (PTN000069536) is outside the dipteran clade.

The committed human cGAS lineage in `genes/human/CGAS/CGAS-phylo.yaml` places PTN000838114 (134 leaves) immediately below duplication PTN000069344 in the 289-leaf PTHR10656 tree. I checked the paths to both mosquito leaves in the same release using `PantherRelease().tree("PTHR10656")` and `tree.lineage(tree.an_of[leaf])`. Both paths pass through PTN000069344 and its other child, PTN002579589. Neither mosquito path intersects any node in the committed PAINT table. A PAINT assessment of developmental function would have to distinguish the duplicated copies.

The full seed field for the GO:0061501 gain at PTN000838114 in `interpro/panther/PTHR10656/PTHR10656-paint.tsv` is:

`FB:FBgn0034047|FB:FBgn0050424|MGI:MGI:2442261|UniProtKB:A7SFB5|UniProtKB:D6WI29|UniProtKB:I3LM39|UniProtKB:Q8N884|ZFIN:ZDB-GENE-090313-23`

The two fly genes, mouse, sea anemone (A7SFB5), beetle (D6WI29), pig (I3LM39), human (Q8N884) and zebrafish support a deep ancestral gain. Its placement after the duplication limits inheritance to descendants of PTN000838114. The two fly cGLRs (A1ZA55 and A8DYP7) are in SF42, whereas Q7QHX4 and Q5TW90 are in SF70 on the sister branch (`PTHR10656-entries.csv`). PAINT also records an IKR loss at the fly leaf PTN000838161 inside the gain clade. That loss applies to the fly leaf alone. The mosquito lineage sits outside the gain, so the PAINT record supplies neither a positive nor a negative activity annotation for AGAP001033.

The target UniProt record lists the paired Pfam signatures PF03281 and PF20266 and InterPro entries IPR046903, IPR046906 and IPR024810. None of these three InterPro IDs has a line in the repository's InterPro2GO mapping. The signatures identify the family architecture without resolving substrate or reaction.

The empty core-function list reflects the unresolved biology. The review is DRAFT because the validator flags this list. There are no pending annotation decisions.
