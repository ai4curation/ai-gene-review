# Curated annotation rules

Rules written and owned by this project. Each `CR-nnnn.yaml` is a `CuratedRule`
(`src/ai_gene_review/schema/gene_review.yaml`). A rule couples the sequence-feature
logic of an annotation with the taxon or context logic that limits it, in one
auditable record, and names the external source it replaces.

| Rule | Assigns | Conditions | Replaces | Status |
|---|---|---|---|---|
| [CR-0001](CR-0001.yaml) | GO:0007034 vacuolar transport | IPR005024 AND Eukaryota | interpro2go IPR005024 | PROPOSED |
| [CR-0002](CR-0002.yaml) | GO:0061639 Cdv-dependent cytokinesis | IPR053654 OR IPR053492 | (new coverage) | PROPOSED |
| [CR-0003](CR-0003.yaml) | GO:0006511 ubiquitin-dependent protein catabolic process | IPR000426 AND Eukaryota | interpro2go IPR000426 | PROPOSED |
| [CR-0004](CR-0004.yaml) | EC 1.2.1.75 name, RHEA:26446 | FunFam 3.40.50.720:FF:000411 AND MCR-type CDD AND Archaea | ARBA00067001, ARBA00052213 | PROPOSED |
| [CR-0005](CR-0005.yaml) | GO:0044548 S100 protein binding | IPR037893 AND (Craniata OR Tunicata) | interpro2go IPR037893 | PROPOSED |
| [CR-0006](CR-0006.yaml) | GO:0005118 sevenless binding, GO:0045500 sevenless signaling pathway | IPR002956 AND IPR050726 AND Diptera | interpro2go IPR002956 (sevenless binding) | PROPOSED |
| [CR-0007](CR-0007.yaml) | GO:0020037 heme binding, GO:0009055 electron transfer activity | CDD cd21555 | (new coverage; model unintegrated in InterPro) | PROPOSED |
| [CR-0008](CR-0008.yaml) | GO:0007219 Notch signaling pathway | IPR039398 AND Metazoa | interpro2go IPR039398 (Notch signaling pathway) | PROPOSED |
| [CR-0009](CR-0009.yaml) | GO:0005540 hyaluronic acid binding | IPR026203 AND (Vertebrata OR Cephalochordata) | interpro2go IPR026203 | PROPOSED |
| [CR-0010](CR-0010.yaml) | GO:0070823 HDA1 complex | IPR021006 AND Fungi | interpro2go IPR021006 | PROPOSED |
| [CR-0011](CR-0011.yaml) | GO:0016705 oxidoreductase activity, acting on paired donors, with incorporation or reduction of molecular oxygen | (IPR011251 OR IPR036661) AND NOT 18 F420-dependent family entries | interpro2go IPR011251, IPR036661 | PROPOSED |
| [CR-0012](CR-0012.yaml) | GO:0009085 L-lysine biosynthetic process | (IPR012080 OR IPR011534) AND NOT Fungi | interpro2go IPR012080, IPR011534 | PROPOSED |
| [CR-0013](CR-0013.yaml) | GO:0003755 peptidyl-prolyl cis-trans isomerase activity, GO:0000413 protein peptidyl-prolyl isomerization | IPR002130 AND NOT IPR035538 AND NOT IPR029488 | interpro2go IPR002130 | PROPOSED |
| [CR-0014](CR-0014.yaml) | GO:0008083 growth factor activity | (IPR001839 OR IPR017948) AND NOT IPR003942 | interpro2go IPR001839, IPR017948 | PROPOSED |
| [CR-0015](CR-0015.yaml) | GO:0140806 NAD+-protein-aspartate and GO:0140807 NAD+-protein-glutamate ADP-ribosyltransferase activity | Pfam PF05406 AND Pfam PF00644 AND Eukaryota | (new coverage) | PROPOSED |
| [CR-0016](CR-0016.yaml) | GO:0003953 NAD+ nucleosidase activity | Pfam PF13289 AND NOT IPR050134 | (new coverage; family unintegrated in InterPro) | PROPOSED |
| [CR-0017](CR-0017.yaml) | GO:0102265 tRNA-dihydrouridine47 synthase activity | Pfam PF25585 AND Pfam PF01207 | (none; duplicates most of UniRule UR000077057) | RETIRED |
| [CR-0018](CR-0018.yaml) | GO:0016702 oxidoreductase activity, acting on single donors with incorporation of two atoms of oxygen | Pfam PF22632 AND Pfam PF00903 AND NOT IPR018146 AND NOT IPR051785 | (new coverage; family unintegrated in InterPro) | PROPOSED |

