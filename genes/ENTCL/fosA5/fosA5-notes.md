# Notes: fosA5

UniProt accession: A0A346FWD3 (**unreviewed**, TrEMBL; PE 4, predicted; 139 aa).
Source organism: *Enterobacter cloacae*, plasmid pIMP26. CARD/ARO: `ARO:3003209` fosA5; mechanism
`ARO:0001004` **antibiotic inactivation**.

## Identity

The naming paper characterised *fosA5* in an ESBL-producing *E. coli* with a fosfomycin MIC of
512 µg/ml, transferred resistance by conjugation, cloned the determinant (transconjugant and
transformant MICs 512 and 1024 µg/ml), and reports
[source: PMID:25441705 "The fosA5 gene was 420 bp in length and encoded a 139-amino-acid protein that shared 69 to 80% identity with FosA, FosA2, FosA3 and FosA4, and 31, 14 and 25% identity with FosB, FosC and FosX, respectively."].

Two things follow. The **139-residue length matches this entry exactly**, which is a good identity
anchor. And the identity figures put the protein firmly in the glutathione-using FosA group and only
31 % identical to FosB — independent support for the thiol assignment that does not rest on the
protein name.

The isolate was *E. coli* while this accession is from an *E. cloacae* plasmid, so the resistance
claim is recorded as transferred — hence `ISS`.

Worth noting for the project: pIMP26 carries *fosA5* alongside the carbapenemase **IMP-26**, the
cephalosporinase **DHA-1** and the quinolone-resistance gene **qnrB4** — a single plasmid bundling
four unrelated resistance mechanisms.

GOA is **empty** for this accession; the UniProt record's only GO line is the keyword-derived
`GO:0016740`, which never reached GOA. Both rows are `NEW`. This is one of the project's eight
zero-GOA cases.

## Curation decisions (2026-12-26)

### Where the glutathione specificity comes from — not the protein name

UniProt's submitted name does say "glutathione transferase", but that is a `DE` line and CLAUDE.md
does not accept one as support. The specificity is carried instead by the curated **NCBIfam `Fos_GSH`
model**, which is the glutathione-using subset of the family, and by the literature. That distinction
is the whole point here: the project's own spot review found that the fosfomycin **thiol** transferase
ARO node covers FosB as well as FosA, and FosB uses **bacillithiol**, so a glutathione transferase
term propagated family-wide would mis-annotate FosB. The mapping was re-anchored for that reason, and
this review states positively which thiol the protein uses rather than leaving it as a caveat.

### `GO:0004364` is used, with its definitional mismatch recorded

`GO:0004364` glutathione transferase activity is defined as "RX + glutathione = an S-substituted
glutathione + a halide anion + H+" — displacement of a **halide**. FosA opens an epoxide and releases
no leaving group at all
[source: PMID:10360943 "The dimeric enzyme, with the aid of a single mononuclear Mn2+ site in each subunit, catalyzes the addition of glutathione (GSH) to the oxirane ring of the antibiotic, rendering it inactive."]. The term is nevertheless used, because GO applies it as the general
glutathione-conjugation term and this protein is a glutathione transferase by fold, family and
chemistry. The mismatch is raised as a question rather than glossed, and a fosfomycin-specific child is
requested.

### The obsoleted fosfomycin terms — a finding worth the project's attention

GO **used to have** terms for exactly these reactions:

- `GO:0034797` *obsolete* fosfomycin 2-glutathione ligase activity
- `GO:0034798` *obsolete* fosfomycin 2-L-cysteine ligase activity

Both carry the comment *"This term was obsoleted because there is no evidence that this specific
reaction exists"*, and both were filed as `is_a GO:0016877` **ligase** activity, forming carbon-sulfur
bonds. That reads as a classification problem rather than an evidence one: the reaction is a thiol
transfer onto an epoxide, **EC 2.5.1.-**, not an ATP-dependent ligation. A term built as a ligase would
indeed describe a reaction that does not exist — while the transferase reaction is thoroughly
characterised, with published kinetics. So the right request is a transferase-class replacement, not a
re-creation of the obsoleted terms.

### Evidence codes

Both rows are **ISS**. Nothing has been assayed on this accession; the claim is transferred from
characterised FosA-group members on the strength of the curated family assignment, and the review says
so rather than implying measurement.

### Not asserted

No metal-binding row, although FosA needs Mn2+ and a monovalent cation and the ligands His7, His67 and
Glu113 are known for the characterised enzyme. This accession's record carries no metal feature and the
residues have not been checked against its sequence, so the point is a question and an experiment, not
an annotation.

## Addendum: deep research

A working provider exists for this repo — `just deep-research-claude-code <organism> <GENE>` — which
was not used when this review was finalised. Not retrofitting it was a coordinating decision about
work already pushed, not a constraint from CLAUDE.md: CLAUDE.md says to "Generate missing research
only", and this gene's research *is* missing, so the rule points toward generating it rather than
against. That is why the backfill is a live follow-up and not a closed question. Recorded here so the
gap is visible rather than silent.
