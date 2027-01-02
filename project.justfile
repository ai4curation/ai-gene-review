## Add your own just recipes here. This is imported by the main justfile.

# ============ Validation tool paths ============
schema_path := "src/ai_gene_review/schema/gene_review.yaml"
oak_config := "conf/oak_config.yaml"
ref_validator_config := "conf/reference_validator_config.yaml"
term_validator := "scripts/run_term_validator.sh"
ref_validator := "scripts/run_reference_validator.sh"
history_schema_path := "src/ai_gene_review/schema/history.yaml"
history_dir := "history"

all: validate-all test

# Sync Claude Code commands into Codex custom prompts (namespaced).
sync-codex-prompts:
    #!/usr/bin/env bash
    set -euo pipefail
    src_dir=".claude/commands"
    dest_dir="${HOME}/.codex/prompts"
    prefix="gr-"
    mkdir -p "$dest_dir"
    if [ ! -d "$src_dir" ]; then
        echo "No $src_dir directory found."
        exit 0
    fi
    shopt -s nullglob
    for src in "$src_dir"/*.md; do
        base="$(basename "$src" .md)"
        dest="$dest_dir/${prefix}${base}.md"
        cp "$src" "$dest"
    done
    shopt -u nullglob
    echo "Synced commands from $src_dir to $dest_dir with prefix '$prefix'."
    echo "Restart Codex to load new prompts."

# Convert Claude subagents into Codex skills (stored in .codex/skills).
sync-codex-skills:
    #!/usr/bin/env python3
    from pathlib import Path

    src_dir = Path(".claude/agents")
    dest_root = Path(".codex/skills")
    dest_root.mkdir(parents=True, exist_ok=True)

    if not src_dir.exists():
        print(f"No {src_dir} directory found.")
        raise SystemExit(0)

    for src in sorted(src_dir.glob("*.md")):
        text = src.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        frontmatter = parts[1]
        body = parts[2].lstrip("\n")

        name = None
        description = None
        for line in frontmatter.splitlines():
            if line.startswith("name:"):
                name = line.split(":", 1)[1].strip()
            elif line.startswith("description:"):
                description = line.split(":", 1)[1].strip()

        if not name:
            name = src.stem
        if not description:
            description = f"Converted from {src.as_posix()}"

        def yaml_quote(value: str) -> str:
            escaped = value.replace("\\", "\\\\").replace("\"", "\\\"")
            escaped = escaped.replace("\n", "\\n")
            return f"\"{escaped}\""

        skill_dir = dest_root / name
        skill_dir.mkdir(parents=True, exist_ok=True)
        skill_path = skill_dir / "SKILL.md"
        skill_text = (
            "---\n"
            f"name: {name}\n"
            f"description: {yaml_quote(description)}\n"
            "metadata:\n"
            f"  short-description: {yaml_quote(f'Converted from {src.as_posix()}')}\n"
            "---\n\n"
            f"{body}"
        )
        skill_path.write_text(skill_text, encoding="utf-8")

    print(f"Synced Claude agents from {src_dir} into {dest_root}.")

# Fetch gene data from UniProt and GOA
# Use --alias to specify a custom directory name and file prefix
# Use --force to overwrite existing UniProt and GOA files
# Accession precedence: --uniprot-id, existing review id, then symbol resolution
# Example: just fetch-gene 9BACT F0JBF1 --alias HgcB
# Example: just fetch-gene human TP53 --force
[positional-arguments]
fetch-gene organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2

    force=0
    file_prefix="$gene"
    expect_alias=0
    for arg in "$@"; do
        if (( expect_alias == 1 )); then
            file_prefix="$arg"
            expect_alias=0
            continue
        fi
        case "$arg" in
            --alias|-a) expect_alias=1 ;;
            --alias=*) file_prefix="${arg#--alias=}" ;;
            -a?*) file_prefix="${arg#-a}" ;;
            -fa) force=1; expect_alias=1 ;;
            -fa?*) force=1; file_prefix="${arg#-fa}" ;;
            --force|-f) force=1 ;;
            --) break ;;
        esac
    done
    if [ -z "$file_prefix" ]; then
        file_prefix="$gene"
    fi

    # Check if gene directory already exists and warn if --force not used
    gene_dir="genes/$organism/$file_prefix"
    if (( force == 0 )) && [ -d "$gene_dir" ]; then
        uniprot_file="$gene_dir/$file_prefix-uniprot.txt"
        goa_file="$gene_dir/$file_prefix-goa.tsv"
        if [ -f "$uniprot_file" ] || [ -f "$goa_file" ]; then
            echo "⚠️  Gene data for $organism/$file_prefix already exists."
            echo "   To prevent churn, existing files will not be overwritten unless they differ from remote."
            echo "   Add --force to this command to force overwrite."
            echo ""
        fi
    fi
    uv run --no-dev ai-gene-review fetch-gene "$organism" "$gene" --output-dir . "$@"

# Fetch ncRNA gene data from RNAcentral
# Use --alias to specify a custom directory name and file prefix
# Use --force to overwrite existing RNAcentral files
# Example: just fetch-ncrna human SNORD3A
# Example: just fetch-ncrna human XIST --alias lncRNA-XIST
# Example: just fetch-ncrna human U1 --rnacentral-id URS000012345_9606
[positional-arguments]
fetch-ncrna organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2
    uv run ai-gene-review fetch-ncrna "$organism" "$gene" --output-dir . "$@"

# Fetch ncRNA gene data from RNAcentral (alias for consistency)
[positional-arguments]
fetch-rna-gene organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2
    uv run ai-gene-review fetch-ncrna "$organism" "$gene" --output-dir . "$@"

# Fetch gene descriptions from external sources (Alliance_Imported, Alliance_Automated, UniProt, RefSeq)
# Example: just fetch-descriptions yeast CAT2
[positional-arguments]
fetch-descriptions organism gene:
    uv run ai-gene-review fetch-descriptions "$1" "$2" --output-dir .

# Fetch gene descriptions for all genes in an organism (per-gene sidecar files only)
# Example: just fetch-descriptions-bulk yeast
# Example: just fetch-descriptions-bulk yeast -g CAT2 -g SSA1
[positional-arguments]
fetch-descriptions-bulk organism *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review fetch-descriptions-bulk "$1" --output-dir . "${@:2}"

# Fetch PANTHER PAINT (PTN node-level) annotations for a family.
# Resolves the family's PTN tree nodes and slices the node-level IBD.gaf
# (IBD/IRD/IKR, plus any IBA-on-node) into interpro/panther/<FAMILY>/<FAMILY>-paint.tsv.
# Requires the family's <FAMILY>-entries.csv (fetch a member gene first).
# Example: just fetch-panther-paint PTHR10177
# Example: just fetch-panther-paint PTHR35730 --extra-uniprot Q67XT3
[positional-arguments]
fetch-panther-paint family *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review fetch-panther-paint "$1" --output-dir . "${@:2}"

# Bulk-generate PANTHER PAINT slices for every cached family (single leaf-GAF pass).
# Families whose members resolve to no node-level annotations are skipped.
[positional-arguments]
fetch-panther-paint-all *args:
    uv run ai-gene-review fetch-panther-paint --all --output-dir . "$@"

# Report how much of PAINT's IBD.gaf (IBD/IRD/IKR node rows) our family reviews cover.
# Prints markdown; writes no files. --leaf also weights by leaf IBA rows (slower).
# Example: just paint-review-coverage --leaf
[positional-arguments]
paint-review-coverage *args:
    uv run python scripts/paint_review_coverage.py "$@"

# List PAINT losses (IRD/IKR) on one gene's PANTHER lineage, with the review's rows on
# each blocked term. An IRD leaves no leaf annotation, so the GOA file never shows it.
# Example: just paint-losses human SLC52A1
[positional-arguments]
paint-losses organism gene:
    uv run python -m ai_gene_review.validation.gene_paint_losses "$1" "$2"

# Download the PANTHER release trees (speciation/duplication/transfer events, branch
# lengths), family alignments and full-length sequences into the git-ignored
# .cache/panther_release/ (one SQLite file, about 1.3 GB; a few minutes). Needed once per
# PANTHER release by `just phylo` and `just phylo-family`. The live PANTHER tree service
# times out on many families; this reads the release bundle instead.
# Example: just fetch-panther-release
# Example: just fetch-panther-release --force
[positional-arguments]
fetch-panther-release *args:
    uv run python -m ai_gene_review.etl.panther_release fetch "$@"

# Write genes/<org>/<GENE>/<GENE>-phylo.yaml: for every IBA row, where the PAINT node, its
# seeds and the gene sit in the PANTHER tree (events, steps, duplications, seed spread),
# how the gene compares with the seeds in the family alignment, PAINT losses on the path,
# and the family's curated residue sites read off the alignment. Derived file; a review
# that overrules an IBA quotes the row's `summary` in supported_by.
# Example: just phylo human CIRBP
[positional-arguments]
phylo organism gene:
    uv run python -m ai_gene_review.etl.gene_phylo "$1" "$2"

# Write interpro/panther/<PTHR>/<PTHR>-tree-nodes.yaml: for every node of the family's
# PAINT slice, what it covers in the tree and whether its seeds bracket it or all sit in
# one branch below it. A node assessment that disputes a placement quotes its `summary`.
# Example: just phylo-family PTHR11801
[positional-arguments]
phylo-family family:
    uv run python -m ai_gene_review.etl.gene_phylo --family "$1"

# Copy PAINT facts into family-review node_assessments: `evidence` (IBD/IRD/IKR),
# `negated: true` on losses, and a loss's blocked IBD node as `seeds`. Never sets a
# verdict or overwrites a curated field; lists losses still judged with a gain verdict.
# Dry run by default. Example: just fill-node-evidence --apply interpro/panther/PTHR12210/PTHR12210-review.yaml
[positional-arguments]
fill-node-evidence *args:
    uv run python -m ai_gene_review.validation.family_node_evidence "$@"

# Regenerate the PANTHER IBA project tables through public wrapper recipes.
# These may download cached PAINT source data on the first run.
[group('QC')]
refresh-panther-iba-propagation:
    uv run python projects/PANTHER_IBA_REVIEW/extract_iba_propagation.py

[group('QC')]
refresh-panther-iba-node-annotations:
    uv run python projects/PANTHER_IBA_REVIEW/extract_node_annotations.py

[group('QC')]
refresh-panther-iba-function-losses:
    uv run python projects/PANTHER_IBA_REVIEW/extract_function_losses.py

[group('QC')]
refresh-panther-iba-project: refresh-panther-iba-propagation refresh-panther-iba-node-annotations refresh-panther-iba-function-losses

# Rebuild interpro/panther/panther.obo from PANTHER's HMM classifications.
# This is the authority behind PANTHER family/subfamily id + label validation
# (conf/oak_config.yaml routes the PANTHER prefix at it). Re-run after a PANTHER
# release bump, then re-run `just validate-modules`.
# NOTE ON CHURN: the artifact is ~14 MB / 700k lines and is regenerated wholesale,
# so a release bump rewrites the entire file in one commit. That is the price of
# offline, reproducible, pinned-release validation; expect the diff to be large
# and review it by the reported family/subfamily counts rather than line by line.
# A bump will also surface label drift as new validation errors -- run
# `just fix-panther-labels` afterwards, and check any DIVERGENT labels by hand.
[group('QC')]
[positional-arguments]
build-panther-obo *args:
    uv run ai-gene-review build-panther-obo --output-dir . "$@"

# Build or extend the PANTHER member index (UniProt accession -> PANTHER family)
# for the accessions cited in modules/ and family reviews. This backs the check
# that a declared family really contains its own member, which is what
# distinguishes a mis-grounded family from a mislabelled one. The index is a
# build artifact in the git-ignored .cache/panther/ (not committed), built from
# release-pinned PANTHER classifications plus a UniProt fallback. By default it
# only adds newly cited accessions; pass --rebuild to regenerate everything.
# Rows in interpro/panther/panther-members-overrides.tsv are applied last, so a
# curated assignment (each with its reason) survives regeneration.
[group('QC')]
[positional-arguments]
refresh-panther-members *args:
    uv run ai-gene-review refresh-panther-members --output-dir . "$@"

# Make sure the member index covers everything currently cited. Cheap and offline
# when .cache/panther is warm; downloads PANTHER classifications on a cold cache.
# A failure (e.g. offline with an empty cache) warns rather than aborting, because
# validators then report unindexed members as "not checked" instead of guessing.
ensure-panther-members:
    #!/usr/bin/env bash
    mkdir -p .cache/panther
    if ! uv run ai-gene-review refresh-panther-members --output-dir . >.cache/panther/refresh.log 2>&1; then
        echo "::warning::Could not build the PANTHER member index (see .cache/panther/refresh.log); family-membership checks will report 'not checked'."
        tail -5 .cache/panther/refresh.log
    else
        tail -1 .cache/panther/refresh.log
    fi

# Verify every committed interpro/panther/*/*-paint.tsv row against PANTHER's
# upstream IBD.gaf. PTN claims are validated against slices that curation PRs
# commit alongside the claim, so without this the check is self-certifying.
# Network-bound; intended for the scheduled full run rather than per-PR CI.
[group('QC')]
[positional-arguments]
verify-panther-paint *args:
    uv run ai-gene-review verify-panther-paint --output-dir . "$@"

# Report whether PANTHER has moved past the pinned release or PAINT snapshot (network).
[group('QC')]
check-panther-release:
    uv run ai-gene-review check-panther-release

# Dry-run report of what a PANTHER release bump would change: cited ids gone or
# renamed, member-based id proposals for every anchor, and panther.obo quotes the
# rebuilt artifact would break. Edits nothing.
# Example: just panther-release-diff 20.0
[group('QC')]
[positional-arguments]
panther-release-diff target_release *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review panther-release-diff "$1" --output-dir . "${@:2}"

# Score reviewed IBA rows against what PAINT did between two snapshots (RELEASE/DATE),
# with dependence (our PAINT feedback) and timing (review predates the new snapshot)
# filters. Downloads both leaf GAFs (~400 MB each) into .cache/panther; writes
# reports/panther-iba-eval-<old>-to-<new>.yaml and .md (git-ignored).
# Example: just panther-iba-eval 19.0/2025-10-01 19.0/2026-08-28
[group('QC')]
[positional-arguments]
panther-iba-eval old new *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review panther-iba-eval "$1" "$2" --output-dir . "${@:3}"

# Fetch and cache a single GO-CAM model to gocams/<id>/<id>-src.yaml
# Example: just fetch-gocam gomodel:568b0f9600000284
[positional-arguments]
fetch-gocam model_id *args:
    uv run ai-gene-review fetch-gocam "$@"

# Cache all ~2k production GO-CAM models, then rebuild gocams/index.tsv
# Example: just cache-gocams
# Example: just cache-gocams --limit 50
[positional-arguments]
cache-gocams *args:
    uv run ai-gene-review cache-gocams "$@"

# Rebuild gocams/index.tsv (gene product -> GO-CAM activity) from the cache
[positional-arguments]
gocam-index *args:
    uv run ai-gene-review gocam-index "$@"

# Export review actions (default REMOVE/MODIFY/MARK_AS_OVER_ANNOTATED) as rows of GO's
# annotation-review ticket sheet (TSV + CSV). See docs/annotation_review_sheet.md.
# Example: just export-annotation-review-sheet --project projects/FOO.md -o reports/FOO-review --split-by-group
[positional-arguments]
export-annotation-review-sheet *args:
    uv run ai-gene-review export-annotation-review-sheet "$@"

# Check GO's live annotation-review template (Google Sheet) against the exporter's
# column order and dropdowns; needs gog signed in. Exits 1 on drift.
check-annotation-review-template:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    gog sheets export 1z496xuif_6RrooHLW4kKl0ob-GiZ_JPc0qd7Vv19RyE --format xlsx --out "$tmp/template.xlsx" >/dev/null
    uv run ai-gene-review check-annotation-review-template "$tmp/template.xlsx"

# Upload an exported .xlsx sheet to a Google Drive folder as a native Google Sheet
# (keeps the dropdowns); needs gog signed in. The sheet stays private to your account.
[positional-arguments]
upload-annotation-review-sheet file folder name="":
    gog drive upload "$1" --parent "$2" --convert {{ if name != "" { "--name " + quote(name) } else { "" } }}

# Collect structured source-database defects (review.source_defects and GO-CAM
# activity_reviews[].source_defects) into reports/source-defects.tsv plus one
# Markdown report per upstream resource in reports/source-defects/. See docs/source_defects.md.
[positional-arguments]
export-source-defects *args:
    uv run python -m ai_gene_review.tools.export_source_defects "$@"

# Writes reports/paint-change-requests.tsv and reports/paint-change-requests/<PTHR>.md
# from node_assessments[].proposed_action; exits 1 on conflicting requests for one
# PAINT row. See the IBA section of CLAUDE.md.
# Collect PAINT change requests from family reviews, one report per family.
[positional-arguments]
export-paint-change-requests *args:
    uv run python -m ai_gene_review.tools.export_paint_change_requests "$@"

# Collect proposed ontology changes (top-level proposed_ontology_changes on gene
# and module reviews, and in project-page frontmatter) into
# reports/ontology-changes.tsv plus one Markdown report
# per ontology in reports/ontology-changes/. These are changes an ONTOLOGY should
# make to a term that already exists (obsoletion, merge, definition fix,
# reparenting, mapping removal), modelled on KGCL; the source-defect exporter
# above covers defects in annotation records instead. See docs/ontology_changes.md.
[positional-arguments]
export-ontology-changes *args:
    uv run python -m ai_gene_review.tools.export_ontology_changes "$@"

# Rank literature-based GOA rows whose cited PMID is cited in UniProt by another
# reviewed entry but not by the annotated one (possible wrong-gene annotations).
# Leads, not verdicts. Writes reports/wrong-gene-leads/leads.tsv (git-ignored).
# See projects/WRONG_GENE_LEADS.md
[positional-arguments]
wrong-gene-leads *args:
    uv run python -m ai_gene_review.tools.wrong_gene_leads "$@"

# Evaluate function requirement (NOT) rules: `acceptance` tests them against
# experimental GOA (QuickGO + UniProt); `sweep` flags local GOA rows.
# Writes reports/function-requirements/ (git-ignored; regenerate, never commit).
# See projects/FUNCTION_REQUIREMENT_RULES.md
[positional-arguments]
function-requirements command *args:
    uv run python -m ai_gene_review.tools.function_requirements "$@"

# Report structural anomalies in cached GO-CAM models (see docs/gocam_lint.md)
# Example: just gocam-lint 59cc772c00000000
# Example: just gocam-lint --min-severity WARNING -o reports/gocam-lint.tsv
[positional-arguments]
gocam-lint *args:
    uv run ai-gene-review gocam-lint "$@"

# Rank reviewed GO-CAM models worst to best by mean activity verdict (TSV)
# Example: just rank-gocams --min-activities 3 --limit 20
# Example: just rank-gocams -o reports/gocam-ranking.tsv
[positional-arguments]
rank-gocams *args:
    uv run ai-gene-review rank-gocams "$@"

# Check GO-CAM activity locations against the disjoint compartment model
# (unresolved occurs_in terms; causal edges between non-adjacent compartments)
# Example: just gocam-compartments 59cc772c00000000
# Example: just gocam-compartments -o reports/gocam-compartments.yaml
[positional-arguments]
gocam-compartments *args:
    uv run ai-gene-review gocam-compartments "$@"

# Seed a GoCamReview stub at gocams/<id>/<id>-review.yaml (model must be cached)
# Example: just seed-gocam-review 568b0f9600000284
[positional-arguments]
seed-gocam-review model_id *args:
    uv run ai-gene-review seed-gocam-review "$@"

# Validate a GO-CAM review file against the schema
# Example: just validate-gocam-review gocams/568b0f9600000284/568b0f9600000284-review.yaml
[positional-arguments]
validate-gocam-review file:
    uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C GoCamReview "$1"
    uv run python -m ai_gene_review.validation.quote_check "$1"

# Report review status of gene description files
# Example: just descriptions-status yeast
# Example: just descriptions-status yeast --all
# Example: just descriptions-status yeast --update
[positional-arguments]
descriptions-status organism *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review descriptions-status "$1" --output-dir . "${@:2}"


# LitScan: scan recent literature for candidate new members of curated modules.
# Writes a markdown + JSON packet to reports/litscan/module-member/ for downstream
# triage (e.g. a haiku filter). Defaults to the last 90 days; pass extra flags through.
#   just litscan-module-member
#   just litscan-module-member --days 365
#   just litscan-module-member --date-from 2026-01-01 --date-to 2026-06-19
[positional-arguments]
litscan-module-member *args:
    uv run ai-gene-review litscan module-member "$@"

