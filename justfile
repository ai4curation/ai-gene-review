# ============ Hint for for Windows Users ============

# On Windows the "sh" shell that comes with Git for Windows should be used.
# If it is not on path, provide the path to the executable in the following line.
#set windows-shell := ["C:/Program Files/Git/usr/bin/sh", "-cu"]

# ============ Variables used in recipes ============

# Set shebang line for cross-platform Python recipes (assumes presence of launcher on Windows)
shebang := if os() == 'windows' {
  'py'
} else {
  '/usr/bin/env python3'
}


# ============== Project recipes ==============

# List all commands as default command. The prefix "_" hides the command.
_default: _status
    @just --list

# Initialize a new project (use this for projects not yet under version control)
[group('project management')]
setup: _git-init _ai-instructions install _git-add
  git commit -m "Initialise git with minimal project" -a

  
# Install project dependencies
[group('project management')]
install:
  uv sync --group dev


# Run all tests
[group('model development')]
test: pytest doctest mypy format

test-full: test pytest-integration test-examples

# On CI, use every core; `loadfile` keeps each file's tests on one worker, so
# module fixtures are built once. Locally, set CI=1 for the same.
pytest_workers := if env("CI", "") == "" { "" } else { "-n logical --dist loadfile" }

pytest:
  uv run pytest {{pytest_workers}} --durations=25 tests packages/aigr-benchmark/tests packages/aigr-bio/tests

