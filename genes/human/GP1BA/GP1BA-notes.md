# GP1BA (glycoprotein Ib-alpha) — curation notes

Human GP1BA, UniProtKB:P07359. Platelet-receptor batch of the RGD_PATHWAY_ONTOLOGY campaign, with GP1BB,
GP5, ITGA2B and ITGB3. GP9, the fourth GPIb-IX-V subunit, was reviewed earlier in the campaign. Research
by hand; no deep-research provider works for this project.

## A GPCR-mechanism term on a protein with one transmembrane helix

The headline. GP1BA carries `GO:0015057` **thrombin-activated receptor activity** on two TAS rows. The
term's definition settles it, and the mismatch is total:

> A **G protein-coupled receptor** activity that is activated by **cleavage by thrombin**, which exposes a
> **tethered ligand** corresponding to the new N-terminus, which binds to the receptor and activates it.

GPIbα is a **single-pass type I membrane protein** — one transmembrane segment, 532–552 — of the
leucine-rich repeat family. Not a GPCR, and not cleaved by thrombin to expose a tethered ligand.

What it does do is *bind* thrombin, which the record states —
[source: file:human/GP1BA/GP1BA-uniprot.txt "Binding sites for vWF and thrombin are in this part of the protein."] — and which the
cited structural paper establishes beyond doubt:

[source: PMID:12855810 "We have determined the structure of platelet glycoprotein Ibalpha (GpIbalpha) bound to thrombin at 2.3 angstrom resolution and defined two sites in GpIbalpha that bind to exosite II and exosite I of two distinct alpha-thrombin molecules, respectively."]

So the evidence is for binding and the term is for a receptor mechanism this protein lacks. `MODIFY` to
`GO:0002020` protease binding — the most specific available, since **GO has no thrombin binding term**
(checked). The `GO:0070493` pathway row goes with it, as `REMOVE`.

**Second time in two batches.** The previous batch removed `GO:0015057` from F2RL1, the one
protease-activated receptor thrombin does *not* activate. There the term was wrong about the agonist;
here it is wrong about the entire receptor class.

## The same paper, misread a second way

`GO:0042730` **fibrinolysis** (IDA) comes from that same paper. Its closing sentence:

[source: PMID:12855810 "These interactions may modulate alpha-thrombin function by mediating GpIbalpha clustering and cleavage of protease-activated receptors, which promote platelet activation, while limiting fibrinogen clotting through blockade of exosite I."]

**Limiting fibrinogen clotting** is restraint of coagulation — occupying thrombin's exosite I leaves less
thrombin able to make fibrin. Fibrinolysis is the degradation of fibrin *after* it forms, a different
process with different enzymes, and the paper assays none of it. `MODIFY` to `GO:0030195`.

## The presentation concept, a fourth time

That same sentence says GPIbα works "by mediating GpIbalpha clustering and **cleavage of
protease-activated receptors**". So GPIbα is *upstream* of PAR cleavage — it presents thrombin to the
receptors reviewed in the previous batch. That is the fourth gene in three batches whose actual function
is presenting one protein to another: PROZ → SERPINA10, PROCR → the thrombin–thrombomodulin complex, and
now GPIbα → the PARs. Raised as a question against the `GO:0060090` child-term request the anticoagulants
batch filed.

## Other notes

`GO:0007597` blood coagulation, intrinsic pathway looks odd on an adhesion receptor but is **right**:
GPIbα binds factors XI and XII as well as VWF and thrombin. Carried consistently by GP1BB and GP5.

`GO:0038023` is accepted as the core molecular function despite being generic, because GO has no von
Willebrand factor binding term and none for a shear-dependent adhesion receptor. An earlier draft kept it
non-core while naming it in `core_functions` — an inconsistency validation caught.