# LitScan gene-gap: rank recent papers by the function-knowledge gap they could
# close (dark genes, unknown-function families, refuted annotations). Writes a
# packet + ready-to-file issue bodies to reports/litscan/gene-gap/; never touches
# GitHub. Scoring rules: conf/litscan/gene_gap.yaml. See docs/litscan_gene_gap.md.
#   just litscan-gene-gap --days 30
#   just litscan-gene-gap --date-from 2026-10-27 --date-to 2026-11-26 --include-preprints
[positional-arguments]
litscan-gene-gap *args:
    uv run ai-gene-review litscan gene-gap "$@"

# Re-apply conf/litscan/gene_gap.yaml to an existing packet, offline (calibration).
[positional-arguments]
litscan-rescore-gene-gap packet *args:
    uv run ai-gene-review litscan rescore-gene-gap "$@"

# Validate gene-gap scan configs and packets against their LinkML schema.
[positional-arguments]
litscan-validate-gene-gap *paths="conf/litscan/gene_gap.yaml":
    uv run ai-gene-review litscan validate-gene-gap "$@"

# Shadow issue trackers (issues/<tracker>/, see projects/GO_ANNOTATION_TRACKER.md).
# Read-only mirror of upstream issues: never reference them by URL or org/repo#N
# in commits or PRs, and never at-mention anyone but cmungall.
#   just sync-shadow-issues                 # fetch new/updated go-annotation issues
#   just outstanding-shadow-issues          # what needs triage, shadow work, or rating
#   just outstanding-shadow-issues go-annotation --queue needs_shadow --study PROSPECTIVE
#   just show-shadow-issue 6606 --as-of 2026-10-20T00:00:00Z

# Fetch new and updated upstream issues into issues/<tracker>/ (read-only)
[positional-arguments]
sync-shadow-issues tracker="go-annotation" *args:
    uv run ai-gene-review shadow-issues sync "$@"

# --- Time-split annotation benchmarks (docs/benchmarks.md) ---
#   just benchmark-build benchmarks/human-goa-2025-06/human-goa-2025-06-spec.yaml
#   just benchmark-check benchmarks/human-goa-2025-06/human-goa-2025-06.yaml
#   just benchmark-export benchmarks/human-goa-2025-06/human-goa-2025-06.yaml
#   just benchmark-import benchmarks/human-goa-2025-06/human-goa-2025-06.yaml runs/blind.jsonl --from peptalk -o benchmarks/human-goa-2025-06/predictions/blind-peptalk-m.jsonl
#   just benchmark-score benchmarks/human-goa-2025-06/human-goa-2025-06.yaml -p benchmarks/human-goa-2025-06/predictions/blind-peptalk-m.jsonl

# Draw a benchmark from a BenchmarkSpec into the spec's folder
[positional-arguments]
benchmark-build spec *args:
    #!/usr/bin/env bash
    set -eu
    uv run ai-gene-review benchmark build "$1" -o "$(dirname "$1")" "${@:2}"

# Recompute prior-knowledge measures, legacy CAFA labels and difficulty in place (no redraw); --probes FILE adds exposure
[positional-arguments]
benchmark-measure benchmark *args:
    uv run ai-gene-review benchmark measure "$@"

# Run the deterministic checks; writes <id>-check-report.yaml and .md beside the benchmark
[positional-arguments]
benchmark-check benchmark *args:
    uv run ai-gene-review benchmark check "$@"

# Write generic run inputs: FASTA, claims (ClaimSet YAML) and baseline GOA files
[positional-arguments]
benchmark-export benchmark *args:
    uv run ai-gene-review benchmark export "$@"

# Convert a predictor's native output (--from peptalk|reviews) into Prediction records, or identity probes (--from peptalk-function) into ExposureProbe records
[positional-arguments]
benchmark-import benchmark *args:
    uv run ai-gene-review benchmark import "$@"

# Score Prediction files (JSONL or PredictionSet YAML) per condition, predictor and item
[positional-arguments]
benchmark-score benchmark *args:
    uv run ai-gene-review benchmark score "$@"

# Validate every committed benchmark spec, benchmark, check report, agent evaluation, score report, prediction and probe file
validate-benchmarks:
    #!/usr/bin/env bash
    set -euo pipefail
    shopt -s nullglob
    for spec in benchmarks/*/*-spec.yaml; do
        dir=$(dirname "$spec"); id=$(basename "$spec" -spec.yaml)
        uv run ai-gene-review benchmark validate "$spec" --class BenchmarkSpec
        uv run ai-gene-review benchmark validate "$dir/$id.yaml" --class Benchmark
        for f in "$dir/$id"-check-report.yaml; do uv run ai-gene-review benchmark validate "$f" --class CheckReport; done
        for f in "$dir"/*-agent-evaluation.yaml; do uv run ai-gene-review benchmark validate "$f" --class AgentEvaluation; done
        for f in "$dir"/*-scores.yaml; do uv run ai-gene-review benchmark validate "$f" --class ScoreReport; done
        for f in "$dir"/predictions/*; do uv run ai-gene-review benchmark validate "$f" --class PredictionSet; done
        for f in "$dir"/probes/*; do uv run ai-gene-review benchmark validate "$f" --class ProbeSet; done
    done

# Build aigr-benchmark, install the wheel alone in a fresh environment, and run its
# tests and CLI there; fails if it imports ai-gene-review or needs LinkML at run time.
test-aigr-benchmark-isolated:
    #!/usr/bin/env bash
    set -euo pipefail
    work="$(mktemp -d)"
    trap 'rm -rf "$work"' EXIT
    uv build --package aigr-benchmark --wheel --out-dir "$work/dist"
    uv venv -q "$work/venv"
    uv pip install -q --python "$work/venv" "$work"/dist/*.whl pytest
    if "$work/venv/bin/python" -c "import ai_gene_review" 2>/dev/null; then
        echo "aigr-benchmark pulled in ai-gene-review" >&2; exit 1
    fi
    (cd packages/aigr-benchmark && "$work/venv/bin/python" -I -m pytest -q -p no:cacheprovider -c pyproject.toml --rootdir . tests)
    "$work/venv/bin/aigr-benchmark" validate benchmarks/human-goa-2025-06/human-goa-2025-06.yaml --class Benchmark

# Build aigr-bio, install the wheel alone in fresh environments, and run its tests and
# doctests there, on the oldest Python it supports and on this repository's.
test-aigr-bio-isolated:
    #!/usr/bin/env bash
    set -euo pipefail
    work="$(mktemp -d)"
    trap 'rm -rf "$work"' EXIT
    uv build --package aigr-bio --wheel --out-dir "$work/dist"
    for version in 3.10 3.12; do
        venv="$work/venv-$version"
        uv venv -q --python "$version" "$venv"
        uv pip install -q --python "$venv" "$work"/dist/*.whl pytest
        if "$venv/bin/python" -c "import ai_gene_review" 2>/dev/null; then
            echo "aigr-bio pulled in ai-gene-review" >&2; exit 1
        fi
        (cd packages/aigr-bio && "$venv/bin/python" -I -m pytest -q -p no:cacheprovider -c pyproject.toml --rootdir . tests --pyargs aigr_bio)
    done

# Regenerate the benchmark schema's JSON Schema and Pydantic model (commit both).
# Run from the package's src/ so the recorded source_file does not depend on the checkout.
gen-benchmark-models:
    cd packages/aigr-benchmark/src && uv run gen-json-schema aigr_benchmark/schema/benchmark.yaml > aigr_benchmark/schema/benchmark.schema.json.tmp && mv aigr_benchmark/schema/benchmark.schema.json.tmp aigr_benchmark/schema/benchmark.schema.json
    cd packages/aigr-benchmark/src && uv run gen-pydantic aigr_benchmark/schema/benchmark.yaml > aigr_benchmark/datamodel/benchmark_model.py.tmp && mv aigr_benchmark/datamodel/benchmark_model.py.tmp aigr_benchmark/datamodel/benchmark_model.py

# List shadow issues waiting for triage, shadow work, or rating
[positional-arguments]
outstanding-shadow-issues tracker="go-annotation" *args:
    uv run ai-gene-review shadow-issues outstanding "$@"

# Print an issue thread, optionally cut at --as-of or --opening-only for blinded work
[positional-arguments]
show-shadow-issue number *args:
    uv run ai-gene-review shadow-issues show "$@"

# Print the table of all shadow-issue ratings, generated from rating.yaml files
[positional-arguments]
shadow-ratings tracker="go-annotation":
    uv run ai-gene-review shadow-issues ratings "$1"

# Inter-rater agreement per dimension, over shadow issues rated more than once
[positional-arguments]
shadow-agreement tracker="go-annotation":
    uv run ai-gene-review shadow-issues agreement "$1"

# Validate issue.yaml and rating.yaml files against the shadow_issue schema
[group('QC')]
[positional-arguments]
validate-shadow-issues tracker="go-annotation":
    uv run ai-gene-review shadow-issues validate "$1"

# Check a commit message or PR body file for text that would notify upstream curators.
[positional-arguments]
check-upstream-refs +files:
    python3 src/ai_gene_review/shadow_issues/guard.py "$@"

# Optional isolated sequence read through the claude CLI (FEAT + PSEUDO prompts of
# fable-sequence-to-function, with shuffled and catalytic/decoy controls). Bills 3-5
# model calls to the signed-in claude account. For a clean blind control use
# peptalk-llm (`sequence-read blind-fasta` / `import-peptalk`); the default mode is the
# reviewing agent's own in-context read. See .claude/skills/sequence-read/SKILL.md.
# Example: just sequence-read human PTEN --model claude-fable-5-2 --effort high
[positional-arguments]
sequence-read organism gene *args:
    uv run ai-gene-review sequence-read run "$@"

# Download an AlphaFold model (prediction record + PDB) into the git-ignored
# .cache/alphafold/<ACC>/. Takes either a gene folder, whose cached UniProt record
# supplies the accession, or a bare accession for a protein outside genes/ (a rule
# member, say), whose UniProt record is cached alongside the model.
# Example: just afdb-fetch human PTEN
# Example: just afdb-fetch P9WIE5
[positional-arguments]
afdb-fetch target *args:
    uv run ai-gene-review alphafold fetch "$@"

# Report how confidently the cached AlphaFold model places a protein's curated
# features (active and binding sites, domains, TM segments), plus its ordered and
# low-confidence spans. Cache-only, so run `just afdb-fetch` first. pLDDT is the
# model's confidence in its own coordinates, never evidence for or against a function.
# Example: just afdb-report human PTEN
# Example: just afdb-report human PTEN --output /tmp/PTEN-afdb.yaml
# Example: just afdb-report P9WIE5
[positional-arguments]
afdb-report target *args:
    uv run ai-gene-review alphafold report "$@"

# Say whether a protein's AlphaFold model is already in the cache, without fetching.
# Example: just afdb-cache-status human PTEN
# Example: just afdb-cache-status P9WIE5
[positional-arguments]
afdb-cache-status target *args:
    uv run ai-gene-review alphafold cache-status "$@"

# Generic provider-selecting entry point documented in AGENTS.md and automation prompts.
# Supports --provider, --alias, --fallback, --timeout, and --extra-args (which must come last).
# Example: just deep-research human TP53 --provider perplexity
[positional-arguments]
deep-research organism gene_id *args:
    uv run python scripts/deep_research_wrapper.py "$@"

# Curated MOD gene description (WormBase, FlyBase, SGD, MGI, RGD, ZFIN, Xenbase)
# written verbatim as GENE-deep-research-<mod>.md; no genes = every gene folder.
# Examples:
#   just mod-description-deep-research worm fshr-1
#   just mod-description-deep-research worm
[positional-arguments]
mod-description-deep-research organism *genes:
    uv run ai-gene-review mod-description-deep-research "$@"

# Deep research using OpenAI (GPT models)
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Supports --fallback PROVIDER [PROVIDER ...] and --timeout SECONDS
# Examples:
#   just deep-research-openai human TP53              # gene_symbol=TP53, gene_id=TP53
#   just deep-research-openai ARATH BRI1              # Looks up gene symbol from UniProt
#   just deep-research-openai METEA C5B1I4 --alias mllA  # gene_symbol=mllA, gene_id=C5B1I4
#   just deep-research-openai human TP53 --fallback perplexity-lite  # fallback on failure/timeout
#   just deep-research-openai human CFAP300 --extra-args --param "model=gpt-4o"
[positional-arguments]
deep-research-openai organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" openai "${@:3}"

# Deep research using Perplexity (sonar models)
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-perplexity human TP53          # gene_symbol=TP53, gene_id=TP53
#   just deep-research-perplexity METEA mxcE          # Looks up gene symbol from UniProt
#   just deep-research-perplexity METEA C5B1I4 --alias mllA  # gene_symbol=mllA, gene_id=C5B1I4
[positional-arguments]
deep-research-perplexity organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" perplexity "${@:3}"

# Quick Perplexity research with low reasoning effort
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-perplexity-lite human TP53     # Fast research
#   just deep-research-perplexity-lite ARATH BRI1 --alias brassinosteroid-receptor
[positional-arguments]
deep-research-perplexity-lite organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" perplexity-lite "${@:3}"

# Deep research using Falcon (local models)
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-falcon human TP53
#   just deep-research-falcon METEA C5B1I4 --alias mllA
[positional-arguments]
deep-research-falcon organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" falcon "${@:3}"

# Deep research using Cyberian
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-cyberian human TP53
#   just deep-research-cyberian METEA C5B1I4 --alias mllA
[positional-arguments]
deep-research-cyberian organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" cyberian "${@:3}"

# Deep research using OpenScientist
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-openscientist human TP53
#   just deep-research-openscientist METEA C5B1I4 --alias mllA
[positional-arguments]
deep-research-openscientist organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" openscientist "${@:3}"

# Deep research using Asta (fast provider; works like the other providers)
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-asta human TP53
#   just deep-research-asta METEA C5B1I4 --alias mllA
[positional-arguments]
deep-research-asta organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" asta "${@:3}"

# Deep research using Claude Code (deep-research-client claude_code provider).
# Reuses the local Claude Code login; no extra API key.
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-claude-code human TP53
[positional-arguments]
deep-research-claude-code organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" claude-code "${@:3}"

# Deep research using Codex via agentapi (yolo mode)
# Uses cyberian provider with agent_type=codex for autonomous research
# Gene symbol automatically looked up from UniProt file if --alias not provided
# Examples:
#   just deep-research-codex human TP53
#   just deep-research-codex METEA C5B1I4 --alias mllA
[positional-arguments]
deep-research-codex organism gene_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/deep_research_wrapper.py "$1" "$2" codex "${@:3}"

# Deep research on an InterPro entry (family/domain) behind InterPro2GO annotations.
# Metadata is auto-fetched and cached under interpro/<database>/<ID>/ if absent.
# Output: interpro/<database>/<ID>/<ID>-deep-research-<provider>.md
# Provider defaults to falcon (Edison).
# Examples:
#   just deep-research-interpro-family IPR000719                    # falcon (Edison)
#   just deep-research-interpro-family IPR001128 openai --fallback perplexity-lite
#   just deep-research-interpro-family PTHR10314 perplexity --database panther
[positional-arguments]
deep-research-interpro-family interpro_id provider="falcon" *args:
    uv run python scripts/deep_research_interpro_family.py "$@"

# Fetch Edison/Falcon artifacts for a deep research trajectory and attach them to a report
# Example: just fetch-research-artifacts <trajectory-id> genes/human/TP53/TP53-deep-research-falcon.md
[positional-arguments]
fetch-research-artifacts trajectory_id research_file *args:
    #!/usr/bin/env bash
    set -euo pipefail
    trajectory_id="$1"
    research_file="$2"
    shift 2
    uv run python scripts/fetch_edison_artifacts.py "$trajectory_id" "$research_file" "$@"

# Index Edison/Falcon artifacts recorded in deep research report frontmatter
# Examples:
#   just index-research-artifacts
#   just index-research-artifacts --check
[positional-arguments]
index-research-artifacts *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run python scripts/index_research_artifacts.py "$@"

# List focused hypothesis research candidates for one gene
# Examples:
#   just gene-hypothesis-list human TP53
#   just gene-hypothesis-list human TP53 --missing-provider openscientist
[positional-arguments]
gene-hypothesis-list organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2
    uv run python scripts/gene_hypothesis_deep_research.py list "$organism" "$gene" "$@"

# Run focused deep research for one gene-level curation hypothesis
# Dry-run is recommended while selecting a source record.
# Examples:
#   just gene-hypothesis-research openscientist human TP53 --annotation-term-id GO:0003677 --dry-run
#   just gene-hypothesis-research falcon human TP53 --focus-type core-function --hypothesis "TP53 directly binds DNA"
[positional-arguments]
gene-hypothesis-research provider organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    provider="$1"
    organism="$2"
    gene="$3"
    shift 3
    args=("$@")
    # OpenScientist defaults: >=3 iterations for a real run, and a generous job
    # timeout. Fold-discovery / structural runs routinely exceed the upstream
    # 3600s default (they cancel mid-analysis), so default to 7200s -- the
    # maximum the API allows (OpenScientistParams.timeout is capped at le=7200).
    # Keep --timeout-seconds (subprocess wall) above this; the script default does.
    if [[ "$provider" == "openscientist" ]]; then
        has_separator=false
        has_max_iterations=false
        has_timeout=false
        expect_param=false
        if [[ ${#args[@]} -gt 0 ]]; then
            for arg in "${args[@]}"; do
                if [[ "$has_separator" == false ]]; then
                    if [[ "$arg" == "--" ]]; then has_separator=true; fi
                    continue
                fi
                if [[ "$expect_param" == true ]]; then
                    if [[ "$arg" == max_iterations=* ]]; then has_max_iterations=true; fi
                    if [[ "$arg" == timeout=* ]]; then has_timeout=true; fi
                    expect_param=false
                    continue
                fi
                case "$arg" in
                    --param) expect_param=true ;;
                    --param=max_iterations=*) has_max_iterations=true ;;
                    --param=timeout=*) has_timeout=true ;;
                esac
            done
        fi
        extra=()
        if [[ "$has_max_iterations" == false ]]; then extra+=(--param max_iterations=3); fi
        if [[ "$has_timeout" == false ]]; then extra+=(--param timeout=7200); fi
        if [[ ${#extra[@]} -gt 0 ]]; then
            if [[ "$has_separator" == true ]]; then
                args+=("${extra[@]}")
            else
                args+=(-- "${extra[@]}")
            fi
        fi
    fi
    if [[ ${#args[@]} -gt 0 ]]; then
        uv run python scripts/gene_hypothesis_deep_research.py run "$organism" "$gene" "$provider" "${args[@]}"
    else
        uv run python scripts/gene_hypothesis_deep_research.py run "$organism" "$gene" "$provider"
    fi

# Run focused deep research for every core_functions[*] record in one gene
# Existing provider outputs are skipped unless --overwrite is supplied.
# Examples:
#   just gene-hypothesis-research-all-core openscientist human SCO1 --dry-run
#   just gene-hypothesis-research-all-core openscientist human SCO1 -- --param use_hypotheses=true
[positional-arguments]
gene-hypothesis-research-all-core provider organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    provider="$1"
    organism="$2"
    gene="$3"
    shift 3
    args=("$@")
    # OpenScientist defaults: >=3 iterations for a real run, and a generous job
    # timeout. Fold-discovery / structural runs routinely exceed the upstream
    # 3600s default (they cancel mid-analysis), so default to 7200s -- the
    # maximum the API allows (OpenScientistParams.timeout is capped at le=7200).
    # Keep --timeout-seconds (subprocess wall) above this; the script default does.
    if [[ "$provider" == "openscientist" ]]; then
        has_separator=false
        has_max_iterations=false
        has_timeout=false
        expect_param=false
        if [[ ${#args[@]} -gt 0 ]]; then
            for arg in "${args[@]}"; do
                if [[ "$has_separator" == false ]]; then
                    if [[ "$arg" == "--" ]]; then has_separator=true; fi
                    continue
                fi
                if [[ "$expect_param" == true ]]; then
                    if [[ "$arg" == max_iterations=* ]]; then has_max_iterations=true; fi
                    if [[ "$arg" == timeout=* ]]; then has_timeout=true; fi
                    expect_param=false
                    continue
                fi
                case "$arg" in
                    --param) expect_param=true ;;
                    --param=max_iterations=*) has_max_iterations=true ;;
                    --param=timeout=*) has_timeout=true ;;
                esac
            done
        fi
        extra=()
        if [[ "$has_max_iterations" == false ]]; then extra+=(--param max_iterations=3); fi
        if [[ "$has_timeout" == false ]]; then extra+=(--param timeout=7200); fi
        if [[ ${#extra[@]} -gt 0 ]]; then
            if [[ "$has_separator" == true ]]; then
                args+=("${extra[@]}")
            else
                args+=(-- "${extra[@]}")
            fi
        fi
    fi
    if [[ ${#args[@]} -gt 0 ]]; then
        uv run python scripts/gene_hypothesis_deep_research.py run-all-core "$organism" "$gene" "$provider" "${args[@]}"
    else
        uv run python scripts/gene_hypothesis_deep_research.py run-all-core "$organism" "$gene" "$provider"
    fi

# Run one synthesis query over all core_functions[*] records in one gene
# Examples:
#   just gene-hypothesis-research-combined-core openscientist human SCO1 --dry-run
#   just gene-hypothesis-research-combined-core openscientist human SCO1 -- --param use_hypotheses=true
[positional-arguments]
gene-hypothesis-research-combined-core provider organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    provider="$1"
    organism="$2"
    gene="$3"
    shift 3
    args=("$@")
    # OpenScientist defaults: >=3 iterations for a real run, and a generous job
    # timeout. Fold-discovery / structural runs routinely exceed the upstream
    # 3600s default (they cancel mid-analysis), so default to 7200s -- the
    # maximum the API allows (OpenScientistParams.timeout is capped at le=7200).
    # Keep --timeout-seconds (subprocess wall) above this; the script default does.
    if [[ "$provider" == "openscientist" ]]; then
        has_separator=false
        has_max_iterations=false
        has_timeout=false
        expect_param=false
        if [[ ${#args[@]} -gt 0 ]]; then
            for arg in "${args[@]}"; do
                if [[ "$has_separator" == false ]]; then
                    if [[ "$arg" == "--" ]]; then has_separator=true; fi
                    continue
                fi
                if [[ "$expect_param" == true ]]; then
                    if [[ "$arg" == max_iterations=* ]]; then has_max_iterations=true; fi
                    if [[ "$arg" == timeout=* ]]; then has_timeout=true; fi
                    expect_param=false
                    continue
                fi
                case "$arg" in
                    --param) expect_param=true ;;
                    --param=max_iterations=*) has_max_iterations=true ;;
                    --param=timeout=*) has_timeout=true ;;
                esac
            done
        fi
        extra=()
        if [[ "$has_max_iterations" == false ]]; then extra+=(--param max_iterations=3); fi
        if [[ "$has_timeout" == false ]]; then extra+=(--param timeout=7200); fi
        if [[ ${#extra[@]} -gt 0 ]]; then
            if [[ "$has_separator" == true ]]; then
                args+=("${extra[@]}")
            else
                args+=(-- "${extra[@]}")
            fi
        fi
    fi
    if [[ ${#args[@]} -gt 0 ]]; then
        uv run python scripts/gene_hypothesis_deep_research.py run-combined-core "$organism" "$gene" "$provider" "${args[@]}"
    else
        uv run python scripts/gene_hypothesis_deep_research.py run-combined-core "$organism" "$gene" "$provider"
    fi

# Find independent literature support for a gene-function hypothesis via deep research
# Recall-tuned (expect false positives an agent then sifts); general-purpose,
# not tied to IBA. Supply the hypothesis as free text, an existing annotation,
# or a GO term. Intended for the fast `asta` provider but works with any provider.
# Examples:
#   just gene-function-support asta human TP53 --hypothesis "TP53 is a sequence-specific DNA-binding transcription factor" --dry-run
#   just gene-function-support asta human TP53 --annotation-term-id GO:0003700
#   just gene-function-support asta human TP53 --term-id GO:0003700 --term-label "DNA-binding transcription factor activity"
[positional-arguments]
gene-function-support provider organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    provider="$1"
    organism="$2"
    gene="$3"
    shift 3
    args=("$@")
    # Support runs have a 5400s Python wall timeout, so only add the iteration
    # default here; a 7200s provider timeout would outlive the wrapper process.
    has_separator=false
    has_max_iterations=false
    expect_param=false
    if [[ ${#args[@]} -gt 0 ]]; then
        for arg in "${args[@]}"; do
            if [[ "$has_separator" == false ]]; then
                if [[ "$arg" == "--" ]]; then has_separator=true; fi
                continue
            fi
            if [[ "$expect_param" == true ]]; then
                if [[ "$arg" == max_iterations=* ]]; then has_max_iterations=true; fi
                expect_param=false
                continue
            fi
            case "$arg" in
                --param) expect_param=true ;;
                --param=max_iterations=*) has_max_iterations=true ;;
            esac
        done
    fi
    if [[ "$provider" == "openscientist" && "$has_max_iterations" == false ]]; then
        if [[ "$has_separator" == true ]]; then
            args+=(--param max_iterations=3)
        else
            args+=(-- --param max_iterations=3)
        fi
    fi
    if [[ ${#args[@]} -gt 0 ]]; then
        uv run python scripts/gene_hypothesis_deep_research.py run-function-support "$organism" "$gene" "$provider" "${args[@]}"
    else
        uv run python scripts/gene_hypothesis_deep_research.py run-function-support "$organism" "$gene" "$provider"
    fi

# List IBA annotations that are candidates for support-finding research
# By default only IBAs lacking independent PMID/DOI support are listed.
# Examples:
#   just gene-iba-support-list human CFAP300
#   just gene-iba-support-list human CFAP300 --missing-provider asta
#   just gene-iba-support-list human CFAP300 --include-supported
[positional-arguments]
gene-iba-support-list organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2
    uv run python scripts/gene_hypothesis_deep_research.py list-iba "$organism" "$gene" "$@"

# Find independent literature support for a gene's IBA annotations via deep research
# Thin wrapper over gene-function-support: feeds each IBA annotation in as a
# neutral gene-function hypothesis. Recall-tuned (expect false positives).
# By default only IBAs lacking independent support are researched; existing
# provider outputs are skipped unless --overwrite is supplied.
# Examples:
#   just gene-iba-support-research asta human CFAP300 --dry-run
#   just gene-iba-support-research asta human CFAP300 --annotation-term-id GO:0005737
#   just gene-iba-support-research asta human CFAP300 --include-supported
[positional-arguments]
gene-iba-support-research provider organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    provider="$1"
    organism="$2"
    gene="$3"
    shift 3
    args=("$@")
    # Support runs have a 5400s Python wall timeout, so only add the iteration
    # default here; a 7200s provider timeout would outlive the wrapper process.
    has_separator=false
    has_max_iterations=false
    expect_param=false
    if [[ ${#args[@]} -gt 0 ]]; then
        for arg in "${args[@]}"; do
            if [[ "$has_separator" == false ]]; then
                if [[ "$arg" == "--" ]]; then has_separator=true; fi
                continue
            fi
            if [[ "$expect_param" == true ]]; then
                if [[ "$arg" == max_iterations=* ]]; then has_max_iterations=true; fi
                expect_param=false
                continue
            fi
            case "$arg" in
                --param) expect_param=true ;;
                --param=max_iterations=*) has_max_iterations=true ;;
            esac
        done
    fi
    if [[ "$provider" == "openscientist" && "$has_max_iterations" == false ]]; then
        if [[ "$has_separator" == true ]]; then
            args+=(--param max_iterations=3)
        else
            args+=(-- --param max_iterations=3)
        fi
    fi
    if [[ ${#args[@]} -gt 0 ]]; then
        uv run python scripts/gene_hypothesis_deep_research.py run-iba-support "$organism" "$gene" "$provider" "${args[@]}"
    else
        uv run python scripts/gene_hypothesis_deep_research.py run-iba-support "$organism" "$gene" "$provider"
    fi

# ============== ASSAY_TO_FUNCTION readout-mining pipeline ==============

# Mine review prose and the publications corpus for assay/readout usage, then
# QC + flag re-review candidates. Always inspect reports/*matched_string_counts*
# for substring false positives before trusting a class total.
[positional-arguments]
assay-mine *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run python projects/ASSAY_TO_FUNCTION/mine_readouts.py "$@"
    uv run python projects/ASSAY_TO_FUNCTION/mine_papers.py "$@"

# Broader, paper-only join across primary and supporting references. Keep its
# outputs separate from the canonical primary-reference reports by default.
[positional-arguments]
assay-mine-supporting *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run python projects/ASSAY_TO_FUNCTION/mine_papers.py \
        --include-supporting \
        --out-dir projects/ASSAY_TO_FUNCTION/reports/with_supporting \
        "$@"

[positional-arguments]
assay-flag *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run python projects/ASSAY_TO_FUNCTION/flag_candidates.py "$@"

# Consolidate the 60-class catalog + mined matches into summary TSV/MD + figure.
[positional-arguments]
assay-consolidate *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run --with matplotlib python projects/ASSAY_TO_FUNCTION/consolidate.py "$@"

# Stage (human-gated) OpenScientist hypothesis prompts from flagged_candidates.tsv.
# This writes committed prompt.md files and prints submit commands but NEVER
# submits a (paid) job. Reserve submission for cases where a cited literature
# adjudication actually changes the curation decision.
# Examples:
#   just assay-stage-hypotheses --discriminator indirect_ligand --max 5
#   just assay-stage-hypotheses --gene STAT3 --go-id GO:0030335
[positional-arguments]
assay-stage-hypotheses *args:
    #!/usr/bin/env bash
    set -euo pipefail
    uv run python projects/ASSAY_TO_FUNCTION/stage_hypotheses.py "$@"

# Term deep research (open-ended biological concepts)
# Examples:
#   just term-deep-research-openai "JAK-STAT pathway"
#   just term-deep-research-openai "OXPHOS complex"
#   just term-deep-research-openai "Cellulosome"
#   just term-deep-research-perplexity "Respiratory complex I"
#   just term-deep-research-perplexity-lite "Iron-sulfur cluster biogenesis"
[positional-arguments]
term-deep-research-openai concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" openai "${@:2}"

[positional-arguments]
term-deep-research-perplexity concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" perplexity "${@:2}"

[positional-arguments]
term-deep-research-perplexity-lite concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" perplexity-lite "${@:2}"

[positional-arguments]
term-deep-research-falcon concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" falcon "${@:2}"

[positional-arguments]
term-deep-research-cyberian concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" cyberian "${@:2}"

[positional-arguments]
term-deep-research-codex concept *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/concept_deep_research_wrapper.py "$1" codex "${@:2}"

# Module deep research (targets module YAMLs and writes beside the YAML by default)
# Examples:
#   just module-deep-research-perplexity peroxisome-lifecycle
#   just module-deep-research-openai modules/gluconeogenesis.yaml
#   just module-deep-research-perplexity-lite peroxisome-lifecycle --dry-run
[positional-arguments]
module-deep-research-openai module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" openai "${@:2}"

[positional-arguments]
module-deep-research-perplexity module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" perplexity "${@:2}"

[positional-arguments]
module-deep-research-perplexity-lite module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" perplexity-lite "${@:2}"

[positional-arguments]
module-deep-research-falcon module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" falcon "${@:2}"

[positional-arguments]
module-deep-research-cyberian module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" cyberian "${@:2}"

[positional-arguments]
module-deep-research-openscientist module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" openscientist "${@:2}"

[positional-arguments]
module-deep-research-claude-code module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" claude-code "${@:2}"

[positional-arguments]
module-deep-research-codex module *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_deep_research_wrapper.py "$1" codex "${@:2}"

# Species/taxon-specific module + pathway research. This writes to the project
# support folder when a project can be resolved, e.g. projects/P_PUTIDA/deep-research/.
# Examples:
#   just module-pathway-deep-research-falcon "central carbon metabolism" ppu00020 PSEPK --dry-run
#   just module-pathway-deep-research falcon "aromatic compound catabolism" ppu01220 PSEPK
[positional-arguments]
module-pathway-deep-research provider module pathway organism *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_pathway_taxon_deep_research_wrapper.py "$2" "$3" "$4" "$1" "${@:5}"

[positional-arguments]
module-pathway-deep-research-falcon module pathway organism *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/module_pathway_taxon_deep_research_wrapper.py "$1" "$2" "$3" falcon "${@:4}"

# Fetch a specific PMID
[positional-arguments]
fetch-pmid pmid *args:
    #!/usr/bin/env bash
    set -euo pipefail
    pmids=("$1")
    shift
    while (( $# > 0 )) && [[ "$1" =~ ^(PMID:)?[0-9]+$ ]]; do
        pmids+=("$1")
        shift
    done
    output_dir="publications"
    if (( $# > 0 )) && [[ "$1" != -* ]]; then
        output_dir="$1"
        shift
    fi
    uv run ai-gene-review fetch-pmid "${pmids[@]}" --output-dir "$output_dir" "$@"

# Fetch all PMIDs referenced in a gene's review file
[positional-arguments]
fetch-gene-pmids organism gene *args:
    #!/usr/bin/env bash
    set -euo pipefail
    organism="$1"
    gene="$2"
    shift 2
    output_dir="publications"
    if (( $# > 0 )) && [[ "$1" != -* ]]; then
        output_dir="$1"
        shift
    fi
    uv run ai-gene-review fetch-gene-pmids "$organism" "$gene" --output-dir "$output_dir" "$@"

# Fetch FEBA/RB-TnSeq fitness evidence for a bacterial gene.
# Writes genes/ORGANISM/GENE/GENE-fitness.md.
# Example: just fetch-fitness ECOLI SlyD
[positional-arguments]
fetch-fitness organism gene:
    uv run python scripts/fetch_fitness_data.py "$1" "$2"

# Fetch PMIDs from a file
[positional-arguments]
fetch-pmids-from-file file *args:
    #!/usr/bin/env bash
    set -euo pipefail
    input_file="$1"
    shift
    output_dir="publications"
    if (( $# > 0 )) && [[ "$1" != -* ]]; then
        output_dir="$1"
        shift
    fi
    uv run ai-gene-review fetch-pmids-from-file "$input_file" --output-dir "$output_dir" "$@"

# Refresh PMID titles in gene review YAML files (replaces TODO placeholders with actual titles)
[positional-arguments]
refresh-pmid-titles organism="" gene="":
    #!/usr/bin/env bash
    if [ -n "$1" ] && [ -n "$2" ]; then
        echo "Refreshing PMID titles for $1/$2..."
        uv run python src/ai_gene_review/cli/refresh_pmid_titles.py "genes/$1/$2/$2-ai-review.yaml"
    elif [ -n "$1" ]; then
        echo "Refreshing PMID titles for all $1 genes..."
        for yaml in "genes/$1"/*/*-ai-review.yaml; do
            if [ -f "$yaml" ]; then
                uv run python src/ai_gene_review/cli/refresh_pmid_titles.py "$yaml"
            fi
        done
    else
        echo "Refreshing PMID titles for all genes..."
        uv run python src/ai_gene_review/cli/refresh_pmid_titles.py --all-genes
    fi

