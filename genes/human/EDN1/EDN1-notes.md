# EDN1 Curation Notes (Human Endothelin-1, UniProtKB:P05305)

## Summary of Gene Function
- **Gene symbol / ID**: `EDN1` (`UniProtKB:P05305`, `HGNC:3176`)
- **PANTHER family**: `PANTHER:PTHR13874:SF10` (`ENDOTHELIN-1`, within `PANTHER:PTHR13874` `ENDOTHELIN`; root PAINT node `PANTHER:PTN000356323`, clade node `PANTHER:PTN002676936`).
- **Preprohormone processing**: Synthesized primarily by vascular endothelial cells as a 212-amino-acid preproendothelin-1 (signal peptide residues 1-17). Cleaved at dibasic sites by furin-like proprotein convertases to yield the inactive 38-amino-acid intermediate big endothelin-1 (residues 53-90), which is then specifically cleaved at the Trp21-Val22 bond (residues 73-74) by endothelin-converting enzymes (`ECE1`, `ECE2`) to release the mature bioactive 21-residue bicyclic peptide Endothelin-1 (ET-1, residues 53-73), stabilized by two intramolecular disulfide bonds (`Cys53-Cys67` and `Cys55-Cys63`) [PMID:2649896, PMID:1917960].
- **Signaling mechanism**: Mature ET-1 acts as a potent paracrine/autocrine peptide hormone (`GO:0005179` *hormone activity*, child of `GO:0048018` *receptor ligand activity*) that binds with subnanomolar affinity to both the ET-1/ET-2-selective Endothelin-1 receptor (`EDNRA` / ETA, `GO:0031707` *endothelin A receptor binding*) on vascular smooth muscle cells and the nonselective Endothelin B receptor (`EDNRB` / ETB, `GO:0031708` *endothelin B receptor binding*) on endothelial and smooth muscle cells [PMID:1713452, PMID:8982507, Reactome:R-HSA-388560]. Agonist-bound `EDNRA` and `EDNRB` couple primarily to heterotrimeric Gq/11 proteins (`GNAQ`/`GNA11`) to stimulate phospholipase C-beta (`PLCB1`/`PLCB4`), generating inositol 1,4,5-trisphosphate (IP3) and diacylglycerol (DAG) and mobilizing intracellular Ca2+ (`GO:0086100` *endothelin receptor signaling pathway* and `GO:0160135` *phospholipase C-activating endothelin receptor signaling pathway*) [PMID:1917960].
- **Physiological and developmental roles**: Potent vasoconstrictor and positive regulator of arterial and venous smooth muscle contraction (`GO:0014826`, `GO:0045987`) that maintains systemic arterial blood pressure (`GO:0003100`) [PMID:2649896, PMID:8982507]. During embryogenesis, `EDN1` signaling through `EDNRA` on cranial neural crest cells is essential for first and second pharyngeal arch patterning (`GO:0060021` *roof of mouth development*, `GO:0060037` *pharyngeal system development*, `GO:0048706` *embryonic skeletal system development*); pathogenic `EDN1` variants cause auriculocondylar syndrome 3 and isolated question-mark ears [PMID:24290376].

## Ligands in Signaling Pathways Assessment (Tranche 4C)
- In human GOA, `EDN1` carries `GO:0086100` (*endothelin receptor signaling pathway*, IDA `PMID:16820593` and `PMID:9492062`, IMP `PMID:19086031`, and IEA `GO_REF:0000107`) and `GO:0005179` (*hormone activity*, IBA `GO_REF:0000033` and IDA `PMID:10770212` and `PMID:2649896`), so `GO:0086100` passes the ligand check in human, mouse, and rat (though zebrafish `edn1` lacks `GO:0086100`).
- However, on the specific child pathway `GO:0160135` (*phospholipase C-activating endothelin receptor signaling pathway*), `EDN1` is missing (Category B gap), even though [PMID:1917960] directly demonstrated that 10 nM human ET-1 (and ET-2 and ET-3) stimulates phospholipase C to increase IP3 mass and mobilize intracellular Ca2+ in human cells. We therefore propose `NEW` (`IC`) for `GO:0160135` (*phospholipase C-activating endothelin receptor signaling pathway*) backed by [PMID:1917960] (inferred from `GO:0031707`, `GO:0031708`, and `GO:0086100`) and link `EDN1` to `MODULE:endothelin_receptor_signaling`.
- For the broader/mis-signed signaling terms `GO:0007166` (*cell surface receptor signaling pathway*, IDA `PMID:1713452`), `GO:0007186` (*G protein-coupled receptor signaling pathway*, IDA `PMID:17078114`), `GO:0007267` (*cell-cell signaling*, IDA `PMID:12379507`), `GO:0023019` (*signal transduction involved in regulation of gene expression*, IDA `PMID:16820593`), `GO:0035556` (*intracellular signal transduction*, IEA `GO_REF:0000107`), and `GO:0160195` (*negative regulation of phospholipase C/protein kinase C signal transduction*, IDA `PMID:16820593`), we use `MODIFY` to `GO:0086100` (*endothelin receptor signaling pathway*) and `GO:0160135` (*phospholipase C-activating endothelin receptor signaling pathway*); and for `GO:0005102` (*signaling receptor binding*, IEA `GO_REF:0000107`) and `GO:0048018` (*receptor ligand activity*, IEA `GO_REF:0000107`), we use `MODIFY` to `{GO:0005179, GO:0031707, GO:0031708}`.

