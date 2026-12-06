# tkt (MG066, P47312) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) mismatch
pilot, batch 2: genes the model predicts to be lethal on disruption although Glass et
al. 2006 (PMID:16407165) isolated transposon mutants. Reviewed together with rpe
(MG112, P47358); see `genes/MYCGE/rpe/rpe-notes.md` for the companion analysis.

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `transketolase Mycoplasma` | 6 | none on MG066; surface-display/plasminogen papers on M. pneumoniae glycolytic enzymes (PMID:26667841, PMID:27616280), proteomics (PMID:24090811), 1963 M. laidlawii glucose metabolism (PMID:14066454) |
| `pentose phosphate pathway Mycoplasma` | 16 | PMID:24595068 (Vanyushkina 2014, Mollicute metabolomics: S7P detected, transaldolase absent), PMID:9439886 / PMID:12133816 (Pollack reviews, abstract only), PMID:30657448 found separately |
| `ribulose-phosphate 3-epimerase Mycoplasma` | 1 | irrelevant (M. mycoides capri immunoproteomics) |
| `essential metabolism minimal cell JCVI-syn3A` | 11 | PMID:30657448 (Breuer 2019, syn3A model; full text; section "A partial bypass to the pentose phosphate pathway") |
| `Mycoplasma pneumoniae essential genes transposon sequencing` | 4 | none with gene-level tkt data in the abstract |
| `Lluch-Senar M[Author] minimal cell essentiality` | 2 | PMID:25609650 (M. pneumoniae essentiality; abstract only in cache; supplementary Table S2 read, see below) |
| `Mycoplasma genitalium metabolic reconstruction Suthers` | 1 | PMID:19214212 (iPS189 FBA model; full text) |
| `Mycoplasma genitalium global transposon mutagenesis Hutchison 1999` | 1 | PMID:10591650 (abstract only; gene table not accessible; not cited). The brief named PMID:10591644 for this paper; PubMed gives 10591650. |
| `Yus E[Author] Mycoplasma pneumoniae metabolism 2009` | 3 | PMID:19965476 (Yus 2009, abstract only; not used for a specific claim) |

No paper assays M. genitalium transketolase (MG066) itself: no enzyme assay, structure or
localisation. All function statements below are inference from sequence and family, plus
the essentiality and growth data discussed.

Glass 2006 insertion sites: not obtainable. PMC1324956 returned a reCAPTCHA page, the
PNAS supplement URL returned 403, Europe PMC reports the article as not open access, and
the PubMed MCP returned no full text. So explanation (a) cannot be checked directly for
the M. genitalium insertion.

## Identity and sequence

- 648 aa, PE 3 (homology). TIGR00232 (bacterial transketolase), PANTHER PTHR43522:SF2,
  PROSITE PS00802 (transketolase signature 2), Pfam Transketolase_N / Transket_pyr / C.
- Catalytic and cofactor residues of E. coli TktA (P27302) are retained (checked on the
  UniProt sequence): His22, His62, His95 (substrate/ThDP), Asp150 and Asn180 (Mg2+/ThDP),
  Glu397 (proton donor). So a canonical ThDP-dependent transketolase, not a degenerate
  paralog. No other transketolase-family protein in the M. genitalium proteome (UniProt
  reviewed entries, organism 243273, queried 2026-12-06), and no DXS (Suthers 2009 gap-fill
  attached a 1-deoxy-D-xylulose-5-phosphate synthase reaction to MG066 by BLAST; that is a
  model assignment, not evidence, and not in GOA).

## Pathway context in M. genitalium (genome inference, UniProt 2026-12-06)