# Refresh PMID titles for all genes (alias)
refresh-all-pmid-titles:
    uv run python src/ai_gene_review/cli/refresh_pmid_titles.py --all-genes

# Validate gene review YAML files against LinkML schema (for multiple files or patterns)
# Update ontology term cache from current annotations
# Examples:
#   just update-cache            # Update GO cache only (default)
#   just update-cache go         # Update GO cache
#   just update-cache all        # Update all ontology caches
update-cache ontology="go":
    @echo "Updating ontology cache for {{ontology}}..."
    uv run python src/ai_gene_review/tools/build_ontology_cache.py --ontology {{quote(ontology)}}

# Fix incorrect ontology term labels in YAML files using cache
# Examples:
#   just fix-labels                          # Fix all files (dry run)
#   just fix-labels --write                  # Fix all files (write changes)
#   just fix-labels genes/human/TP53/TP53-ai-review.yaml --write   # Fix specific file
[positional-arguments]
fix-labels *args:
    #!/usr/bin/env bash
    dry_run=(--dry-run)
    paths=()
    for arg in "$@"; do
        if [[ "$arg" == --write ]]; then
            dry_run=()
        else
            paths+=("$arg")
        fi
    done
    uv run python src/ai_gene_review/tools/fix_labels.py "${dry_run[@]}" "${paths[@]}"

# Schema-only validation (fast, structure check)
[group('QC')]
[positional-arguments]
validate-schema file:
    uv run linkml-validate --schema "{{schema_path}}" --target-class GeneReview "$1"

# Schema validation for all gene review files
[group('QC')]
validate-schema-all:
    #!/usr/bin/env bash
    set -e
    for f in genes/*/*/*-ai-review.yaml; do
        echo "Validating: $f"
        uv run linkml-validate --schema "{{schema_path}}" --target-class GeneReview "$f"
    done

# Term validation (ontology labels + dynamic enum membership)
[group('QC')]
[positional-arguments]
validate-terms file:
    "{{term_validator}}" validate-data "$1" -s "{{schema_path}}" -t GeneReview --labels -c "{{oak_config}}"

# Term validation for all gene review files
[group('QC')]
validate-terms-all:
    #!/usr/bin/env bash
    set -e
    for f in genes/*/*/*-ai-review.yaml; do
        echo "Validating terms: $f"
        "{{term_validator}}" validate-data "$f" -s "{{schema_path}}" -t GeneReview --labels -c "{{oak_config}}"
    done

# Reference validation (publication titles + supporting text snippets)
[group('QC')]
[positional-arguments]
validate-references file:
    "{{ref_validator}}" validate data "$1" --schema "{{schema_path}}" --target-class GeneReview --config "{{ref_validator_config}}"

# Schema and source-evidence validation for external prediction review sidecars.
# Missing publication caches are fetched; unavailable sources fail rather than
# silently certifying an unchecked quotation. Caches remain regenerable context.
[group('QC')]
[positional-arguments]
validate-predictions +files:
    just _validate-predictions true "$@"

# Every prediction review, including the BioReason/GO-GPT sidecars. Run by the
# weekly/manual CI pass, the merge queue and on validation-infrastructure
# changes. No --fetch: publication caches are committed, so a missing one is an
# error to fix, not something a scheduled run should download.
[group('QC')]
validate-predictions-all:
    #!/usr/bin/env bash
    set -euo pipefail
    files=(genes/*/*/*predictions*.yaml)
    just _validate-predictions false "${files[@]}"

# Shared by the two recipes above, so their checks cannot drift apart;
# `fetch` (true/false) is the only difference.
[positional-arguments]
_validate-predictions fetch +files:
    #!/usr/bin/env bash
    set -eu
    shift # The first argument selects the fetch policy.
    just validate-prediction-terms "$@"
    uv run python -m ai_gene_review.validation.prediction_evidence {{ if fetch == "true" { "--fetch" } else if fetch == "false" { "" } else { error("fetch must be true or false") } }} --require-excerpts --report reports/prediction-evidence.json "$@"

# Schema and term validation for prediction files. In a PredictionReview the only
# bound slot is `taxon`, so the term phase checks the taxon id and label only;
# predicted GO terms are deliberately unbound (a model may predict an obsolete or
# nonexistent id, and the file must record it faithfully). It also rejects GOA
# files cited as support (supporting_text_goa_file), so it can run on its own;
# validate-predictions adds the source-evidence check. Same blocking policy as
# validate-all.
[group('QC')]
[positional-arguments]
validate-prediction-terms +files:
    #!/usr/bin/env bash
    set -uo pipefail
    uv run linkml-validate --schema "{{schema_path}}" --target-class PredictionReview "$@" || exit 1
    # scripts/term_validate.sh normalizes a transient ontology-service outage
    # (exit 97 skip, or exit 96 under TERM_VALIDATION_STRICT) so an EBI blip cannot
    # jam the merge queue; every other case passes through unchanged, so the grep
    # below still classifies ❌ ERROR / NCBITaxon mismatch (blocking) vs advisory
    # ⚠️ WARN (validate-data exits 1 for both). See the script header.
    out=$(scripts/term_validate.sh validate-data "$@" -s "{{schema_path}}" -t PredictionReview --labels -c "{{oak_config}}" 2>&1)
    rc=$?
    echo "$out"
    if [ "$rc" -eq 97 ]; then
        echo "::warning::Ontology service unavailable; prediction term validation skipped (not a data error)."
    elif [ "$rc" -eq 96 ]; then
        echo "✗ Ontology service unavailable during strict term validation (full pass blocks)"
        exit 1
    elif [ $rc -ne 0 ] && echo "$out" | grep -qE "❌[[:space:]]*ERROR|Traceback|Label mismatch for '?NCBITaxon:"; then
        exit 1
    fi
    uv run validate-goa-support "$@"

# Reference validation for all gene review files
[group('QC')]
validate-references-all:
    #!/usr/bin/env bash
    set -e
    for f in genes/*/*/*-ai-review.yaml; do
        echo "Validating references: $f"
        "{{ref_validator}}" validate data "$f" --schema "{{schema_path}}" --target-class GeneReview --config "{{ref_validator_config}}"
    done

# Warm the reference cache (publications/) so validate-all stops re-fetching.
# Fetches every referenced PMID/DOI (with full text) into the cache; commit the result.
[group('QC')]
warm-references:
    uv run python scripts/warm_reference_cache.py

