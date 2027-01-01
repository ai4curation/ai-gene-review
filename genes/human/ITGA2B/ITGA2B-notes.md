# ITGA2B (integrin alpha-IIb) — curation notes

Human ITGA2B, UniProtKB:P08514. Platelet-receptor batch. Research by hand.

## The aggregation term its partner and its ligand both carry

`GO:0070527` **platelet aggregation** is absent from ITGA2B. A comparator query, confirmed able to return
positives (151 human annotations), finds it on **ITGB3** by IBA and IMP and on **FGA**, the fibrinogen
alpha chain, on four rows. So the obligate partner subunit *and* the ligand are both annotated to the
process, and the alpha subunit of the receptor that binds that ligand is not. A gap, not a convention.

The participation test is satisfied, which is the bar before proposing a process term: alphaIIb does part
of the work rather than merely being required. The fibrinogen-binding pocket is formed jointly by the
alphaIIb β-propeller and the beta3 βI domain, and the curated record states that the receptor recognises a
specific dodecapeptide in the fibrinogen γ chain. Added as a `NEW` row.

[source: file:human/ITGA2B/ITGA2B-uniprot.txt "Following activation integrin alpha-IIb/beta-3 brings about platelet/platelet interaction through binding of soluble fibrinogen (PubMed:9111081)."]

**A title wrap changed my reading of the reference.** PMID:9111081's first line is about neutrophil
elastase activating the integrin, which I judged tangential. The full title ends "**Involvement in the
potentiation of platelet aggregation**" — it is directly about the process, and shows that cleaving the
alphaIIb heavy chain potentiates aggregation, which makes it evidence about *this subunit* rather than the
heterodimer generally. Recorded in the `reference_review`.

## Glanzmann and Bernard-Soulier are complements

Loss of alphaIIb-beta3 gives Glanzmann thrombasthenia: platelets adhere but cannot aggregate. Loss of
GPIb-IX-V gives Bernard-Soulier: platelets cannot adhere. Reviewing both complexes in one batch makes the
pair legible — the two receptors handle the two successive steps.

`GO:0060090` molecular adaptor activity is already annotated here by EXP. Worth noting beyond this gene:
that is the term the anticoagulants batch adopted for PROZ after a reviewer pointed out the
substrate-presentation requests had never checked the adaptor branch. Independent confirmation that the
branch is used for haemostatic proteins that bring molecules together.