## 2026-12-06 LIGANDS_IN_SIGNALING decision 4

Decision 4 of projects/LIGANDS_IN_SIGNALING.md now applies here, as it already did for EDN2. Receptor-specific binding rows (endothelin A receptor binding GO:0031707, endothelin B receptor binding GO:0031708), the protein-binding IPI rows whose partner is EDNRA or EDNRB, and signaling receptor binding (GO:0005102) are MODIFY to hormone activity (GO:0005179). Hormone activity is a child of receptor ligand activity, has signaling receptor binding as a part, and is the term that fits a secreted endothelin peptide. The IBA rows carry a propagation_review: the endothelin family node places receptor engagement correctly, and only the term is wrong. The separate receptor-binding core functions are merged into the hormone activity core function, whose description now names the receptors.
The receptor ligand activity IEA row (GO:0048018) is now ACCEPT rather than MODIFY: it is the decision-4 ligand term and is informative on its own (maintainer ruling 2026-11-14).

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

EDN1 carried 38 substantive negatives, all `MARK_AS_OVER_ANNOTATED` (plus one unrelated `REMOVE`).
Thirty-three of them are Ensembl Compara projections from rat and mouse *Edn1*, and almost all carry a
variant of one reason: *"Orthology projection (GO_REF:0000107) reflects transcriptional upregulation
of Edn1 by X, not a role of ET-1 in X."*

### The reason describes the evidence correctly and then rejects it

Induction or repression of a gene product by X is GO's standard grounds for **response to X**. The
term says the gene product responds to the stimulus; it does not say the gene product executes a
process the stimulus names. Here the donor evidence code states this outright: of the 33 projected
rows marked in this review, **every one has an experimental rodent donor, and most are `IEP`** — the
code for an assertion made from an expression pattern. Marking a row down because the donor evidence
is expression-based rejects the very evidence type the term is designed to take.

A sample of the donors: `GO:0001666` response to hypoxia (rat IEP PMID:12060564, mouse IMP
PMID:8764295) · `GO:0071559` response to TGF-β (rat IEP PMID:11061980, PMID:8439651) · `GO:1902074`
response to salt (rat IEP PMID:7726830) · `GO:0071372`/`GO:0071373` FSH and LH response (mouse IDA
PMID:19111534) · `GO:0032496` response to LPS (rat IEP PMID:16360659).

### A broken query that returned a confident false negative

Worth recording in full, because it looked like a finding. My first donor scan reported **14 of the 33
terms with "NO DONOR FOUND"** — a clean, tidy result that would have supported most of the existing
marks. It was wrong, and the cause was pagination:

> QuickGO's `pageInfo.total` is the **number of pages**, not the number of records. The record count
> is the top-level **`numberOfHits`**.

Rat *Edn1* has 251 annotations and mouse *Edn1* has 279, i.e. three pages each. I had fetched pages 1
and 2 and read `pageInfo.total: 3` as "3 records, all retrieved". The scan was therefore missing 79
mouse and 51 rat annotations, and every term that lived only in the tail came back as unannotated.

What exposed it: the result was *too clean*. I probed six terms individually, including five of the
fourteen, and **all six had a rodent donor, every one experimental** — `GO:0071456` (rat IEP
PMID:9551744), `GO:0071375` (mouse IDA PMID:19111534), `GO:0071559`, `GO:1902074`, `GO:0071526`
(mouse IMP ×3). Re-run over all 530 annotations with an explicit positive control, the count of rows
without an experimental donor is **zero**.

This is the failure mode `CLAUDE.md` describes for the comparator check — a malformed query returns a
confident, error-free, entirely false absence — arriving by a different route. The lesson generalises:
read `numberOfHits`, and page until the results are exhausted rather than until the field you
*assumed* was a count is satisfied.

### The five rows that are not response-to terms

