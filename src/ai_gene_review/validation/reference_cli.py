"""Stable project entry point for the upstream reference validator CLI.

Before handing over, it lets literature quotes match the cached record's title
(see ``title_matching``), and grades ``supported_by`` quotes flagged
``full_text_unavailable`` against the cache instead of failing or skipping them
(see ``full_text_flag``), and reports failures listed in the
linkml-reference-validator 0.9 upgrade baseline as warnings (see
``lrv_upgrade_baseline``), so ``scripts/run_reference_validator.sh`` judges a
quote the same way as the repo's own validator.
"""


def main():
    from linkml_reference_validator.cli import main as upstream_main

    from ai_gene_review.validation.full_text_flag import install_full_text_flag_grading
    from ai_gene_review.validation.lrv_upgrade_baseline import install_lrv_upgrade_baseline
    from ai_gene_review.validation.signed_excerpts import install_signed_excerpt_matching
    from ai_gene_review.validation.title_matching import install_title_matching

    install_signed_excerpt_matching()
    install_title_matching()
    install_full_text_flag_grading()
    install_lrv_upgrade_baseline()
    return upstream_main()


if __name__ == "__main__":
    raise SystemExit(main())
