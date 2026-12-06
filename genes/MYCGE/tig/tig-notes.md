# tig (MG238, P47480) notes — Mycoplasma genitalium G37

Part of batch 2 of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898)
essentiality-mismatch reviews: the model predicts that disrupting tig is lethal or
near-lethal, yet a transposon disruption strain exists (Glass et al. 2006, PMID:16407165).

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `trigger factor Mycoplasma` | 221 (top 20 read) | PMID:10824113 (Bang 2000, PPIase and refolding catalysis by M. genitalium TF), PMID:12054805 (Vogtherr 2002, NMR structure of the M. genitalium TF PPIase domain); PMID:12871171 (immunophilin structure review, background); the rest are unrelated uses of "trigger" |
| `trigger factor DnaK synthetic lethal` | 10 | PMID:10458167 (Deuerling 1999), PMID:14726952 (Genevaux 2004), PMID:14960329 / PMID:16021693 (Vorderwülbecke 2004, duplicate publication), PMID:15175291 (Kramer 2004 domain dissection), PMID:14729669 (Kramer 2004 PPIase-dead F198A), PMID:12224648 (Reyes 2002, B. subtilis), PMID:36726573 (Matavacas 2022, B. subtilis), PMID:11743733 (Maier 2001), PMID:39286860 (rpoB suppressor, not used) |
| `Mycoplasma pneumoniae chaperone DnaK trigger factor` | 1 | PMID:17720337 (M. synoviae immunogenic proteins; TF is abundant; not used) |
| `Mycoplasma pneumoniae essential genes transposon sequencing` | 4 | PMID:10591650 (Hutchison 1999 screen, abstract), others not about tig |
| `Breuer essential metabolism minimal cell JCVI-syn3A` | 3 | PMID:30657448 (Breuer 2019 syn3A; full text cached, metabolism only, does not mention tig/trigger factor) |

Also looked up PMID:24812405 (Saio 2014, TF unfoldase/holdase structure, E. coli),
cited by the P. putida tig review for the protein-unfolding row.

Not obtained: Glass 2006 full text and its supplementary insertion-site table (PMC
returns no XML for PMC1324956; the PMC supplement download is behind a challenge page;
Europe PMC reports it is not open access). So the insertion position in MG238 is not
known here. Glass 2006 counted an insertion as disruptive only "after the first three
codons and before the 3′-most 20% of the coding sequence" (read from the PMC article
page, not cached). Hutchison 2016 (PMID:27013737, syn3.0) and Lluch-Senar 2015 (M.
pneumoniae essentiality) supplementary gene tables were not available offline, so whether
tig is kept in syn3.0/syn3A or essential in M. pneumoniae is not established here.

## Identity and sequence

- 444 aa, PE 1. HAMAP MF_00303 Trigger_factor_Tig; NCBIfam TIGR00115; PANTHER
  PTHR30560:SF3; Pfam Trigger_N (PF05697), FKBP_C (PF00254), Trigger_C (PF05698).
  Three-domain trigger factor architecture: N-terminal ribosome-binding domain, central
  FKBP-type PPIase domain (170-255), C-terminal chaperone domain.
- The ribosome-binding signature motif GFRxG (E. coli GFRKG, residues 43-47) is present as
  GFRPG at residues 46-50 (checked against the UniProt sequence).
