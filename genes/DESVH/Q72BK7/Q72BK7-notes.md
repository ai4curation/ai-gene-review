# Q72BK7 audit notes

## 2026-12-10

Qualified the 87-promoter set as a reconstructed regulome rather than 87 directly demonstrated Q72BK7 activities. The cached falcon report describes comparative genomics, 5-prime RNA-seq and motif analysis, and explicitly distinguishes this from limited direct protein characterization. Sigma factor activity remains supported by family/domain evidence; no annotation actions changed.

QuickGO definitions for GO:0001216 and GO:0045893 were checked on 2026-12-10. Neither requires a factor to activate transcription in isolation. The earlier categorical assertion that sigma-54 inhibits transcription because it forms a closed complex was unsupported. The activator and positive-regulation rows are now UNDECIDED pending source-specific evidence; sigma-factor activity and transcription initiation remain accepted. This is not a claim that the electronic assertions are false.


## 2026-12-12 — PR #7956 review follow-up

Resolved the prior deferred actions by separating molecular role from process contribution. GO:0001216 is MARK_AS_OVER_ANNOTATED because the supported sigma-factor role is promoter recognition within RNAP, with EBP supplying the distinct activation step. GO:0045893 is ACCEPT on the positive conserved contribution of sigma-54 to productive transcription. This does not resurrect the false inference that a closed complex makes sigma-54 inhibitory. Explicitly compared PSEPK/rpoN: the actions agree, while the evidence remains distinct (Q72BK7 conserved mechanism/regulome versus PSEPK promoter experiments). No claim of direct assays of all reconstructed promoters.
