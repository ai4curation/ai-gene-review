# MACROD2 (human, A1Z1Q3) review notes

## Sources and literature search

No provider deep research was run for this gene. I reviewed MACROD2 from:
- the fetched UniProt record (MACD2_HUMAN);
- the GOA file (21 rows);
- the PANTHER tree extract (`MACROD2-phylo.yaml`, from `just phylo`);
- the literature.

The cached papers come from the GOA and UniProt citations: PMID:21257746, PMID:23474712, PMID:23474714 and PMID:31599159. PubMed searches on MACROD2 and DNA damage, nuclear export and PARP1 haploinsufficiency added PMID:28069995 and PMID:29880585. I looked up PMID:17586838 because it is the source of the mouse IEP brain-development annotation. A PubMed search for MacroD1, MacroD2 and aspartate ADP-ribosyl hydrolase found no paper that separates aspartate from glutamate sites.

Full text is cached for PMID:23474712, PMID:28069995 and PMID:31599159. Only abstracts are cached for PMID:21257746, PMID:23474714, PMID:29880585 and PMID:17586838.

## Biology

### Glutamate-linked mono-ADP-ribosyl hydrolase
- MACROD2 removes glutamate-linked mono-ADP-ribose from PARP1 and PARP10 targets [source: PMID:23474712 "Our biochemical, structural and modeling analyses identify a conserved family of macrodomains that reverse and antagonize cellular glutamate-linked mono-ADP-ribosylation as mediated by PARP1 and PARP10 and are inactive toward lysine- and arginine-linked mono-ADP-ribosylation."].
- The independent study used ARTD10 targets, which are modified on acidic side chains. It did not resolve aspartate from glutamate [source: PMID:23474714 "ADP-ribosyltransferase diphtheria toxin-like 10 (ARTD10, also known as PARP10) mono-ADP-ribosylates acidic side chains"].
- UniProt assigns both the Asp reaction (RHEA:54428) and the Glu reaction (RHEA:58248) from that paper. MACROD1 (Q9BQ69) carries the same pair of reactions.

### O-acetyl-ADP-ribose deacetylase (secondary)
- MACROD2 also deacetylates O-acetyl-ADP-ribose [source: PMID:21257746 "here we demonstrate that the product of the sirtuin reaction OAADPr is a substrate for several related macrodomain proteins: human MacroD1, human MacroD2, Escherichia coli YmdB, and the sirtuin-linked MacroD-like protein from Staphylococcus aureus."].

### Nuclear location and DNA damage response
- MACROD2 is recruited to DNA lesions [source: PMID:23474712 "MacroD2 recruitment to DNA-damage sites in vivo shows a role for this enzyme in PARP1-mediated functions at DNA lesions."].
- After DNA damage it is exported from the nucleus [source: PMID:28069995 "In U2OS cells, endogenous MacroD2 shows nuclear depletion upon DNA damage induced with 1 hour of etoposide treatment, as revealed by immunofluorescence microscopy"].
- Loss-of-function evidence [source: PMID:29880585 "MACROD2 haploinsufficiency alters DNA repair and sensitivity to DNA damage and results in chromosome instability."].

### Brain development (source of the mouse IEP)
- The mouse annotation rests on expression data only [source: PMID:17586838 "In situ hybridisation with the mouse orthologue of C20orf133 showed expression mainly in brain, but also in kidney, eye, inner ear, ganglia of the peripheral nervous system and lung."].

## Annotation decisions

- **Core activity:** GO:0140293 is ACCEPTed on all three evidence codes, as is GO:0051725.
- **Obsolete GO:0140291:** MODIFY to GO:0051725. The glutamate specificity is kept in GO:0140293 among the core functions.
- **GO:0042278 (purine nucleoside metabolic process):** MARK_AS_OVER_ANNOTATED. O-acetyl-ADP-ribose deacetylation neither makes nor consumes a nucleoside.
- **GO:0007420 (brain development):** MARK_AS_OVER_ANNOTATED. The source is a mouse IEP annotation.
- **GO:0019213 (deacetylase activity):** TOO_GENERAL, because GO:0061463 is asserted on another row.
- **GO:0061463:** KEEP_AS_NON_CORE.

## Gap check for the proposed term

Proposed term: "ADP-ribosylaspartate-[protein] hydrolase activity", for RHEA:54428.

Searched on 2026-12-08:
- **File:** the go-ontology working copy at `/home/user/go-ontology/src/ontology/go-edit.obo`.
  - That checkout is on the feature branch `claude/zen-meitner-rsk71c`.
  - File modification time: 2026-12-07 08:07 UTC.
  - Git access to `origin/master` was refused in this isolated worktree.
- **Queries and hits:**
  - `RHEA:54428`, `ADP-ribosylaspartate`: no hits.
  - All non-obsolete names containing `ADP-ribos`: the only hydrolases are for Arg (GO:0003875), Ser (GO:0140292) and Glu (GO:0140293), plus poly(ADP-ribose) glycohydrolase and O-acetyl-ADP-ribose deacetylase. None covers aspartate.
- **OLS cross-check:** the GO query "ADP-ribosylaspartate hydrolase" returned nothing.
- RHEA lists no EC number for this reaction.
- **Parent:** GO:0016798 hydrolase activity, acting on glycosyl bonds. This is the broadMatch target staged in `projects/RHEA/rhea2go.sssom.yaml`.
  - The Ser and Glu siblings sit under GO:0016799 (N-glycosyl), but those linkages are O-linked.
  - The review raises this as a question for GO.