# Run the Node tests for the GitHub Actions guard scripts (.github/scripts/).
# Kept out of `just test` so a missing node does not break the Python workflow;
# CI runs it whenever tests/ or .github/scripts/ change.
test-js:
  node --test tests/js/*.test.mjs

# Run integration tests (replays VCR cassettes)
pytest-integration:
	uv run pytest -m integration --vcr-record=none

# Record VCR cassettes for integration tests (requires network)
record-cassettes:
	uv run pytest -m integration --vcr-record=new_episodes -x -v

# Re-record all VCR cassettes from scratch (requires network)
rerecord-cassettes:
	uv run pytest -m integration --vcr-record=all -x -v

doctest:
  uv run pytest {{pytest_workers}} --doctest-modules src packages/aigr-benchmark/src packages/aigr-bio/src projects/INTERPRO/extract_suspect_interpro_mappings.py scripts/retry_failed_reviews.py

mypy:
  uv run mypy src tests packages/aigr-benchmark/src packages/aigr-benchmark/tests packages/aigr-bio/src packages/aigr-bio/tests --exclude "src/ai_gene_review/(datamodel|tools|export)/" --exclude "packages/aigr-benchmark/src/aigr_benchmark/datamodel/"

format:
	uv run ruff check .

# Check the committed term-validator caches are sorted by CURIE and deduplicated
# (drift makes git merges silently duplicate rows). Use `just fix-caches` to repair.
lint-caches:
	uv run python -m ai_gene_review.tools.cache_lint

# Re-sort + dedup any drifted term-validator caches in place.
fix-caches:
	uv run python -m ai_gene_review.tools.cache_lint --fix

# Score a protein against the NCBIfam family HMMs for an annotated enzyme activity and
# compare with each model's trusted/noise cutoffs (Schnoes et al. 2009, PMID:20011109).
# e.g. just enzyme-cutoff-check Q88KF6 --go GO:0004451
[positional-arguments]
enzyme-cutoff-check ACC *ARGS:
	uv run python -m ai_gene_review.validation.enzyme_family_cutoff "$@"

# Check a protein for the curated substrate-specificity fingerprints in
# conf/specificity_fingerprints.yaml (Kinateder et al. 2024, PMID:38284491).
# e.g. just enzyme-fingerprint-check Q88CN3 --fingerprint holpase_hisn_pseudomonas
[positional-arguments]
enzyme-fingerprint-check ACC *ARGS:
	uv run python -m ai_gene_review.validation.specificity_fingerprint "$@"

# Report the terms the committed term-validator cache cannot answer offline
# (cache misses need the ontology service, so an outage can hit them; #5731).
# Pass files or directories; add --check to exit 1 on a miss, --warm to fill the
# cache online first (then review, `just lint-caches` and commit cache/).
[positional-arguments]
ontology-cache-coverage *args:
	uv run python -m ai_gene_review.tools.ontology_cache_coverage "$@"

# Recheck terms in an empty staging cache; --apply requires a successful offline replay.
[positional-arguments]
refresh-ontology-cache *args:
	uv run python -m ai_gene_review.tools.ontology_cache_refresh "$@"

# Exercise the DISMECH_METABOLIC_ALIGNMENT page generator's refusals: each case breaks one
# thing in a copy of the committed reports and checks the generator refuses with the message
# it declares, or still renders with the clause it declares.
[positional-arguments]
check-alignment-page-guards *ARGS:
	uv run python projects/DISMECH_METABOLIC_ALIGNMENT/check_page_guards.py "$@"

# Validate SSSOM mapping files: (1) structural validation against the SSSOM schema, and
# (2) ontology term validation (every ARO/GO CURIE resolves and its label matches) via
# linkml-term-validator on the regenerated nested term-tuple file.
#
# This and the other *2go mapping recipes in this file call linkml-term-validator
# directly (not scripts/term_validate.sh): they are manual, mapping-curation QA
# recipes, not invoked by any workflow, so an ontology-service outage is not a
# merge-queue jam path -- it just surfaces as an ordinary failure to re-run. Only
# the CI-invoked term-validation paths are wrapped for outage tolerance.
#
# ARO terms are checked against the pinned CARD release in .cache/aro (`just fetch-aro`), via
# projects/ANTIMICROBIAL_RESISTANCE/oak_config.yaml, with --no-cache so that the committed
# cache/aro/terms.csv (which predates CARD 4.0.2) cannot answer for the release.
# Validate the ARO->GO SSSOM mapping, its family triage, and its ARO/GO terms and labels.
validate-mappings: _ensure-aro
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/ANTIMICROBIAL_RESISTANCE/*.sssom.yaml
	uv run linkml-validate -s src/ai_gene_review/schema/aro_go_mapping.yaml -C AROFamilyTriage projects/ANTIMICROBIAL_RESISTANCE/aro_family_triage.yaml
	uv run python projects/ANTIMICROBIAL_RESISTANCE/sssom_to_terms.py projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml -o projects/ANTIMICROBIAL_RESISTANCE/aro2go.terms.yaml
	uv run linkml-term-validator validate-data projects/ANTIMICROBIAL_RESISTANCE/aro2go.terms.yaml -s src/ai_gene_review/schema/aro_go_mapping.yaml -t AROGOMappingSet --labels --no-cache -c projects/ANTIMICROBIAL_RESISTANCE/oak_config.yaml
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py check

# Pass --latest for CARD's newest release, and --latest --update-pin to re-pin the mapping to it.
# Download the pinned CARD release (ARO ontology + AMR gene family categories) into .cache/aro.
[positional-arguments]
fetch-aro *ARGS:
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py fetch "$@"

# Checks label drift, ids missing from the release, and that every CARD AMR gene family is
# mapped, covered, a recorded GO gap, or triaged.
# Check the ARO->GO mapping against the fetched CARD release.
check-aro-release: _ensure-aro
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py check

# This is the drift probe: it fails when CARD has released past the pin or the mapping has drifted.
# Check the ARO->GO mapping against CARD's LATEST release (fetched into .cache/aro-latest).
check-aro-latest:
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py fetch --latest --cache .cache/aro-latest
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py check --cache .cache/aro-latest

# Regenerate FAMILY_COVERAGE.md (status of every CARD AMR gene family).
aro-family-coverage: _ensure-aro
	uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py coverage

[private]
_ensure-aro:
	test -f .cache/aro/release.yaml || uv run python projects/ANTIMICROBIAL_RESISTANCE/aro_release.py fetch

# Validate the RGD Pathway Ontology -> GO mapping sets against the SSSOM schema: the
# hand-curated pw_go_curated.sssom.yaml and the generated pw_go_mappings.sssom.yaml.
# There is no separate GO label step. analyze_rgd_pathways.py stops with an error on any
# curated GO id that is missing, obsolete, not a biological process or mislabelled, and
# the generated set deliberately keeps obsolete and unresolvable targets, flagged
# pw2go:qa/OBSOLETE_TARGET and qa/MISSING_TARGET.
validate-rgd-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/RGD_PATHWAY_ONTOLOGY/data/pw_go_curated.sssom.yaml projects/RGD_PATHWAY_ONTOLOGY/data/pw_go_mappings.sssom.yaml

# Rhea-derived GOA rows (WITH/FROM names a RHEA id) that gene reviews override: writes
# projects/RHEA/overrides/{rhea_overrides.tsv,RHEA-OVERRIDES-SUMMARY.md}. Reads GO through OAK
# (sqlite:obo:go) to split MODIFY rows by lineage, and fails rather than write a degraded report.
# Regenerate in a dedicated refresh PR: the outputs depend on the whole review corpus.
[positional-arguments]
rhea-overrides *ARGS:
	uv run python projects/RHEA/rhea_overrides.py "$@"

# Validate the curated RHEA->GO gap-fill mapping set (projects/RHEA/rhea2go.sssom.yaml):
# (1) SSSOM structural validation, then (2) GO term/label validation on the regenerated nested file.
validate-rhea-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/RHEA/*.sssom.yaml
	uv run python projects/RHEA/sssom_to_terms.py projects/RHEA/rhea2go.sssom.yaml -o projects/RHEA/rhea2go.terms.yaml
	uv run linkml-term-validator validate-data projects/RHEA/rhea2go.terms.yaml -s src/ai_gene_review/schema/rhea_go_mapping.yaml -t RHEAGOMappingSet --labels -c conf/oak_config.yaml

# Checks: a term broadMatching a reaction (WARNING; usually an inverted narrowMatch), duplicate
# requests for one reaction, proposals for reactions already mapped, and staged NoTermFound rows
# with no request. --strict also fails on WARNINGs.
# Audit RHEA mappings on proposed GO terms in reviews and modules against the staged rhea2go set
[positional-arguments]
audit-rhea-review-mappings *ARGS:
	uv run python -m ai_gene_review.validation.rhea_review_mappings "$@"

# Validate the TCDB->GO mapping sets (projects/TCDB/tc2go*.sssom.yaml):
# (1) SSSOM structural validation of all three sets, then (2) GO term/label validation on the
# regenerated nested files (GO's own xrefs + machine-generated candidates + curated seed).
validate-tcdb-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/TCDB/tc2go.from_go.sssom.yaml projects/TCDB/tc2go.propagation.sssom.yaml projects/TCDB/tc2go.sssom.yaml projects/TCDB/tc2go.generated.sssom.yaml
	uv run python projects/TCDB/sssom_to_terms.py projects/TCDB/tc2go.from_go.sssom.yaml -o projects/TCDB/tc2go.from_go.terms.yaml
	uv run python projects/TCDB/sssom_to_terms.py projects/TCDB/tc2go.propagation.sssom.yaml -o projects/TCDB/tc2go.propagation.terms.yaml
	uv run python projects/TCDB/sssom_to_terms.py projects/TCDB/tc2go.sssom.yaml -o projects/TCDB/tc2go.terms.yaml
	uv run python projects/TCDB/sssom_to_terms.py projects/TCDB/tc2go.generated.sssom.yaml -o projects/TCDB/tc2go.generated.terms.yaml
	uv run linkml-term-validator validate-data projects/TCDB/tc2go.from_go.terms.yaml -s src/ai_gene_review/schema/tcdb_go_mapping.yaml -t TCDBGOMappingSet --labels -c conf/oak_config.yaml
	uv run linkml-term-validator validate-data projects/TCDB/tc2go.propagation.terms.yaml -s src/ai_gene_review/schema/tcdb_go_mapping.yaml -t TCDBGOMappingSet --labels -c conf/oak_config.yaml
	uv run linkml-term-validator validate-data projects/TCDB/tc2go.terms.yaml -s src/ai_gene_review/schema/tcdb_go_mapping.yaml -t TCDBGOMappingSet --labels -c conf/oak_config.yaml
	uv run linkml-term-validator validate-data projects/TCDB/tc2go.generated.terms.yaml -s src/ai_gene_review/schema/tcdb_go_mapping.yaml -t TCDBGOMappingSet --labels -c conf/oak_config.yaml

# Validate the CAZy->GO mapping sets (projects/GLYCOBIOLOGY/cazy2go*.sssom.yaml):
# (1) SSSOM structural validation of all three sets, then (2) GO term/label validation on the
# regenerated nested files (seed, safe propagation set, and full generated derivation).
validate-cazy-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/GLYCOBIOLOGY/cazy2go.sssom.yaml projects/GLYCOBIOLOGY/cazy2go.safe.sssom.yaml projects/GLYCOBIOLOGY/cazy2go.generated.sssom.yaml
	for base in cazy2go cazy2go.safe cazy2go.generated; do \
	  uv run python projects/GLYCOBIOLOGY/sssom_to_terms.py projects/GLYCOBIOLOGY/$base.sssom.yaml -o projects/GLYCOBIOLOGY/$base.terms.yaml; \
	  uv run linkml-term-validator validate-data projects/GLYCOBIOLOGY/$base.terms.yaml -s src/ai_gene_review/schema/cazy_go_mapping.yaml -t CAZYGOMappingSet --labels -c conf/oak_config.yaml; \
	done

# Validate the hand-curated Pfam entry reviews (interpro/pfam/<PFAM>/<PFAM>-review.yaml):
# (1) structural + premise checks (Pfam membership, member list, GO non-obsolete/aspect, parent
# entry carries no equivalent term, gene_review paths exist, REJECTED backed by a same-family
# counter-example) and index refresh via validate_pfam_reviews.py, then (2) LinkML structural
# validation and (3) GO term/label validation of each review.
validate-pfam-reviews:
	uv run python projects/PFAM/validate_pfam_reviews.py
	for f in interpro/pfam/*/*-review.yaml; do \
	  uv run linkml-validate -s src/ai_gene_review/schema/pfam_entry_review.yaml -C PfamEntryReview "$f"; \
	  uv run linkml-term-validator validate-data "$f" -s src/ai_gene_review/schema/pfam_entry_review.yaml -t PfamEntryReview --labels -c conf/oak_config.yaml; \
	done

