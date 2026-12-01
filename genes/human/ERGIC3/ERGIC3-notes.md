# ERGIC3 notes

ERGIC3 is the human ERV46-like member of the ERGIC family. UniProt curates it as a multipass membrane protein
cycling among the ERGIC, cis-Golgi network and ER membranes, with experimental support from PMID:15308636. The
PAINT ER, Golgi membrane and ER membrane rows are consistent with those direct human locations.

PMID:31142615 is the central direct ERGIC3 paper. Its abstract supports three distinctions used in the review:
ERGIC2/ERGIC3 are ERV41/ERV46 orthologs that form a heteromeric cargo-receptor complex for anterograde and
retrograde traffic; ERGIC3 binds to itself and to ERGIC2; and SERPINA1 and haptoglobin bind specifically to
ERGIC3 and have decreased secretion after ERGIC3 depletion. These claims support keeping GO:0061852 and the
ComplexPortal process rows while removing the now-stale transporter-complex parent GO:1990351.

Local OAK check on 2026-12-01: GO:0061852 ancestors through is_a/part_of include GO:0062137 cargo receptor
complex and not GO:1990351 transporter complex; its direct parent is GO:0062137.

ERGIC3 has a large block of IntAct protein-binding rows from ER membrane proteome interactome screens, mostly
PMID:32296183 plus smaller PMID:33961781 and PMID:40205054 sets. Every row is retained as a separate
`existing_annotations` entry so that `supporting_entities` still mirrors QuickGO, but every row is bare
GO:0005515 and is removed under the project protein-binding policy.

As in ERGIC1 and ERGIC2, root `cytoplasm`, `endomembrane system` and `membrane` rows are too general because
ERGIC3 is specifically placed at ER, ERGIC and Golgi membranes. The PMID:15308636-supported UniProt
cis-Golgi-network membrane statement is direct enough to add a new GO:0033106 row beside the retained root
Golgi rows.

Deep-research receipt, 2026-12-01: `just deep-research human ERGIC3 --provider perplexity` was retried after
adding `templates/` to this sparse checkout, but the deep-research client reported that the requested provider
was unavailable and only the external `claude_code` provider was configured. I therefore recorded the manual
literature receipts for this three-gene family in the per-gene notes rather than creating provider-named
deep-research files.
