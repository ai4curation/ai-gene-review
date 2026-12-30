"""What an ``ai-gene-review alphafold`` command can be pointed at.

Two forms, because two kinds of caller need the same report. A **gene folder**
(``human PTEN``) is the review path: the UniProt record is already cached beside
the review and the report is read alongside it. A **bare accession**
(``P60484``) is the rule path: the members of an ARBA or UniRule condition set
are UniProt accessions that mostly have no folder under ``genes/``, and a rule
review needs to place their features without one being created first.

The two differ only in where the UniProt record comes from, so the commands take
whichever form the caller gives and resolve it here.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

#: UniProtKB's own accession pattern, from the entry-name documentation.
ACCESSION_RE = re.compile(
    r"^(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})$"
)

#: An accession written with an isoform suffix, which AFDB does not key on.
ISOFORM_RE = re.compile(r"^(?P<accession>[A-Z0-9]+)-(?P<isoform>[0-9]+)$")


def is_accession(value: str) -> bool:
    """Whether a string is a bare UniProtKB accession.

    >>> is_accession("P60484"), is_accession("A0A0B4J2F0"), is_accession("Q09666")
    (True, True, True)
    >>> is_accession("PTEN"), is_accession("human"), is_accession("P60484-2")
    (False, False, False)
    """
    return bool(ACCESSION_RE.match(value))


@dataclass(frozen=True, slots=True)
class ReviewTarget:
    """One protein to report on, however the caller named it.

    ``gene`` and ``organism`` are set only for the gene-folder form; a bare
    accession has no folder to take them from, and the report keys on the
    accession either way.
    """

    accession: str
    gene: str | None = None
    organism: str | None = None

    @property
    def folder(self) -> tuple[str, str] | None:
        """``(organism, gene)`` for the gene-folder form, or ``None`` for an accession.

        The two are set together, so this is the type-safe way to ask which form
        the caller used.

        >>> ReviewTarget("P60484", "PTEN", "human").folder
        ('human', 'PTEN')
        >>> ReviewTarget("P60484").folder is None
        True
        """
        if self.gene is None or self.organism is None:
            return None
        return self.organism, self.gene

    @property
    def label(self) -> str:
        """How to name this target in a message.

        >>> ReviewTarget("P60484", "PTEN", "human").label
        'PTEN (P60484)'
        >>> ReviewTarget("P60484").label
        'P60484'
        """
        return f"{self.gene} ({self.accession})" if self.gene else self.accession


def gene_uniprot_file(organism: str, gene: str, genes_root: Path) -> Path:
    """The gene folder's cached UniProt flat file.

    >>> gene_uniprot_file("human", "PTEN", Path("genes")).as_posix()
    'genes/human/PTEN/PTEN-uniprot.txt'
    """
    return genes_root / organism / gene / f"{gene}-uniprot.txt"


def resolve_target(
    target: str, gene: str | None = None, genes_root: Path = Path("genes")
) -> ReviewTarget:
    """Read a command's positional arguments into the protein they name.

    With two arguments they are an organism and a gene folder, and the accession
    is the primary one in that folder's cached UniProt record. With one they are
    a bare accession, and no folder is consulted.

    >>> resolve_target("P60484")
    ReviewTarget(accession='P60484', gene=None, organism=None)
    >>> resolve_target(
    ...     "human", "PTEN", Path("tests/data/frozen_repo/genes")
    ... )
    ReviewTarget(accession='P60484', gene='PTEN', organism='human')

    A single argument that is not an accession is usually the slip of leaving the
    gene off, and an isoform suffix is a different mistake again; both raise
    ``ValueError`` naming which one it was.
    """
    # Imported here so the accession helpers stay importable without Biopython.
    from ai_gene_review.sequence_read.core import read_uniprot

    if gene is not None:
        path = gene_uniprot_file(target, gene, genes_root)
        if not path.is_file():
            raise FileNotFoundError(
                f"{path} not found; run `just fetch-gene {target} {gene}` first"
            )
        return ReviewTarget(
            accession=read_uniprot(path).accession, gene=gene, organism=target
        )
    if is_accession(target):
        return ReviewTarget(accession=target)
    isoform = ISOFORM_RE.match(target)
    if isoform and is_accession(isoform.group("accession")):
        raise ValueError(
            "AFDB models are keyed on the canonical accession, so pass "
            f"'{isoform.group('accession')}' rather than the isoform '{target}'; "
            "check which isoform the model was built on in the report's caveats."
        )
    raise ValueError(
        f"'{target}' is neither a UniProt accession nor, without a second "
        "argument, a gene: pass `<organism> <gene>` for a gene folder, or a bare "
        "accession for a protein outside `genes/`."
    )