# Validate the curated NCBIFAM->GO seed mapping set (projects/NCBIFam/ncbifam2go.sssom.yaml):
# (1) SSSOM structural validation, then (2) GO term/label validation on the regenerated nested file.
validate-ncbifam-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/NCBIFam/*.sssom.yaml
	uv run python projects/NCBIFam/sssom_to_terms.py projects/NCBIFam/ncbifam2go.sssom.yaml -o projects/NCBIFam/ncbifam2go.terms.yaml
	uv run linkml-term-validator validate-data projects/NCBIFam/ncbifam2go.terms.yaml -s src/ai_gene_review/schema/ncbifam_go_mapping.yaml -t NCBIFAMGOMappingSet --labels -c conf/oak_config.yaml
# Validate the curated InterPro2GO mapping review (projects/INTERPRO/interpro2go.sssom.yaml):
# (1) SSSOM structural validation, then (2) GO term/label validation on the regenerated nested file.
validate-interpro-mappings:
	uv run linkml-validate -s "$(uv run python -c 'import sssom_schema,os;print(os.path.join(os.path.dirname(sssom_schema.__file__),"schema","sssom_schema.yaml"))')" -C "mapping set" projects/INTERPRO/*.sssom.yaml
	uv run python projects/INTERPRO/sssom_to_terms.py projects/INTERPRO/interpro2go.sssom.yaml -o projects/INTERPRO/interpro2go.terms.yaml
	uv run linkml-term-validator validate-data projects/INTERPRO/interpro2go.terms.yaml -s src/ai_gene_review/schema/interpro_go_mapping.yaml -t InterProGOMappingSet --labels -c conf/oak_config.yaml

# Apply the ARO->GO mapping: chain UniProt -> ARO (via DR CARD lines) -> GO across all genes.
aro2go-pipeline: validate-mappings
	uv run python projects/ANTIMICROBIAL_RESISTANCE/uniprot2aro2go.py --sssom projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml 'genes/**/*-uniprot.txt'

