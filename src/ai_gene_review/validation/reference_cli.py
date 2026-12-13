"""Stable project entry point for the upstream reference validator CLI.

Before handing over, it lets literature quotes match the cached record's title
(see ``title_matching``), and grades ``supported_by`` quotes that carry a
``full_text_request`` against the cache and signed excerpts (see
``full_text_request``), and reports failures listed in the
linkml-reference-validator 0.9 upgrade baseline as warnings (see
``lrv_upgrade_baseline``), so ``scripts/run_reference_validator.sh`` judges a
quote the same way as the repo's own validator.
"""


def main():
    from linkml_reference_validator.cli import main as upstream_main

    from ai_gene_review.validation.full_text_request import install_full_text_request_grading
    from ai_gene_review.validation.lrv_upgrade_baseline import install_lrv_upgrade_baseline
    from ai_gene_review.validation.title_matching import install_title_matching

    install_title_matching()
    install_full_text_request_grading()
    install_lrv_upgrade_baseline()
    return upstream_main()


if __name__ == "__main__":
    raise SystemExit(main())
