"""Evaluate curated modules against one organism's whole proteome.

The organism is described by a small ``config.yaml`` (schema: ``schema/proteome_check.yaml``,
class ``ProteomeConfig``), so the same code runs for any proteome in UniProt:

* :mod:`.config` reads the configuration;
* :mod:`.index` downloads the bulk files and indexes the proteome;
* :mod:`.evaluate` decides which modules the proteome satisfies;
* :mod:`.leads` turns the weak steps into a list of genes to curate;
* :mod:`.absence` searches by sequence for the steps that found nothing;
* :mod:`.compare` sets two organisms' results side by side.

Run it with ``just proteome-check DIR`` or ``python -m ai_gene_review.proteome_check``.
"""