# Render the ARO->GO mapping set to a curator-facing HTML page.
render-mappings: _ensure-aro
	uv run python projects/ANTIMICROBIAL_RESISTANCE/render_sssom_html.py --sssom projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml --stats projects/ANTIMICROBIAL_RESISTANCE/data/mapping_row_stats.tsv -o projects/ANTIMICROBIAL_RESISTANCE/aro2go.html

# Report the candidate GO annotations UniProt would gain from the mappings (uses the cached snapshot).
annotation-gain: _ensure-aro
	uv run python projects/ANTIMICROBIAL_RESISTANCE/annotation_gain_report.py --sssom projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml --uniprot projects/ANTIMICROBIAL_RESISTANCE/data/uniprot_card_xrefs.tsv --out-md projects/ANTIMICROBIAL_RESISTANCE/ANNOTATION_GAIN.md --out-tsv projects/ANTIMICROBIAL_RESISTANCE/data/candidate_new_annotations.tsv --out-stats projects/ANTIMICROBIAL_RESISTANCE/data/mapping_row_stats.tsv --rhea-coverage projects/ANTIMICROBIAL_RESISTANCE/data/card_rhea_coverage.tsv

# Rhea/rhea2go coverage of the CARD-cross-referenced UniProt entries: which have Rhea reactions, whether
# those map to GO through GO's rhea2go/ec2go, and what aro2go adds. `fetch` refreshes the UniProt and Rhea
# snapshots in data/ and GO's current rhea2go/ec2go/go-edit xrefs in .cache/external2go; pass --no-fetch
# to recompute from the existing snapshots (the GO files must be cached). Run `just annotation-gain` after.
[positional-arguments]
rhea-coverage *ARGS: _ensure-aro
	#!/usr/bin/env bash
	set -euo pipefail
	fetch=true
	for arg in "$@"; do
	  if [[ "$arg" == --no-fetch ]]; then fetch=false; fi
	done
	if [[ "$fetch" == true || ! -f .cache/external2go/rhea2go ]]; then
	  uv run python projects/ANTIMICROBIAL_RESISTANCE/rhea_coverage.py fetch
	fi
	uv run python projects/ANTIMICROBIAL_RESISTANCE/rhea_coverage.py report
	uv run python projects/ANTIMICROBIAL_RESISTANCE/rhea_coverage.py figure

