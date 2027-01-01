"""Stable project entry point for the upstream reference validator CLI.

Before handing over, it limits the validator to the references it can read (see
``reference_scope``), lets literature quotes match the cached record's title (see
``title_matching``), and reports ``full_text_request`` items that the cache or a signed
excerpt has resolved (see ``full_text_request``), so ``scripts/run_reference_validator.sh``
judges a quote the same way as the repo's own validator.
"""


def main():
    from linkml_reference_validator.cli import main as upstream_main

    from ai_gene_review.validation.full_text_request import install_full_text_request_grading
    from ai_gene_review.validation.reference_scope import install_reference_scope
    from ai_gene_review.validation.title_matching import install_title_matching

    install_title_matching()
    install_reference_scope()
    install_full_text_request_grading()
    return upstream_main()


if __name__ == "__main__":
    raise SystemExit(main())