## Semantics

- A rule fires when **any** condition set holds; a set holds when **all** its
  conditions hold. `negated: true` inverts a condition.
- Every set needs at least one non-negated sequence-feature condition (InterPro,
  Pfam, PANTHER, FunFam, CDD, NCBIfam). Taxon and module conditions only restrict.
- `MODULE_CONTEXT` conditions name a module in `modules/` and are
  **exclusion-only**: the condition fails only when the module is evaluated as
  unsatisfiable in the protein's organism or context, and holds when it is
  satisfiable or not evaluated. A missing component may be a detection gap, so
  absence of evidence never blocks an annotation. They cannot be negated.
  This default has a cost where the module is rare in a lineage: with a module
  condition, CR-0003 kept 149 archaeal annotations on unevaluated proteomes although
  the relay was found in 3 of 504 complete ones, and it was changed to a Eukaryota
  condition for that reason (see its notes). Before choosing a module condition over a taxon
  condition, count what each keeps and what each drops, and record both in
  `validation_runs`.

## When to use which condition

Use the condition that actually separates right from wrong members:

- **Taxon** when a whole lineage lacks the prerequisite and the taxon is an exact
  proxy for it (CR-0001: only eukaryotes have a vacuole).
- **Module context** when the prerequisite is a set of components that a taxon
  only approximates, and the module is common enough in the lineage that
  unevaluated proteomes are more likely to have it than not. No rule uses one at
  present: CR-0003 tried it for the ubiquitin conjugation system in archaea and
  the count went against it.
- **Sequence features** (CDD models, sites, subfamilies) when the problem is
  paralogy or a subfamily with a different function; a taxon cannot help when
  both paralogs sit in the same genome (CR-0004).

If a term is wrong for every member of an entry, no rule is needed: record the
removal in `projects/INTERPRO/interpro2go.sssom.yaml` or the ARBA rule review.

## Relation to other records

- `projects/INTERPRO/interpro2go.sssom.yaml` records what is wrong with a
  mapping; a row that cannot be fixed inside interpro2go names its replacement
  rule ("REPLACE WITH RULE CR-nnnn").
- `rules/arba/<ID>/<ID>-review.yaml` records what is wrong with a UniProt rule;
  the curated rule lists it under `replaces`.
- Modules provide the context layer. Rules whose components are detected by
  other rules must not depend, through a module, on themselves.

## Module-context oracle

`src/ai_gene_review/context_oracle.py` evaluates a `MODULE_CONTEXT` condition for a
UniProt proteome. A detector file in `context/` maps each module step to InterPro
signatures (sensitive on purpose, since the oracle only excludes); the module is
then evaluated with `module_logic`. It returns satisfiable, unsatisfiable (only for
a complete proteome: reference proteome, full assembly, BUSCO at least 95) or not
evaluated. Results are cached in `context/cache/` and summarised in
[context/RESULTS.md](context/RESULTS.md).

## Commands

```bash
just validate-curated-rules           # schema + semantic checks
just count-curated-rules              # UniProtKB match counts (network)
just evaluate-module-context rules/curated/context/ubiquitin_transfer_relay.yaml UP000008243 --rule rules/curated/CR-0003.yaml
```

`count-curated-rules` turns each rule into a UniProt query (module conditions
cannot be queried and are left out, so the count is an upper bound). Record
the result in the rule's `validation_runs`.