# Pass one argument per file (quote each path that contains spaces).
[positional-arguments]
validate-files +files:
    uv run ai-gene-review validate "$@"

validate-deep-research:
    uv run python scripts/validate_deep_research.py

# Aggregate all curated KnowledgeGap entries into a structured register
# (reports/knowledge_gaps.tsv + projects/FUNCTION_KNOWLEDGE_GAPS/structured-gaps.md)
aggregate-knowledge-gaps:
    uv run python scripts/aggregate_knowledge_gaps.py

# Check every PMID cited by the gene reviews against PubMed retraction metadata
# (projects/RETRACTIONS/retraction-check.tsv/.json + retraction-register.md).
# Makes ~130 NCBI E-utilities requests; set NCBI_API_KEY to raise the rate limit.
[positional-arguments]
check-retractions *ARGS:
    uv run python projects/RETRACTIONS/check_retractions.py "$@"

# Validate module YAML files: (1) structural schema validation against
# ModuleReview, and (2) custom module validation: ontology term-label checks,
# GO branch checks for known F/P/C slots, PANTHER/PAINT PTN checks, and template
# conformance. The external linkml-term-validator only checks enum-bound slots,
# which ModuleReview lacks, so module semantics are checked by the project's
# module_validator instead. Pass module files to validate only those.
[positional-arguments]
validate-modules *files: ensure-panther-members
    #!/usr/bin/env bash
    set -uo pipefail
    files=("$@")
    if [ ${#files[@]} -eq 0 ]; then
        while IFS= read -r f; do
            files+=("$f")
        done < <(find modules -type f \( -name "*.yaml" -o -name "*.yml" \) 2>/dev/null | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No module YAML files found"
        exit 0
    fi
    rc=0
    echo "Schema-validating ${#files[@]} modules (batch)..."
    uv run linkml-validate --schema "{{schema_path}}" --target-class ModuleReview "${files[@]}" || rc=1
    echo "Validating module term labels, reference titles, and supporting_text..."
    # module_validator also verifies references and quotes:
    #  - each literature title (references list or EvidenceItem) must match the
    #    cited publication title (catches wrong PMIDs and stale/abbreviated titles);
    #  - each supporting_text quote, in any slot (source_id, reference_id,
    #    findings), must be a verbatim (normalized) substring of its source:
    #    publications/ for PMID/DOI, the file on disk for file:/Reactome: (#6021).
    # Every quote failure is an error.
    scripts/in_shards.sh uv run python -m ai_gene_review.validation.module_validator -- "${files[@]}" || rc=1
    exit "$rc"

# Validate only the modules a diff against BASE can change: changed modules and
# those mentioning a changed module, gene accession, family, PTN node, reference
# or file (see src/ai_gene_review/validation/ci_scope.py). Code, config and
# PANTHER-artifact changes validate every module.
# Example: just validate-modules-changed origin/main
validate-modules-changed base:
    #!/usr/bin/env bash
    set -uo pipefail
    scope=$(uv run python -m ai_gene_review.validation.ci_scope modules --base {{quote(base)}}) || exit 1
    if [ "$scope" = "all" ]; then
        echo "Change can affect every module; validating all of them."
        exec just validate-modules
    fi
    modules=()
    while IFS=$'\t' read -r kind path; do
        [ "$kind" = module ] && modules+=("$path")
    done <<< "$scope"
    if [ ${#modules[@]} -eq 0 ]; then
        echo "No change can affect module validation; skipping."
        exit 0
    fi
    echo "Validating ${#modules[@]} affected module(s)."
    exec just validate-modules "${modules[@]}"

# Full validation of a single gene file (schema + terms + references + best practices)
[group('QC')]
[positional-arguments]
validate organism gene:
    #!/usr/bin/env bash
    set -e
    file="genes/$1/$2/$2-ai-review.yaml"
    uv run ai-gene-review validate --verbose --terms "$file"
    sidecar="${file%-ai-review.yaml}-regulatory-evidence.yaml"
    if [[ -f "$sidecar" ]]; then
        uv run --group dev python projects/P_PUTIDA/validate_regulatory_evidence.py "$sidecar"
    fi
    echo ""
    echo "Checking PMID references in markdown files..."
    uv run python src/ai_gene_review/tools/validate_pmid_references.py "genes/$1/$2/"
    echo "✓ All validations passed for $1/$2"

# Run valid/invalid example tests using the real validation pipeline.
# Valid examples must pass all 3 stages (schema + terms + best practices).
# Invalid examples must fail at least one stage.
[group('QC')]
test-examples:
    #!/usr/bin/env bash
    set -euo pipefail
    pass=0; fail=0; skipped=0; errors=()
    # Route the term-validator stages through scripts/term_validate.sh so a
    # transient ontology-service outage does not mark a valid example as failed
    # or (worse) score an invalid example as "correctly rejected" when nothing
    # was actually checked. Exit 97 = outage skip (non-strict), exit 96 = outage
    # under TERM_VALIDATION_STRICT (the weekly/manual pass blocks). No per-file
    # retries (the first outage short-circuits the rest via svc_state) so a
    # sustained outage cannot stall this per-file loop. Set -e is active, so the
    # helper's status is captured with `|| trc=$?`.
    export TERM_VALIDATE_RETRIES=0
    svc_state=""   # "" | skip | fail, once the service is seen to be down

    echo "=== Valid examples (must pass) ==="
    for f in tests/data/valid/*.yaml; do
        name="$(basename "$f")"
        ok=true
        uv run linkml-validate --schema "{{schema_path}}" --target-class GeneReview "$f" > /dev/null 2>&1 || ok=false
        if $ok; then
            if [ "$svc_state" = skip ]; then
                echo "  ⊘ $name (term check skipped: ontology service unavailable)"; skipped=$((skipped + 1)); continue
            elif [ "$svc_state" = fail ]; then
                echo "  ✗ $name (ontology service unavailable, strict)"; errors+=("VALID $name: service unavailable (strict)"); fail=$((fail + 1)); continue
            fi
            trc=0
            scripts/term_validate.sh validate-data "$f" -s "{{schema_path}}" -t GeneReview --labels -c "{{oak_config}}" > /dev/null 2>&1 || trc=$?
            if [ "$trc" -eq 97 ]; then
                svc_state=skip
                echo "  ⊘ $name (term check skipped: ontology service unavailable)"; skipped=$((skipped + 1)); continue
            elif [ "$trc" -eq 96 ]; then
                svc_state=fail
                echo "  ✗ $name (ontology service unavailable, strict)"; errors+=("VALID $name: service unavailable (strict)"); fail=$((fail + 1)); continue
            elif [ "$trc" -ne 0 ]; then
                ok=false
            fi
        fi
        if $ok; then
            echo "  ✓ $name"
            pass=$((pass + 1))
        else
            echo "  ✗ $name (should pass but failed)"
            errors+=("VALID $name failed")
            fail=$((fail + 1))
        fi
    done

    echo ""
    echo "=== Invalid examples (must fail) ==="
    for f in tests/data/invalid/*.yaml; do
        name="$(basename "$f")"
        # Run schema validation — if it fails, good (expected)
        if ! uv run linkml-validate --schema "{{schema_path}}" --target-class GeneReview "$f" > /dev/null 2>&1; then
            echo "  ✓ $name (correctly rejected by schema)"
            pass=$((pass + 1))
            continue
        fi
        # Schema passed, so the term validator must be the one to reject it. A
        # service outage cannot confirm that, so never score such a file as
        # "correctly rejected": skip it (non-strict) or fail (strict).
        if [ "$svc_state" = skip ]; then
            echo "  ⊘ $name (term check skipped: ontology service unavailable)"; skipped=$((skipped + 1)); continue
        elif [ "$svc_state" = fail ]; then
            echo "  ✗ $name (ontology service unavailable, strict)"; errors+=("INVALID $name: service unavailable (strict)"); fail=$((fail + 1)); continue
        fi
        trc=0
        scripts/term_validate.sh validate-data "$f" -s "{{schema_path}}" -t GeneReview --labels -c "{{oak_config}}" > /dev/null 2>&1 || trc=$?
        if [ "$trc" -eq 97 ]; then
            svc_state=skip
            echo "  ⊘ $name (term check skipped: ontology service unavailable)"; skipped=$((skipped + 1))
        elif [ "$trc" -eq 96 ]; then
            svc_state=fail
            echo "  ✗ $name (ontology service unavailable, strict)"; errors+=("INVALID $name: service unavailable (strict)"); fail=$((fail + 1))
        elif [ "$trc" -ne 0 ]; then
            echo "  ✓ $name (correctly rejected by term validator)"
            pass=$((pass + 1))
        else
            echo "  ✗ $name (should fail but passed)"
            errors+=("INVALID $name passed")
            fail=$((fail + 1))
        fi
    done

    echo ""
    echo "Results: $pass passed, $fail failed, $skipped skipped"
    if [ "$skipped" -gt 0 ]; then
        echo "::warning::$skipped example(s) had term validation skipped (ontology service unavailable)."
    fi
    if [ $fail -gt 0 ]; then
        echo "Failures:"
        for e in "${errors[@]}"; do echo "  - $e"; done
        exit 1
    fi

# Alias for validate
[positional-arguments]
validate-gene organism gene:
    just validate "$1" "$2"

# Validate with verbose output
[positional-arguments]
validate-gene-verbose organism gene:
    uv run ai-gene-review validate "genes/$1/$2/$2-ai-review.yaml" --verbose --ontology-checks

# Validate all genes for an organism (shows detailed errors by default)
[positional-arguments]
validate-organism organism:
    @mkdir -p reports
    uv run ai-gene-review validate --verbose --ontology-checks --tsv-output "reports/validation-$1.tsv" "genes/$1/*/*-ai-review.yaml"

# Validate all genes that contain a specific top-level tag in their review YAML
# Example: just validate-tag UPB
validate-tag tag:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p reports

    tmp_file="$(mktemp)"
    trap 'rm -f "${tmp_file}"' EXIT

    uv run python scripts/find_genes_by_tag.py "{{tag}}" > "${tmp_file}"

    match_count="$(wc -l < "${tmp_file}" | tr -d ' ')"
    if [ "${match_count}" -eq 0 ]; then
        echo "No gene review files found with tag: {{tag}}"
        exit 1
    fi

    tag_slug="$(echo "{{tag}}" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9._-]/_/g')"
    report_path="reports/validation-tag-${tag_slug}.tsv"

    echo "Validating ${match_count} gene review file(s) with tag '{{tag}}'..."
    files=()
    while IFS= read -r file; do files+=("$file"); done < "${tmp_file}"
    uv run ai-gene-review validate --verbose --ontology-checks --tsv-output "${report_path}" "${files[@]}"
    echo "Wrote validation report to ${report_path}"

# Validate ONLY the given changed gene-review files (full strict per-gene stack:
# schema + terms + references + best practices, plus PMID-markdown checks).
# Term/label-mismatch warnings are advisory; enum/not-found errors block.
# Source manifests and TSV paths select existing sibling reviews, even if the
# changed source was deleted. Other paths and deleted reviews are skipped.
# Used by CI to validate only the genes a PR touched instead of the whole corpus.
# Example: just validate-changed genes/human/TP53/TP53-ai-review.yaml genes/worm/lrx-1/lrx-1-ai-review.yaml
[group('QC')]
[positional-arguments]
validate-changed *files:
    #!/usr/bin/env bash
    set -uo pipefail
    existing=()
    for f in "$@"; do
        if [[ "$f" == genes/*/*/*-ai-review.yaml && -f "$f" ]]; then
            existing+=("$f")
        elif [[ "$f" == genes/*/*/*-goa-snapshots.yaml || "$f" == genes/*/*/*.tsv ]]; then
            # Select before testing source existence: deletion must validate the
            # surviving review and report any missing mandatory/pinned source.
            # Do not parse a manifest here; malformed manifests must not evade CI.
            for review in "$(dirname "$f")"/*-ai-review.yaml; do
                [[ -f "$review" ]] && existing+=("$review")
            done
        elif [[ ! -f "$f" ]]; then
            echo "Skipping deleted/missing file: $f"
        else
            echo "Skipping non gene-review file: $f"
        fi
    done
    if [ ${#existing[@]} -eq 0 ]; then
        echo "No existing changed gene-review files to validate."
        exit 0
    fi
    # Preserve embedded newlines with NUL records (Bash read -d and non-POSIX sort -z).
    unique=()
    while IFS= read -r -d '' review; do
        unique+=("$review")
    done < <(printf '%s\0' "${existing[@]}" | sort -zu)
    existing=("${unique[@]}")
    echo "Validating ${#existing[@]} changed gene-review file(s) (strict)..."
    rc=0
    uv run ai-gene-review validate --verbose --terms "${existing[@]}" || rc=1
    # PMID references in markdown, once per affected gene directory.
    # Each selected path starts with genes/, so removing its last component gives its directory.
    # Process substitution keeps rc updates in this shell.
    while IFS= read -r -d '' dir; do
        echo "Checking PMID references in $dir ..."
        uv run python src/ai_gene_review/tools/validate_pmid_references.py "$dir" || rc=1
    done < <(printf '%s\0' "${existing[@]%/*}" | sort -zu)
    if [ $rc -ne 0 ]; then
        echo "✗ Validation failed for one or more changed files (see above)"
        exit $rc
    fi
    echo "✓ All changed files passed validation."

# Check every supporting_text quote outside gene reviews against its source
# (modules, family reviews, GO-CAM reviews, rules, projects, evidence files), and every
# [source: ID "exact words"] marker in project pages; see
# ai_gene_review.validation.quote_check. Every failure is an error. Pass files to narrow it.
# Example: just validate-quotes
#          just validate-quotes modules/notch_signaling.yaml
[group('QC')]
[positional-arguments]
validate-quotes *args:
    uv run python -m ai_gene_review.validation.quote_check "$@"

# Report supporting_text quotes that end in the middle of a word, with the token
# from the source that completes each one (see
# ai_gene_review.validation.quote_truncation). Such a quote still passes
# validate-quotes -- it is a verbatim substring once whitespace is collapsed --
# but it usually lost the term it was adduced for ("reduction of 7-cyano-7-" for
# 7-cyano-7-deazaguanine). Reports only; repairing one edits curated prose.
# Example: just quote-truncation-audit
#          just quote-truncation-audit --kind mid_word
#          just quote-truncation-audit interpro/panther/PTHR14614/PTHR14614-review.yaml
[group('QC')]
[positional-arguments]
quote-truncation-audit *args:
    uv run python -m ai_gene_review.validation.quote_truncation "$@"

# Validate incoming supporting_text quotes affected by changed local source files.
# Example: just validate-incoming-quotes HEAD^ HEAD
[group('QC')]
[positional-arguments]
validate-incoming-quotes *args:
    uv run python -m ai_gene_review.validation.incoming_quote_dependencies "$@"

# List and triage every full_text_request, then do as much as your access allows:
# re-fetch open-access papers (anyone; --no-fetch skips it), sync signed excerpts
# and report papers go-claimstore holds in full (a local clone of the private
# store; --claimstore or GO_CLAIMSTORE_DIR), and with --deposit, push access and
# a Zotero library, curate excerpts for the requests in go-claimstore, validate,
# push and sync back. Full texts never enter this repository.
# Example: just full-text-requests --no-fetch -v
#          just full-text-requests --report reports/full-text-requests.yaml
#          just full-text-requests --deposit
[group('QC')]
[positional-arguments]
full-text-requests *args:
    uv run ai-gene-review full-text-requests run "$@"

# Replace the retired full_text_unavailable flag with full_text_request where a
# quote still needs the full text, and drop it everywhere else.
# Example: just migrate-full-text-flags genes/human/TP53/TP53-ai-review.yaml
[group('QC')]
[positional-arguments]
migrate-full-text-flags *files:
    uv run ai-gene-review full-text-requests migrate "$@"

# Copy signed excerpts (pre-verified quotes of full texts the repo may not
# redistribute) for every reference cited by any quote-carrying file
# (signed_excerpts_sync.referenced_in in conf/reference_validator_config.yaml)
# from a local checkout of the private store into signed_excerpts/. Add --check
# to only report drift.
# See docs/signed_excerpts.md for what a bundle attests.
# Example: just sync-signed-excerpts ../go-claimstore/signed_excerpts
#          just sync-signed-excerpts ../go-claimstore/signed_excerpts --check
[group('QC')]
[positional-arguments]
sync-signed-excerpts source *args:
    #!/usr/bin/env bash
    set -eu
    uv run linkml-reference-validator excerpts sync --source "$1" --signed-excerpts-dir signed_excerpts \
        --config "{{ref_validator_config}}" "${@:2}"

# List kept MF terms whose GO EC class contradicts the protein's UniProt EC
# (e.g. a "synthase" term on a "synthetase"). Same rule as the ec_class_conflict
# warning in `just validate`; writes reports/ec-class-conflicts.tsv (git-ignored).
# Example: just ec-class-audit genes/PSEPK/PP_2213/PP_2213-ai-review.yaml
[group('QC')]
[positional-arguments]
ec-class-audit *files:
    uv run python -m ai_gene_review.validation.ec_class_consistency "$@"

# List every GO:0005737 cytoplasm row the cytoplasm policy (projects/CYTOPLASM.md)
# would change: eukaryotic ACCEPT/NEW rows, MODIFYs to cytoplasm, core locations,
# isoform-specific terms and TOO_GENERAL rows covered only with a weaker qualifier
# (also warned by `just validate`), MODIFY on propagated eukaryotic rows,
# TOO_GENERAL rows nothing entails, and prokaryotic TOO_GENERAL rows. Prints
# domain x action tallies and writes reports/cytoplasm-policy.tsv (git-ignored).
# This is a worklist for revisits, not input to a bulk edit (see the project page).
# Loads the GO sqlite snapshot (downloaded on first use) for the TOO_GENERAL
# entailment; --no-ontology skips it, e.g. offline.
# Example: just cytoplasm-audit --no-ontology genes/human/TP53/TP53-ai-review.yaml
[group('QC')]
[positional-arguments]
cytoplasm-audit *files:
    uv run python -m ai_gene_review.validation.cytoplasm_policy "$@"

# List cellular-component terms GO restricts to cellular organisms (cytoplasm,
# nucleus, organelles, ...) that a viral review keeps, proposes or names as a core
# location, with the host-cell counterpart (e.g. GO:0030430 host cell cytoplasm).
# Same rule as the viral_host_terms warning in `just validate`; writes
# reports/viral-host-terms.tsv (git-ignored). See projects/CYTOPLASM.md.
# Example: just viral-host-audit genes/9INFA/M2/M2-ai-review.yaml
[group('QC')]
[positional-arguments]
viral-host-audit *files:
    uv run python -m ai_gene_review.validation.viral_host_terms "$@"

# List author-supplied GO ids (NEW rows and their extensions, core_functions,
# proposed_replacement_terms, proposed_parent, isoform_specific_terms) that an
# offline signal marks obsolete. Same rule as the
# obsolete_authored_term warning in `just validate`. The signals are incomplete --
# a hit is informative, a clean result does not prove the ids are live -- so this
# exits 0 by default; pass --strict to fail, --no-ontology to skip the GO snapshot.
# Example: just obsolete-term-audit genes/human/CPT1C/CPT1C-ai-review.yaml
[group('QC')]
[positional-arguments]
obsolete-term-audit *files:
    uv run python -m ai_gene_review.validation.obsolete_authored_terms "$@"

# List processes that modules assert for a gene and that neither GOA nor the
# gene's review carries: leads for NEW annotations, not annotations. Writes
# reports/module-annotation-leads.tsv (git-ignored). See modules/README.md.
[group('QC')]
[positional-arguments]
module-annotation-leads *args:
    uv run python -m ai_gene_review.module_annotation_leads "$@"

# Validate all gene review files (schema + references + best practices).
# Uses batch mode for schema and advisory term validation, then the CLI for
# per-file reference and best-practices checks.
[group('QC')]
validate-all:
    #!/usr/bin/env bash
    exit_code=0
    echo "Schema validation (batch)..."
    uv run python -m ai_gene_review.validation.schema_batch --schema "{{schema_path}}" --target-class GeneReview genes/*/*/*-ai-review.yaml || exit_code=1
    echo ""
    echo "Term validation (batch, errors block; GO label-mismatch warnings advisory)..."
    # Enum-membership / not-found errors (❌ ERROR) are fatal; GO label-mismatch
    # warnings (⚠️ WARN) are advisory because GOA/release label lag is expected and
    # bidirectional. NCBITaxon label mismatches on the bound taxon slot are fatal:
    # NCBITaxon labels have no such lag. Use just validate-terms for a fully strict check.
    # scripts/term_validate.sh normalizes a transient ontology-service outage so
    # an EBI blip cannot jam the merge queue (exit 97 = skip), while the weekly /
    # manual full pass runs with TERM_VALIDATION_STRICT set so an outage blocks
    # (exit 96) and the unverified terms are caught once the service is back. All
    # other cases pass through, so the grep still classifies ❌ ERROR / NCBITaxon
    # mismatch (blocking) vs advisory ⚠️ WARN. See the script header.
    term_out="$(scripts/in_shards.sh scripts/term_validate.sh validate-data -s "{{schema_path}}" -t GeneReview --labels -c "{{oak_config}}" -- genes/*/*/*-ai-review.yaml 2>&1)"
    term_rc=$?
    printf '%s\n' "$term_out"
    if [ "$term_rc" -eq 97 ]; then
        echo "::warning::Ontology service unavailable; term validation skipped (not a data error)."
    elif [ "$term_rc" -eq 96 ]; then
        echo "✗ Ontology service unavailable during strict term validation (full pass blocks)"
        exit_code=1
    elif [ "$term_rc" -gt 1 ]; then
        # 1 means "issues found", classified below; anything else is a crash or a
        # killed process, whose missing output must not read as a pass.
        echo "✗ Term validation did not finish (exit $term_rc)"
        exit_code=1
    elif printf '%s\n' "$term_out" | grep -qE "❌[[:space:]]*ERROR|Traceback"; then
        echo "✗ Term validation found errors (see above)"
        exit_code=1
    elif printf '%s\n' "$term_out" | grep -qE "Label mismatch for '?NCBITaxon:"; then
        echo "✗ Term validation found taxon labels that do not match NCBITaxon (see above)"
        exit_code=1
    else
        echo "✓ Term validation: no errors (label warnings, if any, are advisory)"
    fi
    echo ""
    echo "Reference validation (batch; errors block, advisory warnings allowed)..."
    # One linkml-reference-validator process per core (schema parsed once each),
    # rather than one process per file. Requires linkml-reference-validator >= 0.3.0.
    scripts/in_shards.sh "{{ref_validator}}" validate data --schema "{{schema_path}}" --target-class GeneReview --config "{{ref_validator_config}}" -- genes/*/*/*-ai-review.yaml || exit_code=1
    echo ""
    echo "Best practices validation..."
    mkdir -p reports
    uv run ai-gene-review validate --verbose --no-schema --no-references --ontology-checks --tsv-output reports/validation-all.tsv "genes/*/*/*-ai-review.yaml" || exit_code=1
    echo ""
    echo "Checking PMID references in all pathway markdown files..."
    uv run python src/ai_gene_review/tools/validate_pmid_references.py genes/ || exit_code=1
    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation completed with errors (see above)"
        exit $exit_code
    fi
    echo "✓ All validations passed!"

# Compliance report for recommended fields (separate from validation-all.tsv)
compliance-all:
    @echo "Analyzing evidence-aware compliance..."
    @mkdir -p reports
    uv run ai-gene-review compliance --config conf/qc_config.yaml --tsv-output reports/compliance-all.tsv --summary-output reports/compliance-summary.tsv "genes/*/*/*-ai-review.yaml"

# Compliance report with HTML dashboard (linkml-data-qc)
compliance-dashboard:
    @echo "Generating compliance dashboard..."
    @mkdir -p reports/compliance-dashboard
    uv run ai-gene-review compliance --config conf/qc_config.yaml --tsv-output reports/compliance-all.tsv --summary-output reports/compliance-summary.tsv --dashboard-dir reports/compliance-dashboard "genes/*/*/*-ai-review.yaml"

# Validate all gene review files (summary only, no details)
validate-all-summary:
    @mkdir -p reports
    uv run ai-gene-review validate --tsv-output reports/validation-summary.tsv "genes/*/*/*-ai-review.yaml"

# Validate all gene review files (strict mode - warnings become errors)
validate-all-strict:
    @mkdir -p reports
    uv run ai-gene-review validate --verbose --strict --tsv-output reports/validation-strict.tsv "genes/*/*/*-ai-review.yaml"

# Update status field for a single gene review file
[positional-arguments]
update-status organism gene:
    uv run ai-gene-review update-status "genes/$1/$2/$2-ai-review.yaml"

# Update status field for all gene reviews (dry run - shows what would be updated)
update-status-all-dry-run:
    uv run ai-gene-review update-status --dry-run

# Update status field for all gene reviews
update-status-all:
    uv run ai-gene-review update-status

# Check status field for all gene reviews and report issues only
check-status:
    uv run ai-gene-review update-status --report-only

# Update status field for a specific organism
[positional-arguments]
update-status-organism organism:
    #!/usr/bin/env bash
    echo "Updating status for all $1 genes..."
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            uv run ai-gene-review update-status "$yaml"
        fi
    done

# Comprehensive validation: YAML schema + PMID references + mermaid syntax
validate-comprehensive:
    @echo "==================== COMPREHENSIVE VALIDATION ===================="
    @echo ""
    @echo "Step 1/3: Validating YAML files against schema..."
    @echo "=================================================================="
    uv run ai-gene-review validate --verbose "genes/*/*/*-ai-review.yaml"
    @echo ""
    @echo "Step 2/3: Checking PMID references in markdown files..."
    @echo "=================================================================="
    uv run python src/ai_gene_review/tools/validate_pmid_references.py genes/
    @echo ""
    @echo "Step 3/3: Validating mermaid diagrams..."
    @echo "=================================================================="
    uv run python src/ai_gene_review/tools/validate_mermaid.py genes/
    @echo ""
    @echo "==================== VALIDATION COMPLETE ===================="

# Seed missing GOA annotations in a gene's review file
[positional-arguments]
seed-goa organism gene:
    uv run ai-gene-review seed-goa "genes/$1/$2/$2-ai-review.yaml"

# Seed missing GOA annotations for all genes in an organism
[positional-arguments]
seed-goa-organism organism:
    #!/usr/bin/env bash
    echo "Seeding missing GOA annotations for all $1 genes..."
    count=0
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            gene=$(basename "$(dirname "$yaml")")
            echo "Processing $gene..."
            uv run ai-gene-review seed-goa "$yaml" || echo "  Warning: Failed to seed $gene"
            count=$((count + 1))
        fi
    done
    echo "Processed $count genes in $1"

# Seed missing GOA annotations for ALL genes (use with caution)
seed-goa-all:
    #!/usr/bin/env bash
    echo "Seeding missing GOA annotations for ALL genes..."
    total=0
    for organism_dir in genes/*/; do
        if [ -d "$organism_dir" ]; then
            organism=$(basename "$organism_dir")
            echo "Processing organism: $organism"
            count=0
            for yaml in "$organism_dir"/*/*-ai-review.yaml; do
                if [ -f "$yaml" ]; then
                    gene=$(basename "$(dirname "$yaml")")
                    echo "  Processing $gene..."
                    uv run ai-gene-review seed-goa "$yaml" || echo "    Warning: Failed to seed $gene"
                    count=$((count + 1))
                fi
            done
            echo "  Processed $count genes in $organism"
            total=$((total + count))
        fi
    done
    echo "Total: Processed $total genes across all organisms"

# Validate GOA annotations for a specific gene
[positional-arguments]
validate-goa organism gene:
    uv run ai-gene-review validate-goa "genes/$1/$2/$2-ai-review.yaml"

# Validate GOA annotations for all genes in an organism
[positional-arguments]
validate-goa-organism organism:
    #!/usr/bin/env bash
    echo "Validating GOA annotations for all $1 genes..."
    failed=0
    passed=0
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            gene=$(basename "$(dirname "$yaml")")
            if uv run ai-gene-review validate-goa "$yaml" > /dev/null 2>&1; then
                echo "✓ $gene"
                passed=$((passed + 1))
            else
                echo "✗ $gene - missing GOA annotations"
                failed=$((failed + 1))
            fi
        fi
    done
    echo "Summary: $passed passed, $failed failed"
    if [ $failed -gt 0 ]; then
        echo "Run 'just seed-goa-organism $1' to add missing annotations"
    fi

# Check which genes are missing GOA annotations (dry run)
[positional-arguments]
check-missing-goa organism:
    #!/usr/bin/env bash
    echo "Checking for missing GOA annotations in $1 genes..."
    missing=0
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            gene=$(basename "$(dirname "$yaml")")
            # Use dry-run to check without modifying
            output=$(uv run ai-gene-review seed-goa "$yaml" --dry-run 2>&1)
            if echo "$output" | grep -q "Would add [1-9]"; then
                count=$(echo "$output" | grep -o "Would add [0-9]*" | grep -o "[0-9]*")
                echo "  $gene: missing $count annotations"
                missing=$((missing + 1))
            fi
        fi
    done
    if [ $missing -eq 0 ]; then
        echo "All genes have complete GOA annotations!"
    else
        echo "Total: $missing genes with missing annotations"
        echo "Run 'just seed-goa-organism $1' to fix"
    fi

# Fill record_section (CC:CAUTION, CC:FUNCTION, FT:BINDING, ...) on UniProt quotes.
# Example: just backfill-record-sections genes/human/TP53
#          just backfill-record-sections --dry-run
#          just backfill-record-sections --fix
[positional-arguments]
backfill-record-sections *args:
    uv run ai-gene-review backfill-record-sections "$@"

# Backfill isoform field on existing annotations for a specific gene
[positional-arguments]
backfill-isoforms organism gene:
    uv run ai-gene-review backfill-isoforms "genes/$1/$2/$2-ai-review.yaml"

# Backfill isoform field for all genes in an organism
[positional-arguments]
backfill-isoforms-organism organism:
    #!/usr/bin/env bash
    echo "Backfilling isoform info for all $1 genes..."
    count=0
    updated=0
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            gene=$(basename "$(dirname "$yaml")")
            result=$(uv run ai-gene-review backfill-isoforms "$yaml" 2>&1)
            if echo "$result" | grep -q "Updated [1-9]"; then
                echo "$gene: $result"
                updated=$((updated + 1))
            fi
            count=$((count + 1))
        fi
    done
    echo "Processed $count genes, updated $updated with isoform info"

# Backfill isoform field for ALL genes (use with caution)
backfill-isoforms-all:
    #!/usr/bin/env bash
    echo "Backfilling isoform info for ALL genes..."
    total=0
    updated=0
    for organism_dir in genes/*/; do
        if [ -d "$organism_dir" ]; then
            organism=$(basename "$organism_dir")
            echo "Processing organism: $organism"
            for yaml in "$organism_dir"/*/*-ai-review.yaml; do
                if [ -f "$yaml" ]; then
                    gene=$(basename "$(dirname "$yaml")")
                    result=$(uv run ai-gene-review backfill-isoforms "$yaml" 2>&1)
                    if echo "$result" | grep -q "Updated [1-9]"; then
                        echo "  $gene: $result"
                        updated=$((updated + 1))
                    fi
                    total=$((total + 1))
                fi
            done
        fi
    done
    echo "Total: Processed $total genes, updated $updated with isoform info"

# Backfill qualifier field on existing annotations for a specific gene
[positional-arguments]
backfill-qualifiers organism gene:
    uv run ai-gene-review backfill-qualifiers "genes/$1/$2/$2-ai-review.yaml"

# Backfill qualifier field for all genes in an organism
[positional-arguments]
backfill-qualifiers-organism organism:
    #!/usr/bin/env bash
    echo "Backfilling qualifier info for all $1 genes..."
    count=0
    updated=0
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            gene=$(basename "$(dirname "$yaml")")
            result=$(uv run ai-gene-review backfill-qualifiers "$yaml" 2>&1)
            if echo "$result" | grep -q "Updated [1-9]"; then
                echo "$gene: $result"
                updated=$((updated + 1))
            fi
            count=$((count + 1))
        fi
    done
    echo "Processed $count genes, updated $updated with qualifier info"

# Backfill qualifier field for ALL genes
backfill-qualifiers-all:
    #!/usr/bin/env bash
    echo "Backfilling qualifier info for ALL genes..."
    total=0
    updated=0
    for organism_dir in genes/*/; do
        if [ -d "$organism_dir" ]; then
            organism=$(basename "$organism_dir")
            echo "Processing organism: $organism"
            for yaml in "$organism_dir"/*/*-ai-review.yaml; do
                if [ -f "$yaml" ]; then
                    gene=$(basename "$(dirname "$yaml")")
                    result=$(uv run ai-gene-review backfill-qualifiers "$yaml" 2>&1)
                    if echo "$result" | grep -q "Updated [1-9]"; then
                        echo "  $gene: $result"
                        updated=$((updated + 1))
                    fi
                    total=$((total + 1))
                fi
            done
        fi
    done
    echo "Total: Processed $total genes, updated $updated with qualifier info"

# ============== Slides ==============

# Generate presentation slides for a project (Marp)
# Example: just gen-slides UNFOLDED_PROTEIN_BINDING
[positional-arguments]
gen-project-slides project:
    #!/usr/bin/env bash
    slides_dir="projects/$1/slides"
    if [ ! -d "$slides_dir" ]; then
        echo "No slides directory found: $slides_dir"
        exit 1
    fi
    for md in "$slides_dir"/*-slides.md; do
        if [ -f "$md" ]; then
            base="${md%.md}"
            echo "Building slides: $md"
            marp --no-stdin "$md" --allow-local-files -o "${base}.html"
            marp --no-stdin "$md" --allow-local-files --pdf -o "${base}.pdf"
            echo "  -> ${base}.html"
            echo "  -> ${base}.pdf"
        fi
    done

# Generate all project slides
gen-all-slides:
    #!/usr/bin/env bash
    for slides_dir in projects/*/slides; do
        if [ -d "$slides_dir" ]; then
            project=$(basename "$(dirname "$slides_dir")")
            echo "Building slides for $project..."
            just gen-project-slides "$project"
        fi
    done

# ============== Rendering ==============

# Render a single gene review YAML as HTML (custom renderer)
[positional-arguments]
render organism gene:
    uv run python -m ai_gene_review.render "genes/$1/$2/$2-ai-review.yaml"

# Render all gene reviews for an organism as HTML
[positional-arguments]
render-organism organism:
    uv run python -m ai_gene_review.render --all "genes/$1"

# Render all gene reviews as HTML
render-all:
    uv run python -m ai_gene_review.render --all genes/

# Assemble the already-rendered public site without changing the active Pages source.
# Preserve public URLs in the disposable artifact.
stage-pages:
    uv run python -m ai_gene_review.tools.stage_pages --manifest _site-manifest.json

# Build the complete disposable publication tree without Git blob limits.
build-pages: render-all render-projects render-prediction-eval render-bioreason-eval render-modules render-gocams render-hubs render-dashboard (deploy-browser "pages") (deploy-predictions-browser "pages") (deploy-propagation-browser "pages") stage-pages

# Render prediction evaluation table from *-predictions-review.yaml files
[positional-arguments]
render-prediction-eval pattern='genes/*/*/*-protnlm-predictions-review.yaml' output='pages/projects/PROTNLM_EVALUATION/protnlm-eval.html' title='ProtNLM Prediction Evaluation':
    uv run python -m ai_gene_review.render_prediction_eval "$1" -o "$2" --title "$3"

# Render the BioReason-Pro comparison prediction evaluation tables (SFT, GO-GPT) and the
# DeepECTransformer tables (blinded recapitulation copies and production E. coli reviews)
render-bioreason-eval:
    uv run python -m ai_gene_review.render_prediction_eval 'genes/*/*/*-sft-predictions.yaml' -o 'pages/projects/BIOREASON_COMPARISON/sft-eval.html' --title 'BioReason-Pro SFT Prediction Evaluation'
    uv run python -m ai_gene_review.render_prediction_eval 'genes/*/*/*-gogpt-leaf-predictions.yaml' -o 'pages/projects/BIOREASON_COMPARISON/gogpt-eval.html' --title 'BioReason-Pro GO-GPT Prediction Evaluation'
    uv run python -m ai_gene_review.render_prediction_eval 'projects/BIOREASON_COMPARISON/recapitulation-experiment/claude-expt-1/genes/ECOLI/*/*-det-predictions-review.yaml' -o 'pages/projects/BIOREASON_COMPARISON/deepectf-eval.html' --title 'DeepECTransformer Blinded Recapitulation (ESR-ECOLI-DET-Mini; 4/7 match to expert labels)'
    uv run python -m ai_gene_review.render_prediction_eval 'genes/ECOLI/*/*-det-predictions-review.yaml' -o 'pages/projects/VALIDATING_ECOLI_PREDICTIONS/deepectf-eval.html' --title 'DeepECTransformer Prediction Evaluation (E. coli)'

# Refresh the deterministic BioReason benchmark cohort, gene, quality, and metrics sidecars
refresh-bioreason-benchmark-sidecars:
    uv run python projects/BIOREASON_COMPARISON/write_benchmark_sidecars.py

# Bump the benchmark review snapshot to COMMIT (default origin/main), regenerate the
# GO-GPT three-level overlap, BioReason sidecars, CAFA-style ARGO95 scores, second-review
# agreement and ProtNLM summary from that commit,
# and print which headline numbers moved. Then update the pinned test numbers and the
# "as of DATE (commit SHA)" prose, and review the diff.
refresh-benchmark-snapshot commit="origin/main":
    #!/usr/bin/env bash
    set -euo pipefail
    sha="$(git rev-parse --verify "{{commit}}^{commit}")"
    date="$(git show -s --format=%cs "$sha")"
    policy=projects/BIOREASON_COMPARISON/benchmark-policy.yaml
    before="$(uv run python scripts/benchmark_snapshot_headlines.py)"
    uv run python - "$policy" "$sha" "$date" <<'PY'
    import re, sys
    path, sha, date = sys.argv[1:]
    text = open(path).read()
    text = re.sub(r"(?m)^review_snapshot_commit: .*$", f"review_snapshot_commit: {sha}", text, count=1)
    text = re.sub(r'(?m)^review_snapshot_date: .*$', f'review_snapshot_date: "{date}"', text, count=1)
    open(path, "w").write(text)
    PY
    uv run python scripts/gogpt_compare_levels.py
    uv run python projects/BIOREASON_COMPARISON/write_benchmark_sidecars.py
    uv run python projects/BIOREASON_COMPARISON/cafa_style_argo139.py > /dev/null
    uv run python projects/BIOREASON_COMPARISON/analyze_second_review.py > /dev/null
    echo "Review snapshot is now ${sha:0:10} (${date}). Headline changes:"
    diff <(echo "$before") <(uv run python scripts/benchmark_snapshot_headlines.py) || true

# Move the ProtNLM2 evaluation's review snapshot (independent of the BioReason one) and
# rebuild its derived reports, tables and figures. Prose numbers in projects/PROTNLM_EVALUATION.md,
# donkey40.md, TREEGRAFTER.md and the per-cohort pages are hand-maintained; update them afterwards.
refresh-protnlm-snapshot commit="origin/main":
    #!/usr/bin/env bash
    set -euo pipefail
    sha="$(git rev-parse --verify "{{commit}}^{commit}")"
    date="$(git show -s --format=%cs "$sha")"
    policy=projects/PROTNLM_EVALUATION/review-snapshot.yaml
    uv run python - "$policy" "$sha" "$date" <<'PY'
    import re, sys
    path, sha, date = sys.argv[1:]
    text = open(path).read()
    text = re.sub(r"(?m)^review_snapshot_commit: .*$", f"review_snapshot_commit: {sha}", text, count=1)
    text = re.sub(r'(?m)^review_snapshot_date: .*$', f'review_snapshot_date: "{date}"', text, count=1)
    open(path, "w").write(text)
    PY
    uv run python projects/PROTNLM_EVALUATION/build_benchmark_summary.py > /dev/null
    uv run python projects/PROTNLM_EVALUATION/cor_goa_entailment.py
    # OpenScientist reconciliation pins verbatim rationale excerpts; if it fails, re-pick
    # the excerpts in openscientist-reconciliation/override-rationale.tsv.
    uv run python projects/PROTNLM_EVALUATION/reconcile_openscientist.py > /dev/null
    # DONKEY40 is post-snapshot and read from the working tree, but its tables must track
    # the current prediction and gene reviews (offline; horse_iba.tsv is committed).
    obo="$(uv run python -c 'from ai_gene_review.bioreason_ontology import ensure_frozen_go; print(ensure_frozen_go())')"
    uv run python projects/PROTNLM_EVALUATION/donkey40/compare_donkey40.py --go-obo "$obo" > /dev/null
    uv run python projects/PROTNLM_EVALUATION/build_benchmark_funnel.py refresh-reviews
    uv run python projects/PROTNLM_EVALUATION/build_benchmark_funnel.py render
    echo "ProtNLM2 review snapshot is now ${sha:0:10} (${date})."
    echo "Update the hand-maintained numbers in PROTNLM_EVALUATION.md, donkey40.md, TREEGRAFTER.md and the per-cohort pages."

# Audit SFT prediction reviews against the current GOA/AIGR snapshot without writing
check-bioreason-sft-reviews:
    uv run python scripts/auto_review_sft_predictions.py

# Refresh SFT prediction reviews against the current GOA/AIGR snapshot
refresh-bioreason-sft-reviews:
    uv run python scripts/auto_review_sft_predictions.py --apply

# Check committed GO-GPT leaf reviews against their raw BioReason web exports
check-gogpt-web-exports:
    uv run python scripts/gogpt_predict.py --check-web-exports

# Refresh committed GO-GPT leaf reviews from their raw BioReason web exports
refresh-gogpt-web-exports:
    uv run python scripts/gogpt_predict.py --refresh-web-exports

# Render project markdown files to HTML with auto-linked gene symbols
render-projects:
    uv run ai-gene-review render-projects --all

# Render a specific project markdown to HTML
[positional-arguments]
render-project project:
    uv run ai-gene-review render-projects "projects/$1.md"

# Render module YAML files to HTML with an inline tree browser
render-modules:
    uv run ai-gene-review render-modules --all

# Render GO-CAM reviews (gocams/*/*-review.yaml) to pages/gocams/ with an index
render-gocams:
    uv run ai-gene-review render-gocams

# Render the feedback-to-resources (pages/feedback/) and rules (pages/rules/) landing pages
render-hubs:
    uv run ai-gene-review render-hubs

# Regenerate the gene review status dashboard (pages/dashboard.html)
render-dashboard:
    uv run python scripts/generate_dashboard.py

# Render a specific module YAML to HTML
[positional-arguments]
render-module module:
    uv run ai-gene-review render-modules "$1"

# Render a single rule review YAML as HTML (automatically runs analysis first if needed)
# DEPENDENCIES:
#   - Requires {rule_id}-review.yaml with populated `entries` field (run sync-rule-review-single first)
#   - Requires {rule_id}-analysis.yaml (created automatically by analyze-rule dependency)
# CREATES:
#   - {rule_id}-review.html
# Example: just render-rule ARBA00026249
[positional-arguments]
render-rule rule_id cache_dir="rules/arba": (analyze-rule rule_id "--cache-dir" cache_dir)
    #!/usr/bin/env bash
    set -euo pipefail
    rule_id="$1"
    cache_dir="$2"
    uv run python -c 'import sys; from pathlib import Path; from ai_gene_review.etl.rule_analysis import render_rule_review_html; render_rule_review_html(sys.argv[1], Path(sys.argv[2]))' "$rule_id" "$cache_dir"

# Render all rule reviews as HTML (automatically analyzes first if needed)
[positional-arguments]
render-all-rules cache_dir="rules/arba":
    #!/usr/bin/env bash
    set -euo pipefail
    cache_dir="$1"
    echo "Rendering all rule reviews in $cache_dir..."
    count=0
    for review_yaml in "$cache_dir"/*/*-review.yaml; do
        if [ -f "$review_yaml" ]; then
            rule_id=$(basename "$review_yaml" | sed 's/-review.yaml$//')
            echo "  Processing $rule_id..."
            # Use just to call render-rule which has analyze-rule as dependency
            just render-rule "$rule_id" "$cache_dir"
            count=$((count + 1))
        fi
    done
    echo "✓ Rendered $count rule reviews"

# Export rule reviews to JSON for browser
[positional-arguments]
rules-data-json cache_dir="rules/arba":
    uv run python src/ai_gene_review/tools/export_rules_json.py "$1"

# Generate HTML index of all rule reviews
[positional-arguments]
rules-index cache_dir="rules/arba":
    uv run python -m ai_gene_review.render_rules "$1"

# Render cached reviews and index without rerunning remote analysis
[positional-arguments]
render-rule-pages cache_dir="rules/arba":
    uv run python -m ai_gene_review.render_rules "$1" --render-reviews

# Deploy linkml-browser for ARBA rule reviews
[positional-arguments]
deploy-rules-browser cache_dir="rules/arba": rules-data-json
    @echo "Deploying linkml-browser for ARBA rules..."
    @rm -rf "$1/app"
    uv run linkml-browser deploy \
        "$1/rules_data.json" \
        "$1/app" \
        --title "ARBA Rule Review Browser" \
        --description "Browse and filter ARBA rule reviews with faceted search" \
        --force
    @cp app/index.html "$1/app/"
    @cp src/ai_gene_review/browser/rules_schema.js "$1/app/schema.js"
    @echo "Browser deployed to $1/app/"
    @echo "To view: open $1/app/index.html or run 'just serve-rules-browser'"

# Serve the rules browser locally
[positional-arguments]
serve-rules-browser cache_dir="rules/arba":
    @echo "Starting local server for rules browser..."
    @cd "$1/app" && python3 -m http.server 8081

# Update rules browser data without regenerating HTML
[positional-arguments]
update-rules-browser cache_dir="rules/arba": rules-data-json
    @echo "Updating rules browser data..."
    uv run linkml-browser deploy \
        "$1/rules_data.json" \
        "$1/app" \
        --title "ARBA Rule Review Browser" \
        --description "Browse and filter ARBA rule reviews with faceted search" \
        --force
    @cp app/index.html "$1/app/"
    @cp src/ai_gene_review/browser/rules_schema.js "$1/app/schema.js"
    @echo "Data updated in $1/app/"

# ============== Visualization ==============

# Visualize gene review annotations and actions as SVG
[positional-arguments]
visualize organism gene *args:
    #!/usr/bin/env bash
    set -eu
    file="genes/$1/$2/$2-ai-review.yaml"
    uv run ai-gene-review visualize "$file" "${@:3}"

# Visualize with statistics
[positional-arguments]
visualize-stats organism gene:
    uv run ai-gene-review visualize "genes/$1/$2/$2-ai-review.yaml" --stats

# Visualize all genes in an organism (creates SVGs for each)
[positional-arguments]
visualize-organism organism:
    #!/usr/bin/env bash
    for yaml in "genes/$1"/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            echo "Visualizing $(basename "$yaml")..."
            uv run ai-gene-review visualize "$yaml"
        fi
    done

# Visualize all gene reviews (creates SVGs for each)
visualize-all:
    #!/usr/bin/env bash
    for yaml in genes/*/*/*-ai-review.yaml; do
        if [ -f "$yaml" ]; then
            echo "Visualizing $(basename "$yaml")..."
            uv run ai-gene-review visualize "$yaml"
        fi
    done

# Export existing_annotations to CSV format
[positional-arguments]
export-annotations output_file="exports/exported_annotations.csv":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import TabularExporter; from pathlib import Path; exporter = TabularExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); exporter.export_to_csv(files, sys.argv[1]); print(f'Exported to {sys.argv[1]}')" "$1"

# Export existing_annotations to TSV format  
[positional-arguments]
export-annotations-tsv output_file="exports/exported_annotations.tsv":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import TabularExporter; from pathlib import Path; exporter = TabularExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); exporter.export_to_tsv(files, sys.argv[1]); print(f'Exported to {sys.argv[1]}')" "$1"

# Export reviews as a GOA change set (one row per reviewed annotation + NEW rows),
# consumed by the genesets enrichment eval (evals/aigr_changeset in monarch-initiative/genesets)
[positional-arguments]
export-goa-changeset organism="human" output_file="":
    @mkdir -p exports
    uv run python scripts/export_goa_changeset.py --organism "$1" \
        -o "${2:-exports/goa_changeset_$1.tsv}"

# Export existing_annotations to JSON format (for linkml-browser)
[positional-arguments]
export-annotations-json output_file="exports/exported_annotations.json":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import AnnotationExporter; from pathlib import Path; exporter = AnnotationExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); n = exporter.export_to_json(files, sys.argv[1]); print(f'Exported {n} annotations to {sys.argv[1]}')" "$1"

# Export existing_annotations to JSONL format (one JSON object per line)
[positional-arguments]
export-annotations-jsonl output_file="exports/exported_annotations.jsonl":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import AnnotationExporter; from pathlib import Path; exporter = AnnotationExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); n = exporter.export_to_jsonl(files, sys.argv[1]); print(f'Exported {n} annotations to {sys.argv[1]}')" "$1"

# Export existing_annotations to DuckDB database (queryable SQL, with redundancy analysis)
[positional-arguments]
export-annotations-duckdb output_file="exports/annotations.duckdb":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import AnnotationExporter; from pathlib import Path; exporter = AnnotationExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); n = exporter.export_to_duckdb(files, sys.argv[1], include_redundancy=True); print(f'Exported {n} annotations to {sys.argv[1]}')" "$1"

# Export existing_annotations to DuckDB (fast mode, no redundancy analysis)
[positional-arguments]
export-annotations-duckdb-fast output_file="exports/annotations.duckdb":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import AnnotationExporter; from pathlib import Path; exporter = AnnotationExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); n = exporter.export_to_duckdb(files, sys.argv[1], include_redundancy=False); print(f'Exported {n} annotations to {sys.argv[1]}')" "$1"

# Export existing_annotations to data.js for browser app
[positional-arguments]
export-annotations-datajs output_file="app/data.js":
    @mkdir -p app
    uv run python -c "import sys; from ai_gene_review.export import AnnotationExporter; from pathlib import Path; exporter = AnnotationExporter(); files = list(Path('genes').glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files'); n = exporter.export_to_datajs(files, sys.argv[1]); print(f'Exported {n} annotations to {sys.argv[1]}')" "$1"

# Query the annotations DuckDB database
# Example: just query-annotations "SELECT taxon_label, COUNT(*) FROM annotations GROUP BY taxon_label"
query-annotations query:
    @if [ ! -f exports/annotations.duckdb ]; then just export-annotations-duckdb; fi
    uv run python -c "import duckdb; conn = duckdb.connect('exports/annotations.duckdb'); print(conn.execute('{{query}}').fetchdf().to_string())"

# Show SPKW annotations that are redundant with more specific experimental evidence
spkw-redundant-with-experimental:
    @if [ ! -f exports/annotations.duckdb ]; then just export-annotations-duckdb; fi
    uv run python scripts/query_redundancy.py spkw-redundant

# Show regulatory conflation patterns (SPKW says "X", experimental says "regulates X")
spkw-regulatory-conflation:
    @if [ ! -f exports/annotations.duckdb ]; then just export-annotations-duckdb; fi
    uv run python scripts/query_redundancy.py spkw-regulatory

# Run full SPKW redundancy analysis
spkw-analysis:
    @if [ ! -f exports/annotations.duckdb ]; then just export-annotations-duckdb; fi
    uv run python scripts/query_redundancy.py all

# Report what is lost if an evidence code is subtracted (default: IBA), closure-aware.
# Shows uniquely-lost endorsed annotations and orphaned core_functions terms.
# Example: just subtraction-report-evidence ISS genes/human
[positional-arguments]
subtraction-report-evidence evidence="IBA" paths="genes":
    uv run ai-gene-review subtraction-report "$2" -e "$1"

# Write the IBA subtraction report as two TSVs under reports/.
[positional-arguments]
subtraction-report-iba-tsv output="reports/iba-subtraction":
    @mkdir -p reports
    uv run ai-gene-review subtraction-report genes -e IBA -r GO_REF:0000033 --format tsv -o "$1"

# Inverse: what core biology would be LOST if IBA were the only evidence (IBA too conservative).
# LOST core_functions terms are grounded only by non-IBA (often experimental) evidence.
# --exclude-branch GO:0005488 drops low-information 'binding' molecular functions.
[positional-arguments]
subtraction-report-iba-only-tsv paths="genes" output="reports/iba-only":
    @mkdir -p reports
    uv run ai-gene-review subtraction-report "$1" --keep-only -e IBA -r GO_REF:0000033 --exclude-branch GO:0005488 --format tsv -o "$2"

# Ranked report of human genes whose curated core molecular functions (non-binding)
# IBA alone would miss; enriches with evidence codes. Writes reports/iba-too-conservative-core-mf.md
subtraction-report-iba-conservative-core-mf:
    uv run python projects/IBA_REVIEW/iba_too_conservative_core_mf.py

# Generate statistics HTML report from annotation data
[positional-arguments]
stats output_file="docs/stats_report.html":
    @echo "📊 Generating statistics report..."
    @just export-annotations-tsv
    @echo "📈 Running statistical analysis notebook..."
    uv run jupyter nbconvert --to html --execute --ExecutePreprocessor.timeout=600 \
        docs/stats.ipynb --output "$(basename "$1")" \
        --output-dir "$(dirname "$1")"
    @echo "✅ Statistics report generated: $1"
    @echo "📂 Open with: open $1"

# Generate and open statistics report
stats-open: stats
    @open docs/stats_report.html

# Build all artifacts: statistics report AND browser
build: stats render-all deploy-browser
    @echo ""
    @echo "═══════════════════════════════════════════════════════════"
    @echo "✅ Build complete!"
    @echo "═══════════════════════════════════════════════════════════"
    @echo ""
    @echo "📊 Statistics Report:"
    @echo "   → docs/stats_report.html"
    @echo ""
    @echo "🌐 Gene Browser:"
    @echo "   → app/index.html"
    @echo ""
    @echo "To serve browser locally: just serve-browser"
    @echo "To view statistics: open docs/stats_report.html"

# Export annotations for a specific organism
[positional-arguments]
export-organism-annotations organism output_file="exports/exported_annotations.csv":
    @mkdir -p exports
    uv run python -c "import sys; from ai_gene_review.export import TabularExporter; from pathlib import Path; exporter = TabularExporter(); files = list((Path('genes') / sys.argv[2]).glob('**/*-ai-review.yaml')); print(f'Found {len(files)} files for {sys.argv[2]}'); exporter.export_to_csv(files, sys.argv[1]); print(f'Exported to {sys.argv[1]}')" "$2" "$1"


# Batch fetch genes from a file (basic fetch only)
[positional-arguments]
batch-fetch input_file output_dir=".":
    uv run ai-gene-review batch-fetch "$1" --output-dir "$2"

# Batch gene pipeline: fetch genes and run deep research
# Providers: openai, perplexity, perplexity-lite, falcon
# Examples:
#   just batch-pipeline genes.txt --providers perplexity
#   just batch-pipeline genes.txt --providers openai perplexity --force
#   just batch-pipeline genes.txt --skip-fetch --providers perplexity
[positional-arguments]
batch-pipeline input_file *args:
    uv run python scripts/batch_gene_pipeline.py "$@"

# Example: Fetch common human genes
fetch-examples:
    uv run ai-gene-review fetch-gene human TP53
    uv run ai-gene-review fetch-gene human BRCA1
    uv run ai-gene-review fetch-gene human EGFR
    uv run ai-gene-review fetch-gene human CFAP300

# Example: Fetch common human ncRNA genes
fetch-ncrna-examples:
    uv run ai-gene-review fetch-ncrna human SNORD3A    # snoRNA
    uv run ai-gene-review fetch-ncrna human XIST       # lncRNA
    uv run ai-gene-review fetch-ncrna human H19        # lncRNA
    uv run ai-gene-review fetch-ncrna human MIR21      # miRNA

# Build static site from gene markdown files
build-site:
    uv run build-site

# Build and serve the site
build-and-serve: build-site
    uv run mkdocs serve

# Generate project artifacts from LinkML schema
gen-project:
    uv run gen-project src/ai_gene_review/schema/gene_review.yaml -d assets

pydantic:
    uv run gen-pydantic src/ai_gene_review/schema/gene_review.yaml > src/ai_gene_review/datamodel/gene_review_model.py.tmp && mv src/ai_gene_review/datamodel/gene_review_model.py.tmp src/ai_gene_review/datamodel/gene_review_model.py

gen-all: gen-project pydantic

# Deploy linkml-browser app for viewing exported annotations
[positional-arguments]
deploy-browser target=env_var_or_default("BROWSER_TARGET", "git"): export-annotations-json
    #!/usr/bin/env bash
    set -euo pipefail
    echo "Deploying linkml-browser to app/ directory..."
    tmp_dir="$(mktemp -d)"
    trap 'rm -rf "$tmp_dir"' EXIT
    uv run linkml-browser deploy \
        exports/exported_annotations.json \
        "$tmp_dir" \
        --schema src/ai_gene_review/schema/display_schema.json \
        --title "Gene Annotation Review Browser" \
        --description "Browse and filter gene annotation reviews" \
        --force
    uv run python src/ai_gene_review/tools/minify_linkml_browser_data.py "$tmp_dir/data.js" --target "$1"
    mkdir -p app
    cp "$tmp_dir/data.js" app/data.js
    cp "$tmp_dir/schema.js" app/schema.js
    cp src/ai_gene_review/browser/index.html app/
    echo "Browser deployed to app/ directory"
    echo "To view: open app/index.html or run 'just serve-browser'"

# Build the shared prediction-set and claim browser, including narrative reviews.
[positional-arguments]
deploy-predictions-browser target=env_var_or_default("BROWSER_TARGET", "git"):
    uv run python -m ai_gene_review.tools.build_prediction_browser --target "$1"

# Refresh the donor cache for the homology-propagation browser (network:
# UniProt donor identities, QuickGO donor annotations, GO is_a/part_of closure).
[positional-arguments]
refresh-propagation-sources *ARGS:
    uv run python -m ai_gene_review.tools.refresh_propagation_sources "$@"

# Build the homology-propagation browser (app/propagation/) from cached files.
[positional-arguments]
deploy-propagation-browser target=env_var_or_default("BROWSER_TARGET", "git"):
    uv run python -m ai_gene_review.tools.build_propagation_browser --target "$1"

# Regenerate projects/HOMOLOGY_PROPAGATION/propagation-stats.md.
propagation-stats:
    uv run python -m ai_gene_review.tools.propagation_stats

# Serve the linkml-browser app locally  
serve-browser:
    @echo "Starting local server for linkml-browser..."
    @cd app && python3 -m http.server 8080

# Update browser data without regenerating HTML
[positional-arguments]
update-browser-data target=env_var_or_default("BROWSER_TARGET", "git"): export-annotations-json
    #!/usr/bin/env bash
    set -euo pipefail
    echo "Updating browser data..."
    tmp_dir="$(mktemp -d)"
    trap 'rm -rf "$tmp_dir"' EXIT
    uv run linkml-browser deploy \
        exports/exported_annotations.json \
        "$tmp_dir" \
        --schema src/ai_gene_review/schema/display_schema.json \
        --title "Gene Annotation Review Browser" \
        --description "Browse and filter gene annotation reviews" \
        --force
    uv run python src/ai_gene_review/tools/minify_linkml_browser_data.py "$tmp_dir/data.js" --target "$1"
    mkdir -p app
    cp "$tmp_dir/data.js" app/data.js
    cp "$tmp_dir/schema.js" app/schema.js
    cp src/ai_gene_review/browser/index.html app/
    echo "Data updated in app/"

# ============== Markdown and Documentation Tools ==============

# Validate mermaid diagrams in a markdown file or directory
[positional-arguments]
validate-mermaid path="genes/":
    @echo "Validating mermaid diagrams in $1..."
    uv run python src/ai_gene_review/tools/validate_mermaid_mmdc.py "$1"

# Convert markdown file with mermaid to HTML
[positional-arguments]
convert-to-html md_file:
    @echo "Converting $1 to HTML..."
    uv run python src/ai_gene_review/tools/markdown_to_html.py "$1"

# Convert gene pathway markdown to HTML
[positional-arguments]
gene-pathway-html organism gene:
    @echo "Converting $1/$2 pathway to HTML..."
    uv run python src/ai_gene_review/tools/markdown_to_html.py \
        "genes/$1/$2/$2-pathway.md" \
        "genes/$1/$2/$2-pathway.html"

# Validate all mermaid diagrams in gene files
validate-all-mermaid:
    @echo "Validating all mermaid diagrams in gene files..."
    uv run python src/ai_gene_review/tools/validate_mermaid.py genes/

# Validate PMID references in markdown against review YAML
[positional-arguments]
validate-pmids path:
    @echo "Validating PMID references in $1..."
    uv run python src/ai_gene_review/tools/validate_pmid_references.py "$1"

# Validate all PMID references in gene markdown files
validate-all-pmids:
    @echo "Validating all PMID references in gene files..."
    uv run python src/ai_gene_review/tools/validate_pmid_references.py genes/

# Validate PMIDs for a specific gene
[positional-arguments]
validate-gene-pmids organism gene:
    @echo "Validating PMID references for $1/$2..."
    uv run python src/ai_gene_review/tools/validate_pmid_references.py "genes/$1/$2/"

# ============== Misannotation Analysis ==============
# For misannotation analysis, use: cd analysis/misannotation && just help

# Convert all pathway markdown files to HTML
convert-all-pathways:
    #!/usr/bin/env bash
    count=0
    while IFS= read -r -d '' pathway; do
        echo "Converting $pathway..."
        uv run python src/ai_gene_review/tools/markdown_to_html.py "$pathway"
        count=$((count + 1))
    done < <(find genes -name "*-pathway.md" -type f -print0)
    echo "All $count pathway files converted!"

# Find genes that lack deep research files (GENE-deep-research-PROVIDER.md pattern)
find-genes-missing-research:
    #!/usr/bin/env bash
    echo "Finding gene directories missing deep research files..."
    missing_count=0
    total_count=0
    for gene_dir in genes/*/*/; do
        if [ -d "$gene_dir" ]; then
            gene=$(basename "$gene_dir")
            org=$(basename "$(dirname "$gene_dir")")
            total_count=$((total_count + 1))

            # Check for pattern: GENE-deep-research-PROVIDER.md (includes legacy patterns)
            if ! ls "$gene_dir"*-*research*.md >/dev/null 2>&1; then
                echo "$org/$gene"
                missing_count=$((missing_count + 1))
            fi
        fi
    done
    echo ""
    echo "Summary: $missing_count of $total_count genes lack deep research files"

# Generate per-organism quality dashboard for gene reviews
# Shows annotation counts, action distribution, coverage gaps
# Examples:
#   just quality-report                          # all organisms, terminal output
#   just quality-report human                    # single organism
#   just quality-report "" --tsv reports/quality.tsv  # all organisms with TSV output
[positional-arguments]
quality-report organism="" *args:
    #!/usr/bin/env bash
    organism="$1"
    shift
    if [[ -n "$organism" ]]; then
        set -- "$@" --organism "$organism"
    fi
    uv run python scripts/quality_report.py "$@"

# Show deep research coverage status per gene
# Displays provider, citation, latest report, and missing-provider metadata as TSV
# Examples:
#   just deep-research-status                      # all organisms
#   just deep-research-status human                # single organism
#   just deep-research-status human --provider openscientist
#   just deep-research-status "" --missing-provider openscientist --no-summary
[positional-arguments]
deep-research-status organism="" *args:
    #!/usr/bin/env bash
    organism="$1"
    shift
    if [[ -n "$organism" ]]; then
        set -- "$@" --organism "$organism"
    fi
    uv run python scripts/deep_research_coverage.py status "$@"

# Show genes missing a deep research provider
# Example: just deep-research-missing openscientist --organism human --no-summary
[positional-arguments]
deep-research-missing provider *args:
    uv run python scripts/deep_research_coverage.py status --missing-provider "$@"

# Plan or execute provider backfill for genes missing deep research
# Dry-run is the default. Add --execute to run the generated just commands.
# Examples:
#   just deep-research-backfill openscientist --max-genes 10
#   just deep-research-backfill openscientist --organism human --execute -- --fallback perplexity-lite
[positional-arguments]
deep-research-backfill provider *args:
    uv run python scripts/deep_research_coverage.py backfill "$@"

# ============== Publications Cache Management ==============

# Warm the publications cache via the linkml-reference-validator full-text
# provider chain (PMC, Europe PMC preprints, Unpaywall, OpenAlex). Covers
# DOI-only records without a PMC ID; every cleanly concluded attempt is durably
# tagged full_text_attempted so bounded runs drain the backlog incrementally
# (dismech-style warm-reference-cache).
# Example: just warm-publications 200
warm-publications limit="100":
    uv run ai-gene-review warm-publications --limit {{limit}}

# Non-network preview of what a warm sweep would attempt
warm-publications-preview limit="20":
    uv run ai-gene-review warm-publications --dry-run --limit {{limit}}

# Refresh publications cache for PMC articles with missing full text (small batch)
refresh-publications count="50":
    @echo "Refreshing publications cache ({{count}} articles)..."
    uv run ai-gene-review refresh-publications --count {{count}} --delay 1.0

# Refresh all publications cache for PMC articles with missing full text
refresh-publications-all:
    @echo "Refreshing ALL publications with missing full text..."
    @echo "This may take several hours. Use Ctrl+C to cancel."
    @sleep 3
    uv run ai-gene-review refresh-publications --delay 0.8

# Check status of publications cache (how many need refresh)
check-publications-cache:
    @echo "Checking publications cache status..."
    uv run ai-gene-review refresh-publications --summary

# Show sample of publications that need refresh
show-refresh-candidates count="10":
    @echo "Sample of publications needing full text refresh:"
    uv run ai-gene-review refresh-publications --show-candidates {{count}}

# Force refresh ALL publications with updated metadata (use with caution)
refresh-publications-force-all count="20000":
    @echo "Force refreshing ALL publications with updated metadata..."
    @echo "This will refresh {{count}} publications (or all if less exist)"
    @echo "Estimated time: ~12 minutes per 700 publications"
    @echo "Press Ctrl+C to cancel, starting in 3 seconds..."
    @sleep 3
    uv run ai-gene-review refresh-publications --force-all --count {{count}} --delay 1.0

# Force refresh a smaller batch of ALL publications for testing
refresh-publications-force-test count="10":
    @echo "Force refreshing {{count}} publications for testing..."
    uv run ai-gene-review refresh-publications --force-all --count {{count}} --delay 1.0

# Convert DOI-keyed publication files to PMID-keyed format
[positional-arguments]
convert-doi-publications *args:
    @echo "Converting DOI-keyed publication files to PMID format..."
    uv run ai-gene-review convert-doi-publications "$@"

# Preview DOI-keyed files that would be converted (dry run)
convert-doi-publications-preview:
    @echo "DOI-keyed files that would be converted:"
    uv run ai-gene-review convert-doi-publications --dry-run

# Refresh publication stubs for genes under active review (IN_PROGRESS or DRAFT)
[positional-arguments]
refresh-publications-active *args:
    @echo "Refreshing publications for active gene reviews..."
    uv run ai-gene-review refresh-publications-active "$@"

# Preview what refresh-publications-active would do
refresh-publications-active-preview:
    @echo "Active review publications (dry run):"
    uv run ai-gene-review refresh-publications-active --dry-run

# ============== InterPro Family Data Management ==============

# Fetch PANTHER family metadata via InterPro API and store in interpro/panther/PTHRnnnn/ directory
# By default includes reviewed protein entries as CSV file
[positional-arguments]
fetch-panther-family family_id *args:
    #!/usr/bin/env bash
    set -eu
    echo "Fetching PANTHER family metadata for $1 via InterPro API..."
    uv run python src/ai_gene_review/tools/fetch_interpro_family_simple.py panther "$1" --include-proteins "${@:2}"

# Fetch PANTHER family metadata only (no protein entries CSV)
[positional-arguments]
fetch-panther-family-metadata-only family_id *args:
    #!/usr/bin/env bash
    set -eu
    echo "Fetching PANTHER family metadata only for $1 via InterPro API..."
    uv run python src/ai_gene_review/tools/fetch_interpro_family_simple.py panther "$1" "${@:2}"

# Fetch any InterPro family metadata (panther, pfam, etc.) and store in interpro/database/family_id/ directory
# By default only includes metadata (no protein entries) - use --include-proteins to add entries CSV
[positional-arguments]
fetch-interpro-family database family_id *args:
    #!/usr/bin/env bash
    set -eu
    echo "Fetching $1 family metadata for $2 via InterPro API..."
    uv run python src/ai_gene_review/tools/fetch_interpro_family_simple.py "$1" "$2" "${@:3}"

# Fetch InterPro family with protein entries CSV
[positional-arguments]
fetch-interpro-family-with-proteins database family_id *args:
    #!/usr/bin/env bash
    set -eu
    echo "Fetching $1 family metadata and proteins for $2 via InterPro API..."
    uv run python src/ai_gene_review/tools/fetch_interpro_family_simple.py "$1" "$2" --include-proteins "${@:3}"

# Fetch PANTHER family data for a specific gene (looks up family from gene)
[positional-arguments]
fetch-gene-panther-family organism gene:
    @echo "Fetching PANTHER family data for $1/$2..."
    uv run python src/ai_gene_review/tools/fetch_gene_panther_family.py "$1" "$2"

# Deep research for PANTHER/InterPro families using Perplexity
# Examples:
#   just family-deep-research-perplexity PTHR10314
#   just family-deep-research-perplexity PTHR10314 --extra-args --param "model=sonar-pro"
[positional-arguments]
family-deep-research-perplexity family_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/family_deep_research_wrapper.py "$1" perplexity "${@:2}"

# Deep research for families using Perplexity-lite (faster, cheaper)
# Example: just family-deep-research-perplexity-lite PTHR10314
[positional-arguments]
family-deep-research-perplexity-lite family_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/family_deep_research_wrapper.py "$1" perplexity-lite "${@:2}"

# Deep research for families using OpenAI
# Example: just family-deep-research-openai PTHR10314
[positional-arguments]
family-deep-research-openai family_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/family_deep_research_wrapper.py "$1" openai "${@:2}"

# Deep research for families using Falcon
# Example: just family-deep-research-falcon PTHR10314
[positional-arguments]
family-deep-research-falcon family_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/family_deep_research_wrapper.py "$1" falcon "${@:2}"

# Deep research for families using Cyberian
# Example: just family-deep-research-cyberian PTHR10314
[positional-arguments]
family-deep-research-cyberian family_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/family_deep_research_wrapper.py "$1" cyberian "${@:2}"

# Fetch PANTHER family MSA (Multiple Sequence Alignment)
# Downloads from PANTHER API and converts to aligned FASTA format
# Example: just family-msa PTHR10314
[positional-arguments]
family-msa family_id:
    python3 scripts/fetch_family_msa.py "$1"

# ============== iModulonDB Integration ==============

# Examples:
#   just compare-imodulondb PSEPK BenR
#   just compare-imodulondb p_putida PP_3159
#   just compare-imodulondb ECOLI yrhB --offline --top-activities 5 --output-dir /tmp/aigr-imodulondb
# Summarize published iModulon evidence with matched gene-review context
[positional-arguments]
compare-imodulondb organism gene *args:
    #!/usr/bin/env bash
    set -eu
    echo "Comparing $1/$2 with iModulonDB..."
    uv run python scripts/compare_with_imodulondb_v2.py "$1" "$2" "${@:3}"

# Set IMODULONDB_CACHE_DIR to share the cache across checkouts. Example: just fetch-imodulondb ECOLI
# Download and checksum every pinned source file for one dataset, so later runs can use --offline
[positional-arguments]
fetch-imodulondb organism:
    uv run python -m ai_gene_review.imodulondb "$1" --fetch

# Check curated iModulon assay records against their LinkML schema (the importer also checks module IDs/names)
validate-imodulon-assays:
    for f in src/ai_gene_review/data/imodulon_assays/*.yaml; do uv run linkml-validate -s src/ai_gene_review/schema/imodulon_assay.yaml -C ModuleAssayCollection "$f" || exit 1; done

# List available organisms in iModulonDB
list-imodulondb-organisms:
    @echo "Available iModulonDB organisms:"
    @uv run python -c "import yaml; data = yaml.safe_load(open('src/ai_gene_review/data/imodulondb_organisms.yaml')); print('\n'.join(f'  - {m[\"taxon_label\"]} ({m[\"imodulondb_code\"]})' for m in data['mappings'] if m['available']))"

# Clean iModulonDB cache
clean-imodulondb-cache:
    @echo "Cleaning iModulonDB cache..."
    rm -rf "${IMODULONDB_CACHE_DIR:-.cache/imodulondb}"
    @echo "✓ Cache cleaned"

# ============== UniProt Rules (ARBA, UniRule) ==============

# Initialize a new rule review YAML file with proper structure and TODO stubs
# IMPORTANT: Will FAIL if review YAML already exists (prevents accidental overwrites)
#            To refresh, manually delete the review YAML first
# This creates:
#   - {cache_dir}/{rule_id}/{rule_id}-review.yaml with all required fields (WILL NOT OVERWRITE)
#   - {cache_dir}/{rule_id}/{rule_id}.enriched.json (if missing)
# For ARBA rules, then run these commands in order:
#   1. just analyze-rule {rule_id}      # Generate analysis files
#   2. just sync-rule-review-single {rule_id}  # Populate entries field
#   3. just rules-deep-research-perplexity {rule_id}  # Research literature
#   4. Edit the review YAML to fill in TODO placeholders
#   5. just render-rule {rule_id}       # Generate HTML
# For UniRule, continue with deep research and manual editing only;
# post-enrichment analysis-dependent workflows currently support ARBA IDs only.
# Examples:
#   just init-rule-review ARBA00026249
#   just init-rule-review UR000000070 --cache-dir rules/unirule
# If you get "Review file already exists" error:
#   rm rules/arba/ARBA00026249/ARBA00026249-review.yaml  # Then re-run init-rule-review
[positional-arguments]
init-rule-review rule_id *args:
    #!/usr/bin/env bash
    set -euo pipefail
    rule_id="$1"
    shift
    uv run ai-gene-review init-rule-review "$rule_id" "$@"

# Sync ARBA rules with GO annotations from UniProt (stores in rules/arba/)
# By default only syncs rules that have GO term annotations
# Examples:
#   just arba-sync                     # Sync GO-annotated rules only (default)
#   just arba-sync --all               # Sync ALL rules (~80k)
#   just arba-sync --limit 10          # Test with small batch
[positional-arguments]
arba-sync *args:
    uv run ai-gene-review arba-sync "$@"

# Check whether ARBA rules fire on a protein (current UniProt data, rules fetched fresh)
# Example: just arba-check Q88KS6 ARBA00086692 ARBA00028620
[positional-arguments]
arba-check accession *rule_ids:
    uv run ai-gene-review arba-check "$@"

# Check each ARBA row (GO_REF:0000117) of a gene's GOA file against the rule it cites.
# Rows whose rule was edited after the GOA load are RULE_EDITED_SINCE_LOAD, not MISMATCH.
# Example: just arba-check-gene PSEPK PP_2213
[positional-arguments]
arba-check-gene organism gene *args:
    #!/usr/bin/env bash
    set -eu
    file="genes/$1/$2/$2-goa.tsv"
    uv run ai-gene-review arba-check-goa "$file" "${@:3}"

# Sync UniRules with GO annotations from UniProt (stores in rules/unirule/)
# By default only syncs rules that have GO term annotations
# Examples:
#   just unirule-sync                  # Sync GO-annotated rules only (default)
#   just unirule-sync --all            # Sync ALL rules (~9.5k)
#   just unirule-sync --limit 10       # Test with small batch
[positional-arguments]
unirule-sync *args:
    uv run ai-gene-review unirule-sync "$@"

# Sync all UniProt rules (ARBA + UniRule) with GO annotations
rules-sync:
    @echo "Syncing ARBA rules..."
    uv run ai-gene-review arba-sync
    @echo ""
    @echo "Syncing UniRules..."
    uv run ai-gene-review unirule-sync
    @echo ""
    @echo "✓ All rules synced"

# Enrich cached rules with labels (GO, InterPro, FunFam, taxa)
[positional-arguments]
rules-enrich *args:
    uv run ai-gene-review rules-enrich "$@"

# Export rules to CSV (one row per condition set)
[positional-arguments]
rules-export *args:
    uv run ai-gene-review rules-export "$@"

# Validate rule review YAML files
# Examples:
#   just rules-validate rules/arba/ARBA00026249/ARBA00026249-review.yaml
#   just rules-validate --all
#   just rules-validate --all -v
[positional-arguments]
rules-validate *args:
    uv run ai-gene-review rules-validate "$@"

# Check every module against one organism's whole proteome. DIR holds config.yaml (ProteomeConfig,
# schema/proteome_check.yaml); results.yaml, module-table.md, curation-leads.yaml and
# absence_check.yaml are written beside it. Downloads go to .cache/proteome_check/ once.
# Examples:
#   just proteome-check projects/PATHWAY_SATISFIABILITY/arath_proteome
#   just proteome-check projects/PATHWAY_SATISFIABILITY/poptr_proteome --no-search
[positional-arguments]
proteome-check dir *args:
    uv run python -m ai_gene_review.proteome_check evaluate "$@"

# Compare two organisms' proteome checks; writes comparison.yaml in the second folder.
[positional-arguments]
proteome-compare first second:
    uv run python -m ai_gene_review.proteome_check compare "$1" "$2"

# Validate the hand-written inputs of every proteome check.
validate-proteome-checks:
    #!/usr/bin/env bash
    set -euo pipefail
    schema=src/ai_gene_review/schema/proteome_check.yaml
    for dir in projects/PATHWAY_SATISFIABILITY/*_proteome; do
        uv run linkml-validate -s "$schema" -C ProteomeConfig "$dir/config.yaml"
        [ ! -f "$dir/scope.yaml" ] || uv run linkml-validate -s "$schema" -C ScopeFile "$dir/scope.yaml"
        [ ! -f "$dir/adjudications.yaml" ] || uv run linkml-validate -s "$schema" -C AdjudicationFile "$dir/adjudications.yaml"
    done

# Validate curated rules (rules/curated/CR-*.yaml): schema, then semantic checks
# (anchored condition sets, exclusion-only module conditions, known modules).
validate-curated-rules:
    for f in rules/curated/CR-*.yaml; do uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C CuratedRule "$f" || exit 1; done
    uv run python -m ai_gene_review.curated_rules check rules/curated/CR-*.yaml

# Report UniProtKB match counts for curated rules (network). Example:
#   just count-curated-rules rules/curated/CR-0004.yaml
[positional-arguments]
count-curated-rules *files:
    #!/usr/bin/env bash
    set -eu
    # Expand the default glob here. A just positional default passes a literal asterisk.
    if (( $# == 0 )); then set -- rules/curated/CR-*.yaml; fi
    uv run python -m ai_gene_review.curated_rules check "$@" --count

# Evaluate a module-context detector on UniProt proteomes (cached; network for new ones).
# Example: just evaluate-module-context rules/curated/context/ubiquitin_transfer_relay.yaml UP000008243 --rule rules/curated/CR-0003.yaml
[positional-arguments]
evaluate-module-context detector *args:
    uv run python -m ai_gene_review.context_oracle "$@"

# Sync a single rule review YAML file with analysis data (automatically analyzes first if needed)
# This populates the `entries` field in the review YAML with pairwise overlap data
# DEPENDENCIES:
#   - Requires {rule_id}-review.yaml to exist (create with init-rule-review first)
#   - Requires {rule_id}-analysis.yaml (created automatically by analyze-rule dependency)
# Example: just sync-rule-review-single ARBA00027128
[positional-arguments]
sync-rule-review-single rule_id cache_dir="rules/arba": (analyze-rule rule_id "--cache-dir" cache_dir)
    #!/usr/bin/env bash
    set -euo pipefail
    rule_id="$1"
    cache_dir="$2"
    uv run ai-gene-review rules-sync "$cache_dir/$rule_id/$rule_id-review.yaml"

# Sync rule review YAML files with analysis data (pairwise_overlap sections)
# Examples:
#   just sync-rule-review rules/arba/ARBA00026249/ARBA00026249-review.yaml
#   just sync-rule-review --all --rule-type arba
#   just sync-rule-review --all --dry-run
# NOTE: For single files with auto-analysis, use sync-rule-review-single instead
[positional-arguments]
sync-rule-review *args:
    uv run ai-gene-review rules-sync "$@"

# Deep research for rules using Perplexity
# Example: just rules-deep-research-perplexity ARBA00026249
[positional-arguments]
rules-deep-research-perplexity rule_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/rules_deep_research_wrapper.py "$1" perplexity "${@:2}"

# Deep research for rules using Perplexity-lite (faster, cheaper)
# Example: just rules-deep-research-perplexity-lite UR000000070
[positional-arguments]
rules-deep-research-perplexity-lite rule_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/rules_deep_research_wrapper.py "$1" perplexity-lite "${@:2}"

# Deep research for rules using OpenAI
# Example: just rules-deep-research-openai ARBA00026249
[positional-arguments]
rules-deep-research-openai rule_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/rules_deep_research_wrapper.py "$1" openai "${@:2}"

# Deep research for rules using Falcon
# Example: just rules-deep-research-falcon ARBA00026249
[positional-arguments]
rules-deep-research-falcon rule_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/rules_deep_research_wrapper.py "$1" falcon "${@:2}"

# Deep research for rules using Cyberian
# Example: just rules-deep-research-cyberian ARBA00026249
[positional-arguments]
rules-deep-research-cyberian rule_id *args:
    #!/usr/bin/env bash
    set -eu
    uv run python scripts/rules_deep_research_wrapper.py "$1" cyberian "${@:2}"

# Sync InterPro2GO mappings from GO Consortium
# Downloads official InterPro2GO mapping file and caches it
[positional-arguments]
sync-ipr2go cache_dir="rules/arba":
    @echo "Syncing InterPro2GO mappings to $1..."
    uv run python -c "import sys; from ai_gene_review.etl.rule_analysis import fetch_interpro2go_mappings; from pathlib import Path; mappings = fetch_interpro2go_mappings(Path(sys.argv[1])); print(f'✓ Cached {len(mappings)} InterPro → GO mappings')" "$1"

[positional-arguments]
_validate-arba-analysis-id rule_id:
    #!/usr/bin/env bash
    set -euo pipefail
    rule_id="$1"
    if [[ ! "$rule_id" =~ ^ARBA[0-9]{8}$ ]]; then
        printf "error: unsupported rule ID '%s'; post-enrichment analysis currently supports ARBA######## IDs only\n" "$rule_id" >&2
        exit 2
    fi

# Analyze an ARBA rule for InterPro overlap and ipr2go redundancy
# Outputs YAML, JSON, and text formats
# DEPENDENCIES:
#   - Requires {rule_id}.enriched.json (created by init-rule-review or fetched from UniProt)
# CREATES:
#   - {rule_id}-analysis.yaml (required for sync-rule-review-single)
#   - {rule_id}-analysis.json
#   - {rule_id}-analysis.txt
#   - {rule_id}-heatmap.png
# Example: just analyze-rule ARBA00026249
# Example: just analyze-rule ARBA00026249 --cache-dir rules/arba
# NOTE: Skips analysis if enriched.json AND analysis.yaml already exist (lazy evaluation)
[positional-arguments]
analyze-rule rule_id *args: (_validate-arba-analysis-id rule_id)
    #!/usr/bin/env bash
    set -euo pipefail  # Fail fast on errors, undefined variables, and pipe failures

    rule_id="$1"
    shift

    cache_dir="rules/arba"
    force=false

    while [[ $# -gt 0 ]]; do
        case "$1" in
            --cache-dir)
                if [[ $# -lt 2 ]]; then
                    printf "error: --cache-dir requires a path\n" >&2
                    exit 2
                fi
                if [[ -z "$2" || "$2" == --* ]]; then
                    printf "error: --cache-dir requires a path\n" >&2
                    exit 2
                fi
                cache_dir="$2"
                shift 2
                ;;
            --force)
                force=true
                shift
                ;;
            *)
                printf "error: unsupported analyze-rule argument '%s'\n" "$1" >&2
                exit 2
                ;;
        esac
    done

    rule_dir="$cache_dir/$rule_id"

    mkdir -p "$rule_dir"

    # Check if analysis files already exist (lazy evaluation)
    enriched_file="$rule_dir/$rule_id.enriched.json"
    analysis_yaml="$rule_dir/$rule_id-analysis.yaml"

    if [[ "$force" == false && -f "$enriched_file" && -f "$analysis_yaml" ]]; then
        echo "✓ Analysis files already exist for $rule_id, skipping expensive rebuild"
        echo "  - $enriched_file"
        echo "  - $analysis_yaml"
        echo "  Use --force to rebuild (add to args)"
        exit 0
    fi

    echo "Analyzing $rule_id..."

    # Run analysis once and save all formats (efficient)
    uv run python examples/rule_analysis_demo.py "$rule_id" \
        --cache-dir "$cache_dir" \
        --output-dir "$rule_dir" \
        --no-report

    echo ""
    echo "✓ Analysis complete. Files created:"
    echo "  - $rule_dir/$rule_id-analysis.yaml"
    echo "  - $rule_dir/$rule_id-analysis.json"
    echo "  - $rule_dir/$rule_id-analysis.txt"
    echo "  - $rule_dir/$rule_id-heatmap.png"
    echo ""
    echo "Text report:"
    echo "----------------------------------------"
    cat "$rule_dir/$rule_id-analysis.txt"

# ============== AI4CUI Dashboard ==============

# Launch the AI4CUI API server (required for V2 dashboard)
ui-api port="5124":
    @echo "Launching AI4CUI API server on port {{port}}..."
    @echo "This provides fast HTTP endpoints for job status queries"
    @echo "Dashboard can connect to http://localhost:{{port}}"
    uv run python -m ai4cui --api-only --api-port {{port}}

# Launch the V2 AI4CUI dashboard (requires API server running)
ui port="5123" api_port="5124":
    @echo "Launching AI4CUI V2 Dashboard on port {{port}}..."
    @echo "Connecting to API server at http://localhost:{{api_port}}"
    @echo "NOTE: Make sure API server is running: just ui-api"
    uv run python -m ai4cui --use-api --port {{port}} --api-port {{api_port}}

# Launch the legacy AI4CUI dashboard (direct file I/O, slower)
ui-legacy port="5123":
    @echo "Launching AI4CUI Legacy Dashboard on port {{port}}..."
    @echo "Using direct file I/O (may be slow for 343+ genes)"
    @echo "For better performance, use 'just ui' with API server"
    uv run python -m ai4cui --legacy --port {{port}}

# ============== GO-GPT Predictions (BioReason-Pro) ==============

# Run GO-GPT prediction for a gene (outputs PredictionReview YAML)
# Requires: GO-GPT model at ~/repos/BioReason-Pro/models/gogpt
# Set BIOREASON_PYTHON to override the default ~/repos/BioReason-Pro/.venv interpreter.
# Examples:
#   just gogpt-predict human TP53
#   just gogpt-predict PSEPK rpoS
[positional-arguments]
gogpt-predict organism gene:
    uv run python -m ai_gene_review.run_bioreason_python scripts/gogpt_predict.py "$1" "$2" --output-dir .

# Run GO-GPT prediction and compare with curated review
# Outputs GENE-gogpt-predictions.yaml in PredictionReview schema format
# Examples:
#   just gogpt-compare human TP53
#   just gogpt-compare PSEPK rpoS
[positional-arguments]
gogpt-compare organism gene:
    uv run python -m ai_gene_review.run_bioreason_python scripts/gogpt_predict.py "$1" "$2" --compare --output-dir .

# Alias for gogpt-compare
[positional-arguments]
gogpt-review organism gene:
    uv run python -m ai_gene_review.run_bioreason_python scripts/gogpt_predict.py "$1" "$2" --compare --output-dir .

# Run GO-GPT predictions for all genes in an organism
[positional-arguments]
gogpt-predict-organism organism:
    #!/usr/bin/env bash
    echo "Running GO-GPT predictions for all $1 genes..."
    count=0
    for gene_dir in "genes/$1"/*/; do
        if [ -d "$gene_dir" ]; then
            gene=$(basename "$gene_dir")
            uniprot="$gene_dir/${gene}-uniprot.txt"
            if [ -f "$uniprot" ]; then
                echo "Processing $gene..."
                uv run python -m ai_gene_review.run_bioreason_python scripts/gogpt_predict.py "$1" "$gene" --compare --output-dir . 2>&1 || echo "  Failed: $gene"
                count=$((count + 1))
            fi
        fi
    done
    echo "Processed $count genes"

# Run GO-GPT comparison for all reviewed genes
gogpt-compare-all:
    #!/usr/bin/env bash
    echo "Running GO-GPT comparison for all reviewed genes..."
    total=0
    for organism_dir in genes/*/; do
        organism=$(basename "$organism_dir")
        for gene_dir in "$organism_dir"*/; do
            if [ -d "$gene_dir" ]; then
                gene=$(basename "$gene_dir")
                review="$gene_dir/${gene}-ai-review.yaml"
                uniprot="$gene_dir/${gene}-uniprot.txt"
                if [ -f "$review" ] && [ -f "$uniprot" ]; then
                    echo "Comparing $organism/$gene..."
                    uv run python -m ai_gene_review.run_bioreason_python scripts/gogpt_predict.py "$organism" "$gene" --compare --output-dir . 2>&1 || echo "  Failed: $organism/$gene"
                    total=$((total + 1))
                fi
            fi
        done
    done
    echo "Total: compared $total genes"

# ============== Scheduled-workflow cron profiles ==============

# List the available cron cadence profiles and show the active one.
cron-profiles:
    uv run python scripts/apply_cron_profile.py --list

# Show what a profile would change without writing anything.
# Example: just cron-profile-preview fast
cron-profile-preview name:
    uv run python scripts/apply_cron_profile.py {{quote(name)}} --dry-run

# Apply a cron cadence profile to the scheduled agent workflows and commit.
# `just cron-profile off` is the kill switch: it removes every managed
# `on.schedule` block, leaving workflow_dispatch intact.
cron-profile name:
    uv run python scripts/apply_cron_profile.py {{quote(name)}}

# Rewrite PANTHER family/subfamily term.label values to PANTHER's official names.
# `term.label` must be verifiable; put your own description in `preferred_term`.
# Descriptors whose family does not contain their representative member are
# skipped -- relabelling those would hide a wrong family id. Fix the id first.
# Example: just fix-panther-labels --apply
[group('QC')]
[positional-arguments]
fix-panther-labels *args: ensure-panther-members
    uv run ai-gene-review fix-panther-labels --output-dir . "$@"

# Check PANTHER family ids written into module PROSE (notes/description/statement)
# against the PANTHER member index (.cache/panther). Module validation only reads
# term.id/label pairs, so a PANTHER id in free text is invisible to it -- nine
# such claims were contradicted by the repo's own data. Catches 7 of those 9;
# symbol-phrased and first-of-a-shared-pair claims are documented misses.
[group('QC')]
[positional-arguments]
scan-prose-panther *args: ensure-panther-members
    uv run python -m ai_gene_review.validation.prose_panther_scan "$@"

# Print every row of the PANTHER review report's scope table.
# That table went stale four times because its rows had no committed
# derivation; paste this output over the table after a merge.
[group('QC')]
[positional-arguments]
panther-report-stats *args: ensure-panther-members
    uv run ai-gene-review panther-report-stats --output-dir . "$@"

# Audit Swiss-Prot reviews outside their exact taxon's reference proteome.
# Default writes CSV + issue-ready Markdown; use --format csv/markdown, --species POPTR,
# --refresh, --offline, or --output-dir PATH. See projects/ORPHAN_CURATED.md.
[group('QC')]
[positional-arguments]
orphan-curated *ARGS:
    uv run python -m ai_gene_review.analysis.orphan_curated "$@"

# Render counterpart assessments from project frontmatter genes and curated review YAML.
# Defaults to ORPHAN_CURATED; accepts --project PATH, --output-dir PATH and --check.
[group('QC')]
[positional-arguments]
project-counterparts *ARGS:
    uv run python -m ai_gene_review.analysis.project_counterparts "$@"

# Report generated project files that lag the live reviews. Run by hand, not in CI:
# a correct review edit makes them stale. Exits 1 if any check reports drift.
check-project-drift:
    #!/usr/bin/env bash
    set -uo pipefail
    rc=0
    uv run python projects/RADICAL_SAM/rsam_synthesis.py --check || rc=1
    uv run python projects/TREEGRAFTER/rereview-2026-09-24/check_outcomes.py || rc=1
    uv run python -m ai_gene_review.analysis.project_counterparts --check || rc=1
    exit $rc

# ============ History records (ported from dismech) ============
# Append-only curation session history under history/. See docs/history.md.

# Scaffold a new append-only history record (pass-through to scripts/new_history.py).
# Run `just new-history --help` for all options. Prints the created path.
# Example:
#   just new-history --kind gene --organism human --slug CFAP300 --event CREATE \
#     --outcome changed --summary "Create review: CFAP300" --agent-tool claude-code \
#     --pr 2500 --details "..."
# `[positional-arguments]` + "$@" is required, not stylistic: interpolating
# {{ARGS}} joins the variadic args into one space-separated string and loses
# shell quoting, so a multi-word --summary/--details would reach argparse as
# separate tokens ("unrecognized arguments").
[group('QC')]
[positional-arguments]
new-history *ARGS:
    uv run python scripts/new_history.py "$@"

# Validate a single history record
[group('QC')]
[positional-arguments]
validate-history file:
    uv run linkml-validate --schema "{{history_schema_path}}" --target-class HistoryRecord "$1"

# Validate all history records
[group('QC')]
validate-history-all:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -d "{{history_dir}}" ]]; then
        echo "No history directory found."
        exit 0
    fi
    count=$(find "{{history_dir}}" -type f -name '*.yaml' | wc -l | tr -d '[:space:]')
    if [ "$count" -eq 0 ]; then
        echo "No history YAML files found in {{history_dir}}."
        exit 0
    fi
    printf 'Validating %s history record(s).\n' "$count"
    # In batches: records only accumulate, and one command line holding all of
    # them outgrows the OS argument limit. xargs exits nonzero if any batch fails.
    find "{{history_dir}}" -type f -name '*.yaml' -print0 | sort -z \
        | xargs -0 -n 5000 uv run python -m ai_gene_review.validation.schema_batch --schema "{{history_schema_path}}" --target-class HistoryRecord

# Retrospectively backfill history records from PR metadata (needs `gh`).
# Prefer --state merged: an open PR's new targets are not on this checkout,
# so its records get skipped as missing (see docs/history.md).
# Example: just backfill-history --state merged --dry-run
[group('QC')]
[positional-arguments]
backfill-history *ARGS:
    uv run python scripts/backfill_history_from_prs.py "$@"

# Reasoning-effort backfill (see docs/history.md). Index agent session logs into
# compact JSONL under .cache/history-effort/ (read-only on the logs), then match
# history records to the sessions that wrote them.
history_effort_dir := ".cache/history-effort"

# Index this machine's Codex rollouts and Claude Code transcripts.
[group('QC')]
[positional-arguments]
history-effort-index-local label="mac":
    mkdir -p "{{history_effort_dir}}"
    uv run ai-gene-review history-effort index codex ~/.codex/sessions --host "$1" -o "{{history_effort_dir}}/$1-codex.jsonl"
    uv run ai-gene-review history-effort index claude-code ~/.claude/projects --host "$1" -o "{{history_effort_dir}}/$1-claude.jsonl"

# Index a remote host's logs by streaming the stdlib-only indexer over ssh
# (nothing is installed or written on the host).
# Example: just history-effort-index-remote cmungall@test-rosalind-compute.berkeleybop.io rosalind
[group('QC')]
[positional-arguments]
history-effort-index-remote host label:
    mkdir -p "{{history_effort_dir}}"
    # Write to a .part file and rename only on success, so a dropped ssh run
    # cannot leave a short index behind under the final name.
    ssh -o BatchMode=yes "$1" 'nice python3 - codex ~/.codex/sessions '{{quote(quote(label))}} < src/ai_gene_review/history_effort/session_index.py > "{{history_effort_dir}}/$2-codex.jsonl.part"
    mv "{{history_effort_dir}}/$2-codex.jsonl.part" "{{history_effort_dir}}/$2-codex.jsonl"
    ssh -o BatchMode=yes "$1" 'nice python3 - claude-code ~/.claude/projects '{{quote(quote(label))}} < src/ai_gene_review/history_effort/session_index.py > "{{history_effort_dir}}/$2-claude.jsonl.part"
    mv "{{history_effort_dir}}/$2-claude.jsonl.part" "{{history_effort_dir}}/$2-claude.jsonl"

# Match records to sessions; add --apply to write, --month YYYY-MM to batch.
# Example: just history-effort-backfill --month 2026-09 --apply
[group('QC')]
[positional-arguments]
history-effort-backfill *ARGS:
    #!/usr/bin/env bash
    set -eu
    indexes=()
    for path in "{{history_effort_dir}}"/*.jsonl; do
        if [[ -f "$path" ]]; then indexes+=(--index "$path"); fi
    done
    if (( ${#indexes[@]} == 0 )); then
        echo "no session index in {{history_effort_dir}}; run just history-effort-index-local first" >&2
        exit 1
    fi
    uv run ai-gene-review history-effort backfill "${indexes[@]}" "$@"

# ============== PANTHER Family Reviews ==============

# Validate curated PANTHER family reviews, in four stages:
#   1. structural schema validation against FamilyReview;
#   2. GO term id/label validation via linkml-term-validator;
#   3. residue-site validation -- every curated position resolved against the
#      anchor's actual UniProt sequence, plus controls, PAINT node assertions and
#      PANTHER id/label/membership;
#   4. cross-checks against the gene corpus, and gene-level residue claims.
# Sequences are cached under .cache/uniprot_seq (restored in CI by actions/cache).
# Pass family review files to restrict stages 1-4 to them (gene-level residue
# claims still cover every gene); with none, every family review is validated.
[positional-arguments]
validate-families *files: ensure-panther-members
    #!/usr/bin/env bash
    set -uo pipefail
    files=("$@")
    if [ ${#files[@]} -eq 0 ]; then
        while IFS= read -r f; do
            files+=("$f")
        done < <(find interpro/panther -name "PTHR*-review.yaml" 2>/dev/null | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No family review YAML files found"
        exit 0
    fi
    rc=0
    # As in dismech's validate-disorders, batch by phase so schema generation
    # and ontology initialization are paid once, not once per family. Every
    # file is still checked and any nonzero validator exit remains blocking.
    echo "Schema-validating ${#files[@]} families (batch)..."
    uv run linkml-validate --schema src/ai_gene_review/schema/family_review.yaml \
        --target-class FamilyReview "${files[@]}" || rc=1
    echo "Validating GO term ids and labels (batch)..."
    # Via scripts/term_validate.sh so a transient ontology-service outage does
    # not block (exit 97 skip); the weekly/manual pass runs TERM_VALIDATION_STRICT
    # and an outage blocks (exit 96). Any real validator error (exit 1) still sets
    # rc=1. An EBI blip here otherwise jams the merge queue (runs every merge_group).
    scripts/in_shards.sh scripts/term_validate.sh validate-data \
        -s src/ai_gene_review/schema/family_review.yaml \
        -t FamilyReview --labels -c conf/oak_config.yaml -- "${files[@]}"
    trc=$?
    if [ "$trc" -eq 97 ]; then
        echo "::warning::Ontology service unavailable; family term validation skipped (not a data error)."
    elif [ "$trc" -eq 96 ]; then
        echo "✗ Ontology service unavailable during strict family term validation (full pass blocks)"
        rc=1
    elif [ "$trc" -ne 0 ]; then
        rc=1
    fi
    echo "Validating supporting_text quotes against cached publications..."
    # Multi-file calls (schema parsed once each); same wrapper and config as gene reviews.
    scripts/in_shards.sh scripts/run_reference_validator.sh validate data \
        --schema src/ai_gene_review/schema/family_review.yaml \
        --target-class FamilyReview --config conf/reference_validator_config.yaml -- "${files[@]}" || rc=1
    echo "Validating file:/Reactome: supporting_text quotes against their local sources..."
    # The reference validator above does not read file: and Reactome:, so
    # without this step the families' ~6,000 file: quotes were never read (#6021).
    uv run python -m ai_gene_review.validation.quote_check "${files[@]}" || rc=1
    echo "Validating curated residue sites against UniProt sequences..."
    scripts/in_shards.sh uv run python -m ai_gene_review.validation.family_residue_validator -- "${files[@]}" || rc=1
    echo "Cross-checking family reviews against the gene corpus..."
    uv run python -m ai_gene_review.validation.family_gene_crosscheck "${files[@]}" || rc=1
    echo "Validating gene-level residue claims..."
    uv run python -m ai_gene_review.validation.gene_residue_claims || rc=1
    echo "Validating residue numbers reported on reference findings..."
    uv run python -m ai_gene_review.validation.finding_residue_mappings || rc=1
    exit $rc

# Validate only the family-review checks a diff against BASE can change (see
# src/ai_gene_review/validation/ci_scope.py): every stage for families whose own
# folder or cited PTN nodes changed, and only the gene joins (family/gene
# cross-check for the gene's families, residue claims, finding residue mappings)
# for changed genes. Code, config and PANTHER-artifact changes run everything.
# Example: just validate-families-changed origin/main
validate-families-changed base:
    #!/usr/bin/env bash
    set -uo pipefail
    scope=$(uv run python -m ai_gene_review.validation.ci_scope families --base {{quote(base)}}) || exit 1
    if [ "$scope" = "all" ]; then
        echo "Change can affect every family review; validating all of them."
        exec just validate-families
    fi
    families=(); crosscheck=(); genes=()
    while IFS=$'\t' read -r kind path; do
        case "$kind" in
            family) families+=("$path") ;;
            crosscheck) crosscheck+=("$path") ;;
            gene) genes+=("$path") ;;
        esac
    done <<< "$scope"
    rc=0
    if [ ${#families[@]} -gt 0 ]; then
        echo "Validating ${#families[@]} affected family review(s) in full."
        just validate-families "${families[@]}" || rc=1
    fi
    if [ ${#crosscheck[@]} -gt 0 ]; then
        echo "Cross-checking ${#crosscheck[@]} family review(s) of changed genes..."
        uv run python -m ai_gene_review.validation.family_gene_crosscheck "${crosscheck[@]}" || rc=1
    fi
    if [ ${#genes[@]} -gt 0 ]; then
        echo "Validating residue claims and finding residue numbers of ${#genes[@]} changed gene review(s)..."
        uv run python -m ai_gene_review.validation.gene_residue_claims "${genes[@]}" || rc=1
        uv run python -m ai_gene_review.validation.finding_residue_mappings "${genes[@]}" || rc=1
    fi
    if [ -z "$scope" ]; then
        echo "No change can affect family-review validation; skipping."
    fi
    exit $rc