**`GO:0071526` semaphorin-plexin signaling pathway (#145) → KEEP_AS_NON_CORE.** Marked because *"mature
ET-1 is an orthosteric peptide ligand for the GPCRs EDNRA and EDNRB and does not bind plexins"* — true,
and beside the point: `involved_in` a pathway does not require binding its receptor. PMID:30735130
(eLife 2019) shows ET-1 directing Ednra-expressing sympathetic neurons to the vena cavae, then
*"Endothelin signaling in turn induces expression of the repulsive receptor Plexin-A4, via induction of
the transcription factor MEF2C"*, with misprojection in the absence of either signal and *"the same
anatomical and physiological consequences ... in Ednra+/-; Plxna4+/- double heterozygotes, genetically
confirming functional interaction"*. A double-heterozygote epistasis test, behind three mouse IMP rows.

**`GO:0030185` nitric oxide transport (#66) → MODIFY → `GO:0045019`.** GO defines this as *"The directed
movement of nitric oxide ... by means of some agent such as a transporter"*. PMID:16820593 assayed
nitrate/nitrite in the supernatant of ET-1-treated endothelial cells and NOS protein levels: *"HSVECs
exposed to ET-1 displayed decreased NO production"*, *"eNOS protein expression was reduced after ET-1
treatment"*. That is negative regulation of NO **biosynthesis**, and the term is simply the wrong one —
a lateral correction, not a refinement. (This review separately keeps `GO:0045429` *positive* regulation
of NO biosynthesis as non-core; both directions are real for ET-1, which releases NO through endothelial
EDNRB while impairing eNOS through the PKC pathway studied here. The replacement does not contradict it.)

**`GO:0060070` canonical Wnt signaling pathway (#121) → MODIFY → `GO:0090263`.** The term is individuated
by its initiating pair — *"Wnt binding to its receptor on the surface of a target cell"* — so ET-1 cannot
be `involved_in` it. But the donor IDA measured something the regulation term covers exactly: in
PMID:24722437, *"treatment with endothelin-1 increased total β-catenin and phospho-NF-κB expression in
wild-type glomeruli, but this effect was attenuated in Pod-ETRKO glomeruli"*, and `GO:0090263` is *"Any
process that increases the rate, frequency, or extent of the Wnt signaling pathway through beta-catenin"*.

**`GO:0007005` mitochondrion organization (#35) → MARK stands.** The mouse IDA rests on PMID:27899487:
*"Glomerular endothelial mitochondrial dysfunction was associated with increased glomerular endothelin-1
receptor type A (Ednra) expression and increased circulating endothelin-1 (Edn1)"*, with Ednra blockade
or mitochondrial ROS scavenging preventing the damage. Real, receptor-blockade-controlled causality —
but ET-1 does not organise, divide or fuse a mitochondrion. The form of the term is wrong and GO has no
term for "ligand whose receptor signalling degrades mitochondrial integrity".

**`GO:0070301` / `GO:0097237` (#130, #156, #157) → MARK stands, on reversed grounds.** The experiment runs
the other way from what the term asserts. In PMID:30990108, H2O2 and cinnamaldehyde are TRPA1 **agonists**
and ET-1 is the sensitiser: *"ET-1 sensitizes TRPA1 activated by hydrogen peroxide (H2O2), a
well-established endogenous agonist for"* the channel, and *"ET-1 (100 nM) treatment also significantly
increased magnitude of Ca2+ responses to H2O2 in mouse DRG neurons"*. The responder is the sensory neuron;
ET-1 lowers its threshold through ETAR and PKA. The earlier reason — that the row reflects
peroxide-induced changes in EDN1 levels — mis-describes the experiment too, but reaches the right verdict.

### Two TAS rows: queries, not accusations

`GO:0030195` negative regulation of blood coagulation (#67) and `GO:0045321` leukocyte activation (#103)
are TAS rows on PMID:16820593, which assays neither. A TAS needs only an author statement, which can sit
in a discussion this cached abstract does not include, so both are recorded as `SUSPECTED` / `CHECK`
rather than asserted. The coagulation row may also be sign-inverted: ET-1 lowers NO, NO is antiplatelet,
so ET-1 should favour rather than oppose coagulation. ET-1 does activate leukocytes in other work, so that
row is more likely attached to the wrong reference than false.

### Outcome

30 `KEEP_AS_NON_CORE`, 2 `MODIFY`, 6 `MARK_AS_OVER_ANNOTATED`; 3 source defects (two `CHECK` queries, one
`REPOINT`), 3 new references, 52 quotes verifying. Validation is unchanged at the 2-warning UV baseline,
confirmed by restoring the original file and re-running rather than by a remembered count.
