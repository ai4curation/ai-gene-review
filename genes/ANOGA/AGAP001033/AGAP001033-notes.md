# AGAP001033 (Q7QHX4), Anopheles gambiae

QuickGO returned zero annotations for UniProtKB:Q7QHX4 on 2026-12-27. An exact-identifier search of Europe PMC found AGAP001033 in the X-island study, where the authors mapped differences across a chromosomal region. The GOA file contains only its header. Searching Europe PMC titles and abstracts for Anopheles together with AGAP001033, Q7QHX4, mab-21 or MAB21 returned zero hits. The unrestricted identifier search returned three records. No locus-specific assay of molecular function, process or localization was identified. The research providers were unavailable, so the search and primary-source checks were performed directly.

## Evidence in mosquitoes

Table 3 places the T339S difference at AGAP001033. The table lists the position, alleles, codon change and then gene name. The next change, T281M, belongs to AGAP001050. PMID:25880677, Table 3, “Protein coding changes identified between the RbMM and RbSS strains confirmed in sympatric field populations of An. coluzzii and gambiae s.s.” and “19815325ATAcg/Tcg (T339S)AGAP001033 (mab-21 like protein)”. The authors associated mating preference with the region as a whole. PMID:25880677 reports “We show through genetic analyses of transferred sperm that recombinant females consistently mated with matching island-type males thereby associating assortative mating genes with the X-island of divergence.” and “Within the island, 20 unique protein-coding changes affecting 12 genes were identified between the two sibling species.” The suggested sensory-development role of AGAP001033 in the Discussion was not tested at this locus.

## Comparative evidence

In nematodes, mab-21 influences the identity of a particular male sensory ray. PMID:11500979 states “The male tail sensory rays in Caenorhabditis elegans are complex copulatory structures, the normal patterning of which requires a number of regulatory genes. Among them, mab-21 specifies the identity of sensory ray 6.”

The human MAB21L1 study tested protein produced in bacteria. PMID:36413568, Methods, “Wild-type human MAB21L1 and the substitution p.(Arg51Leu) were amplified from control and patient DNA respectively and cloned in frame into the pGEX 6P1 vector (GE LifeSciences). Purified protein was isolated from induced E. coli strain BL21 cultures as outlined in Supplemental Materials and Methods. Human OAS1 protein was used as a positive control in the enzymatic assay.” The negative result is specific to the reaction conditions. PMID:36413568, Results, “However, no MAB21L1-associated nucleotidyltransferase activity was detected using various nucleoside triphosphates as a substrate along with DNA or RNA as activator molecules (Fig 2A).” This study supplies no mosquito activity assignment.

## PANTHER and the annotation gap

The reviewed UniProt entry reports a MAB-21 family protein with an uncertain start at Met-1 or Met-7. In the release-19 PTHR10656 tree, Q7QHX4 is leaf PTN001320014. Its sister Q5TW90 (AGAP001034) is PTN001320015. Their parent PTN008503027 is a duplication. Both fly leaves descend from a separate duplication, PTN008503026. The two species meet at Diptera speciation node PTN001639525. The worm leaf Q20054 (PTN000069536) is outside the dipteran clade.

I intersected the persistent node identifiers on the root-to-Q7QHX4 path with the node column in PTHR10656-paint.tsv. The intersection was empty. The tree contains the mosquito gene but has no existing ancestral annotation to export to it. A PAINT assessment of developmental function would have to distinguish the duplicated copies.

The committed PTHR10656 entries place reviewed Q7QHX4 and Q5TW90 in SF70 and the fly cGLR1 and cGLR2 proteins (A1ZA55 and A8DYP7) in SF42. The PAINT table records the GO:0061501 gain at PTN000838114 with two fly seeds. Together with the release-tree path above, this supports leaving the mosquito paralogs without that activity. The target UniProt record lists the paired Pfam signatures PF03281 and PF20266 and InterPro entries IPR046903, IPR046906 and IPR024810. None of these three InterPro IDs has a line in the repository's InterPro2GO mapping. The signatures identify the family architecture without resolving substrate or reaction.

The empty core-function list reflects the unresolved biology. The review is DRAFT because the validator flags this list. There are no pending annotation decisions.
