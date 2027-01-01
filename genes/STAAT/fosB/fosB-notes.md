# Notes: fosB

UniProt accession: A8Z522 (reviewed, Swiss-Prot; functional content from **HAMAP-Rule MF_01512**).
Source organism: *Staphylococcus aureus* subsp. *aureus* USA300_TCH1516. CARD/ARO: `ARO:3004661`
Saur_FosB; mechanism `ARO:0001004` **antibiotic inactivation**.

## The substantive finding: UniProt names the wrong thiol

The HAMAP-curated FUNCTION comment reads

> Metallothiol transferase which confers resistance to fosfomycin by catalyzing the addition of a
> thiol cofactor to fosfomycin. **L-cysteine is probably the physiological thiol donor.**

The 2013 kinetic study of this very enzyme superseded that:

- [source: PMID:23256780 "In the present paper, we describe detailed kinetic studies of FosB from Staphylococcus aureus (SaFosB) that confirm that bacillithiol (BSH) is its preferred physiological thiol substrate."]
- [source: PMID:23256780 "SaFosB is the first to be characterized among a new class of enzyme (bacillithiol-S-transferases), which, unlike glutathione transferases, are distributed among many low-G+C Gram-positive bacteria that use BSH instead of glutathione as their major low-molecular-mass thiol."]
- [source: PMID:23256780 "The K(m) values for BSH and fosfomycin are 4.2 and 17.8 mM respectively. Substrate specificity assays revealed that the thiol and amino groups of BSH are essential for activity, whereas malate is important for SaFosB recognition and catalytic efficiency."]

Recorded as a **`source_defects`** entry: `OUTDATED_STATEMENT` / `UNIPROT` / `REPOINT`, asserted
`L-cysteine` → corrected `CHEBI:145012` bacillithiol, cause `PRACTICE_CHANGE`, confidence
**`PROBABLE`**. Probable rather than confirmed only because the paper's protein is *S. aureus* FosB
generally rather than demonstrably this strain's allele — same species, same enzyme. Because the
comment comes from a **HAMAP rule**, the fix belongs in MF_01512 and would propagate to every FosB
entry, which is why the `reference_review` marks the record `MISCITED` rather than `VERIFIED`: one
statement is superseded, everything else on it stands.

## `GO:0016765` accepted as the molecular function

For once the available term is exactly as precise as GO allows: its cross-reference is **EC:2.5.1.-**,
which is the EC number on the record, so there is no EC-class tension. It is kept rather than marked
too general because the only more specific terms GO ever had are obsolete — see below.

## The obsoleted fosfomycin terms

`GO:0034797` *obsolete* fosfomycin 2-glutathione ligase activity and `GO:0034798` *obsolete* fosfomycin
2-L-cysteine ligase activity both carry *"This term was obsoleted because there is no evidence that
this specific reaction exists"*, and both were filed as `is_a GO:0016877` **ligase** activity. That is a
classification problem, not an evidence one: the reaction is a thiol transfer onto an epoxide,
EC 2.5.1.-, not an ATP-dependent ligation. A ligase-shaped term really would describe a reaction that
does not exist, while the transferase reaction has published kinetics. Note too that **neither obsoleted
term named bacillithiol** — it had not been identified as the physiological thiol when they were
created. Hence the request for a transferase-class term, not a re-creation.

## `GO:0000287` magnesium ion binding → `KEEP_AS_NON_CORE`

The metal dependence is real — the paper's title says "divalent-metal-dependent" — but two things keep
it off the core function. It is a cofactor requirement rather than the activity the gene exists for; and
**which** metal is unsettled: HAMAP names Mg2+, while the homologous FosA enzymes of the same VOC
superfamily use a mononuclear **Mn2+** site with a monovalent cation, and the kinetic study establishes
only that a divalent metal is required. Keeping the row non-core preserves the claim without asserting
the metal identity, rather than `MODIFY`ing to a metal term the evidence does not pick out.

## `GO:0005737` cytoplasm → `ACCEPT`

Prokaryote, so the eukaryotic cytoplasm policy does not apply and the term is never `TOO_GENERAL` here.
The compartment is also where the activity has to happen: fosfomycin is taken up into the cytoplasm and
its target MurA is cytoplasmic, so the drug must be intercepted there.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