- No oxidative branch (no zwf, gnd/pgl in the reviewed proteome); no transaldolase
  (Mollicutes generally lack tal [PMID:24595068 "Annotation of genome sequence shows that
  Mollicutes lack transaldolase, and this obviously creates a gap in the metabolic branch."]).
- Non-oxidative branch genes present: tkt (MG066), rpe (MG112), rpiB (MG396, probable
  ribose-5-phosphate isomerase B); then prs (MG058) makes PRPP.
- So the only de novo route from glycolytic intermediates to ribose 5-phosphate is
  F6P + G3P -> (Tkt) E4P + Xu5P -> (Rpe) Ru5P -> (RpiB) R5P (plus whatever fate E4P has
  without transaldolase; Vanyushkina et al. detected sedoheptulose 7-phosphate in three
  Mollicutes and proposed a PFK/aldolase S7P route [PMID:24595068 "we detected a unique
  intermediate of transketolase reaction, sedoheptulose-7-phosphate, in all three species
  studied"]). Not shown for M. genitalium.

## Routes to R5P/PRPP that bypass Tkt/Rpe

Present in the genome:
- deoD MG049 (purine nucleoside phosphorylase) and deoA MG051 (thymidine/pyrimidine
  nucleoside phosphorylase; called pdp in Karr 2012) release (deoxy)ribose 1-phosphate
  from nucleosides taken up from the medium.
- manB/cpsG MG053 (phosphomannomutase, PMM/PGM family) is the candidate phosphopentomutase
  (R1P -> R5P): in JCVI-syn3A the homologous putative phosphoglucomutase deoB/0733 is
  assigned phosphopentomutase activity [PMID:30657448 "A strong candidate for
  phosphopentomutase activity is the putative phosphoglucomutase (PGMT) gene deoB/0733."].
  Its activity on R1P has not been tested in M. genitalium.
- deoC MG050 (deoxyribose-phosphate aldolase) breaks dR5P to G3P + acetaldehyde; this
  catabolises deoxyribose, it does not make ribose.
- Free ribose: Karr labels MG040/MG119-MG121 a "Monosaccharide (riboside/galactoside) ABC
  transporter", but no ribokinase is annotated, so free ribose is not an obvious R5P source.
  Suthers 2009's FBA model needed ribose uptake [PMID:19214212 "we also found that D-ribose
  (rib-D) is needed to fuel the truncated pentose phosphate pathway"] - a model requirement,
  not an observation.

The syn3A precedent (Breuer et al. 2019, PMID:30657448, full text): all PPP genes are
essential in silico but only quasi-essential in vivo, except prs; R1P from purine nucleoside
phosphorylase via phosphopentomutase can partially replace the pathway [PMID:30657448 "While
all genes from the pentose phosphate pathway are essential in silico, they are only
quasi-essential in vivo—except for the final gene, prs/0831 (PRPPS)"]. Their in silico test:
allowing base export makes Tkt, Rpi and Rpe non-essential but not Prs [PMID:30657448
"Setting the base symport reactions in the model to reversible for testing purposes indeed
renders Tkt, Rpi and Rpe non-essential in silico—but not Prs."]. The stoichiometric catch:
each R1P from a nucleoside comes with a base that costs one PRPP to salvage, so the bypass
yields net PRPP only if bases are exported or nucleosides are phosphorylated directly by
kinases. M. genitalium differs from syn3A in having a pyrimidine nucleoside phosphorylase
(deoA MG051), so pyrimidine nucleosides also feed R1P here.

## Essentiality and growth data

- Glass 2006 (abstract only): tkt among the 100 disrupted nonessential genes (per the brief
  and Karr Figure 6A class "predicted essential, observed disrupted").
- CovertLab/WholeCell repository, commit 6cdee6b, `data/singleGeneDeletions.xls` (the
  authors' measured doubling times of disruption strains; repository file, not the paper;
  a local CSV conversion was read but the .xls is the file to cite): MG_066 tkt, mean
  doubling time 14.20 h (SD 2.25 h), normalised 1.57 x wild type (wild type 9.03 h,
  SD 0.89 h, 9 replicates). So a clonal tkt disruption strain was grown and measured:
  viable, about 57% longer doubling time.
- Same repository, `data/deletionStrainSimulations.json`: MG_066 5/5 simulated strains
  growth 0, "Terminated without division". (Also MG_396 rpiB and MG_053 manB are lethal in
  silico; MG_050 deoC is not.)
- M. pneumoniae (Lluch-Senar 2015, PMID:25609650, supplementary Table S2, read from the
  Europe PMC supplementary archive 2026-12-06): MPN082 (tklB, transketolase) has 287
  insertions (threshold 7) inside the ORF after trimming 10% from each end, and is classed
  "F" (fitness: disruptable but with a growth cost) at both thresholds. Their Table S11B
  lists MPN082/MG_066 as F in M. pneumoniae and NE in M. genitalium (Glass 2006). rpiB
  MPN595 is F at threshold 7 but E at threshold 41; prs MPN073 is E at threshold 41.
- JCVI-syn3A (Breuer 2019): PPP genes quasi-essential in vivo, as above.

## Whole-cell model (Karr 2012) — assignment and mismatch

- Model assignment: MG066 catalyses reactions Tkt1 and Tkt2 (the two transketolase
  reactions). Agrees with the reviewed annotation (transketolase activity). I could not
  read the opaque MATLAB knowledge base to list the exact stoichiometry or check whether a
  phosphopentomutase (R1P -> R5P) reaction and nucleoside uptake are in the network.
- The paper itself notes the model's PPP flux is tiny [PMID:22817898 "the model predicts
  that the flux through glycolysis is >100-fold more than that through the pentose phosphate
  and lipid biosynthesis pathways"] — small flux, but the FBA treats it as obligatory.

### Which explanation (a-e)?

- (a) insertion did not inactivate: cannot be checked for the Glass insertion (site not
  obtainable), but argues against: the authors grew and measured a tkt disruption strain
  with a reproducible growth defect (a phenotype, so the insertion had an effect), and in
  M. pneumoniae hundreds of insertions sit in the gene body. Unlikely.
- (b) bypass: plausible and supported by analogy. Nucleoside phosphorolysis (deoD, deoA) +
  a phosphopentomutase (MG053 candidate) + prs gives PRPP without Tkt; the syn3A model shows
  this bypass removes Tkt/Rpe essentiality once nucleobase balance is relaxed. Not tested in
  M. genitalium.
- (c) wrong assignment: no. The model's Tkt reactions match the annotation.
- (d) real function, not essential: yes, best supported. The measured tkt strain grows 1.57x
  slower; M. pneumoniae calls the ortholog a fitness gene; syn3A calls it quasi-essential.
  The model converts a fitness cost into lethality because its network makes de novo R5P
  obligatory (no or insufficient bypass, irreversible base uptake, or medium lacking enough
  nucleosides).
- (e) later screens disagree: no. M. pneumoniae and syn3A both agree the gene is
  dispensable with a fitness cost.

Conclusion: (d) with (b) as the likely mechanism.

## Annotation decisions

- GO:0004802 transketolase activity (IBA, IEA): ACCEPT. Conserved ThDP/Mg2+/catalytic
  residues; PAINT node at LUCA, target inside the seeded clade sharing its branch with
  the E. coli seeds; EC 2.2.1.1 / Rhea 10508 consistent. Core activity.
- GO:0006098 pentose-phosphate shunt (IBA, IEA): ACCEPT. Tkt performs the two
  non-oxidative-branch transketolase steps; the only de novo R5P route in this genome runs
  through it. involved_in is correct (Tkt does the work of the process).
- GO:0005829 cytosol (IBA): ACCEPT (prokaryote; soluble homodimer, no TM/signal peptide).
- Model note recorded in reason of the MF row and in suggested_questions: a model
  lethal-vs-viable mismatch is a necessity/parameter statement, not evidence about function.
- No NEW rows (nothing experimental on this gene beyond the disruption growth phenotype).
