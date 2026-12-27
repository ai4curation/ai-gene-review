# flgM (P39809, BSU16210) — curation notes

CACAO batch 4, and the one gene in the tranche that is not a structural part of the
flagellum. One CACAO row, IMP from PMID:25313396: sigma factor antagonist activity.
Sound. Two rows, both accepted; no removals, no demotions, no source defects.

This is the paper's **subject**, not one of its screened components, so the evidence
here is about the protein's own regulatory function rather than about a swarming
phenotype. It is also the only CACAO row in the fifteen-gene batch that is a molecular
function rather than a process.

## The mechanism, and why it makes the batch coherent

FlgM binds sigma-D and stops it directing transcription of the late flagellar genes,
including the filament. The coupling to assembly state works because FlgM is itself a
**substrate** of the export apparatus: it is secreted through the machine whose
construction it delayed, then degraded outside the cell by Epr and WprA, which relieves
the inhibition.

That is why the other fourteen reviews in this batch keep saying "defective for
swarming *and* for sigma-D-dependent gene expression". The screen's readout for
hook-basal body completion is FlgM secretion, measured through sigma-D activity. The
whole batch is, in effect, fourteen structural genes assayed through this one
regulator.

## Two notable restraints

**No `NEW` process row for secretion.** The paper's headline finding is that this
protein is secreted by the export apparatus — but being the thing exported is not
participation in exporting. The project's rule on `NEW` is explicit that being consumed
by a process, or being required for it, is not doing any of its work, and the entity
that performs the export is the apparatus. So no secretion row, and this is recorded
rather than passed over silently, because the temptation here is real: the secretion is
not incidental, it *is* the regulatory mechanism.

**No extracellular component row either**, though it would be literally true and
directly evidenced. The protein functions in the cytoplasm; its extracellular
appearance is its disposal. A `located_in` row would read as though it had an
extracellular role. Raised as a `suggested_questions` entry rather than decided
unilaterally, since a curator may reasonably want the fate captured somewhere.

## The process term is accepted, not demoted

`GO:0045892` negative regulation of DNA-templated transcription, from IPR007412
("Anti-sigma-28 factor, FlgM"), might look like a candidate for `TOO_GENERAL` beside a
specific molecular function. It is not: a search of GO returns `GO:0016989` sigma factor
antagonist activity, `GO:1903865` its complex and `GO:0045152` antisigma factor binding
— all molecular function or component — and **no process term** for sigma-factor-mediated
repression. So every bacterial anti-sigma factor sits on the same general process term as
every other repressor. The mechanism is carried by the molecular function; the process
row is the correct general term rather than one left too general by an incomplete
mapping, and nothing more specific is asserted in this review that would entail it.
Raised as a second `suggested_questions` entry.