- NMR structure of the PPIase domain (PDB 1HXV): FKBP fold, minimal; FK506 does not bind
  [PMID:12054805 "As predicted, the PPIase domain of the trigger factor adopts the FK506
  binding protein (FKBP) fold."].

## Experimental evidence on the M. genitalium protein itself

Bang et al. 2000 (PMID:10824113, abstract only in cache):
- The only PPIase activity in M. genitalium extracts is trigger factor
  ["We showed that this is solely attributed to a single enzyme activity, the trigger
  factor."].
- PPIase activity resides in the central domain ["Characterization of this enzyme revealed
  that its PPIase activity resides in a central 12-kDa domain."].
- Full-length TF catalyses protein refolding much more efficiently than the isolated PPIase
  domain ["the complete trigger factor catalyzed protein refolding towards a model protein
  500-fold more efficiently than the isolated central PPIase domain"].
- Expressed in E. coli it associates with GroEL/GroES after induction of misfolding.
- Conclusion ["trigger factor of M. genitalium is the single folding isomerase of this
  organism, which harbors an enzymatically active PPIase domain"].

So the PPIase activity (GO:0003755) is shown for this protein, not only inferred from the
family; GOA carries it only as IBA and IEA. An IDA row from PMID:10824113 for GO:0003755
(and arguably protein folding chaperone) is a curation gap upstream, not a knowledge gap.

Not shown in M. genitalium: ribosome binding, cotranslational action, in vivo chaperone
function, localisation. These rest on the family (E. coli TF) and on conserved sequence.

## Ortholog genetics: TF is dispensable when DnaK is present

- E. coli: Δtig has no growth or folding defect; Δtig ΔdnaK is synthetically lethal at
  30-37 °C [PMID:10458167 "delta tig::kan mutants lacking trigger factor have no defects in
  growth or protein folding. However, combined delta tig::kan and delta dnaK mutations cause
  synthetic lethality."]. Even the double mutant survives at low temperature or with extra
  GroEL/ES [PMID:14726952; PMID:14960329].
- The PPIase activity is not required for TF's folding function in vivo: F198A
  PPIase-dead TF complements Δtig ΔdnaK [PMID:14729669 "We conclude that the PPIase activity
  is not required for the function of TF in folding of newly synthesized proteins."]. The
  ribosome-binding N domain alone complements [PMID:15175291].
- B. subtilis: even Δtig ΔdnaK is viable [PMID:12224648; PMID:36726573 "We show that combined
  deletion of dnaK and tig in B. subtilis is non-lethal, but causes a severe pleiotropic
  phenotype"]. B. subtilis is a Firmicute, the closest well-studied relative of the
  Mollicutes.
- E. coli TF can act as unfoldase/holdase on substrates [PMID:24812405 "by acting as
  unfoldases and holdases, prevent the aggregation and premature (mis)folding of unfolded
  proteins"].

M. genitalium encodes the DnaK system (DnaK MG305, DnaJ MG019, GrpE MG201) and GroEL/GroES
(MG392/MG393); the whole-cell model itself lists these (ProteinFolding.m). So the
redundancy that makes tig dispensable in E. coli and B. subtilis is present in M. genitalium.

## Whole-cell model (Karr 2012) and the mismatch

Model assignment (CovertLab/WholeCell, commit 6cdee6b355aa0f5ff2953b1ab356eea049108e07,
src/+edu/+stanford/+covert/+cell/+sim/+process/ProteinFolding.m, header documentation):

- "Trigger factor (Tig, MG_238_MONOMER) ... We model trigger as required for the proper
  folding of all proteins."
- "The chaperones (except Tig, which all protein monomers require) and prosthetic groups
  required to fold each protein were reconstructed from the literature".
- Translation.m documentation also lists "at least one trigger factor available" among the
  conditions for translation termination.
- No metabolic reaction is assigned to tig.

So the model treats TF as an absolute, non-redundant requirement for folding of every
newly made protein monomer (and, per Translation.m docs, for termination). The functional
assignment (ribosome-associated cotranslational folding chaperone) agrees with the
reviewed annotation; what the model gets wrong is the hard-coded necessity. DnaK and GroEL
are modelled only for their specific substrate lists, with no ability to substitute for TF.

Simulated tig disruption (data/deletionStrainSimulations.json): 6/6 strains growth
0.040-0.050 h-1 vs wild type about 0.16 h-1, all "Terminated without division". The model's
own Figure 6B class of "decreasing growth due to diminishing protein content" fits:
pre-existing folded proteins are diluted and no new protein matures.

Measured tig disruption strain (data/singleGeneDeletions.xls in the same repository; the
Karr lab growth measurements, 3 replicates, plate 56.1): mean doubling time 10.88 h (SD 1.78)
vs wild type 9.03 h (SD 0.89, 9 replicates); normalised 1.20. So the strain is viable and
grows about 20% slower than wild type. This is a mild fitness cost, as for E. coli/B.
subtilis Δtig.

### Weighing explanations a-e

- (a) Insertion did not inactivate tig: cannot be excluded because the insertion site was
  not retrieved. But a reproducible ~20% slower doubling is consistent with real loss, and
  every characterised bacterium tolerates tig loss, so (a) is not needed to explain viability.
- (b) Another gene product does the job: supported by analogy. DnaK/DnaJ/GrpE and GroEL/ES
  are encoded; in E. coli they take over TF's substrates (more nascent chains bind DnaK in
  Δtig cells, PMID:10458167). Not shown in M. genitalium.
- (c) Model's function assignment wrong or over-specific: the function is right; the
  model's rule "Tig required for all proteins" over-specifies the dependence.
- (d) Function real but not essential; model hard-codes a requirement the cell lacks:
  best supported. TF has demonstrated PPIase/refolding activity in M. genitalium
  (PMID:10824113), but TF is nonessential in E. coli and B. subtilis, and the M.
  genitalium strain grows nearly normally. Explanations (b) and (d) are the same story
  from two sides.
- (e) Later screens disagree: not established; syn3.0/syn3A and M. pneumoniae
  gene-level tables not checked (see above).

Verdict: (d) with (b) as the mechanism; the model's hard-coded absolute TF requirement
is the cause of the false lethal prediction.

## Annotation decisions (summary)

- PPIase activity (IBA, IEA): ACCEPT; shown for this protein (PMID:10824113). Core MF
  together with chaperone activity, but note the E. coli result that PPIase activity is not
  needed for in vivo folding function.
- protein folding chaperone (IBA): ACCEPT (refolding catalysis, PMID:10824113).
- ribosome binding (IBA): ACCEPT (GFRPG motif, Trigger_N domain; not shown in MG).
- 'de novo' cotranslational protein folding (IBA): ACCEPT.
- protein folding (IEA): MODIFY to GO:0051083; the row's TF-specific UniRule/InterPro
  evidence supports the cotranslational term.
- protein unfolding (IBA): KEEP_AS_NON_CORE (E. coli unfoldase/holdase, PMID:24812405).
- protein transport (IEA): MARK_AS_OVER_ANNOTATED; TF does not transport proteins; the
  export link is a historical in vitro observation in E. coli, inferred here only "By
  similarity"; consistent with P. putida review choosing non-core, but here the
  participation test argues against it more strongly in a cell without SecB/periplasm.
- cytoplasm (IEA): ACCEPT (prokaryote).