# Publish the AR project's sub-products (markdown -> HTML via the project template + the SSSOM HTML)
# under pages/projects/ANTIMICROBIAL_RESISTANCE/ (next to the rendered project page).
render-ar-pages:
	uv run python -c "from pathlib import Path; from ai_gene_review.render_projects import render_project; d=Path('projects/ANTIMICROBIAL_RESISTANCE'); out=Path('pages/projects/ANTIMICROBIAL_RESISTANCE'); [render_project(d/f, output_dir=out) for f in ['README.md','ANNOTATION_GAIN.md','SPOT_REVIEW.md','FAMILY_COVERAGE.md','GO_TERM_REQUESTS.md','MAPPING_HOME_OPTIONS.md']]; [render_project(f, output_dir=out/'go_term_requests') for f in sorted((d/'go_term_requests').glob('*.md'))]"
	cp projects/ANTIMICROBIAL_RESISTANCE/aro2go.html pages/projects/ANTIMICROBIAL_RESISTANCE/aro2go.html

# ============== Hidden internal recipes ==============

_status:
  @echo "OK"

# Update project template
_update-template:
  copier update --trust --skip-answered


# Run documentation server
_serve:
  uv run mkdocs serve

# Initialize git repository
_git-init:
  git init

# Add files to git
_git-add:
  git add .

# Commit files to git
_git-commit:
  git commit -m 'chore: just setup was run' -a

# Show git status
_git-status:
  git status

goosehints:
  [ -f .goosehints ] || ln -s CLAUDE.md .goosehints

copilot-instructions:
  [ -f .github/copilot-instructions.md ] || cd .github && ln -s ../CLAUDE.md copilot-instructions.md

_ai-instructions: goosehints copilot-instructions

gh-add-topics:
  gh repo edit --add-topic "ai-gene-review,monarchinitiative,linkml"

# PAT_FOR_PR is deliberately absent: the agentic workflows authenticate with
# short-lived ai4c-agent / ai4c-reviewer GitHub App tokens, and the PAT this
# recipe used to install was the credential exposed in the dragon-ai-agent
# incident. Do not reintroduce it.
gh-add-secrets:
  gh secret set ANTHROPIC_API_KEY --body "$ANTHROPIC_API_KEY"
  gh secret set OPENAI_API_KEY --body "$OPENAI_API_KEY"
  gh secret set CBORG_API_KEY --body "$CBORG_API_KEY"
  gh secret set CLAUDE_CODE_OATH_TOKEN --body "$CLAUDE_CODE_OATH_TOKEN"

# ============== Include project-specific recipes ==============

import "project.justfile"
