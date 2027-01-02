"""The per-organism configuration of a proteome check."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

import yaml

ROOT = Path(__file__).resolve().parents[3]
CACHE = ROOT / ".cache" / "proteome_check"
ORTHOLOG_ARCHIVES = ("RefGenomeOrthologs", "AllOrthologs")


@dataclass(frozen=True)
class Component:
    """One UniProt query whose proteins belong to the proteome."""

    proteome: str
    query: Optional[str] = None
    name: Optional[str] = None
    organellar: bool = False

    @property
    def uniprot_query(self) -> str:
        """The UniProtKB query.

        >>> Component("UP1", "organelle:chloroplast OR organelle:plastid").uniprot_query
        'proteome:UP1 AND (organelle:chloroplast OR organelle:plastid)'
        >>> Component("UP1").uniprot_query
        'proteome:UP1'
        """
        return f"proteome:{self.proteome}" + (f" AND ({self.query})" if self.query else "")

    @property
    def stem(self) -> str:
        """Cache file stem."""
        return f"{self.proteome}-{self.name}" if self.name else self.proteome


@dataclass(frozen=True)
class Config:
    """Where one organism's data come from, and which curated files steer its run."""

    directory: Path
    code: str                        #: UniProt mnemonic, also the folder under genes/
    taxon: str                       #: bare NCBI taxon id
    label: str
    components: tuple[Component, ...]
    gaf_url: Optional[str] = None    #: GOA file; QuickGO is asked for the taxon when absent
    panther_slug: Optional[str] = None
    orthologs: str = "RefGenomeOrthologs"
    locus_pattern: Optional[str] = None
    locus_prefix: str = ""
    broad_taxa: frozenset[str] = frozenset({"131567", "2759"})
    expected_organelles: tuple[str, ...] = ()
    pathway_map: Optional[Path] = None
    scope_files: tuple[Path, ...] = ()
    cache: Path = field(default=CACHE)
    modules: Path = field(default=ROOT / "modules")

    @property
    def organism_cache(self) -> Path:
        """Folder for the files of this organism only."""
        return self.cache / self.code

    def locus(self, gene_names: str, accession: str) -> tuple[str, str]:
        """``(gene id, primary symbol)`` from UniProt's gene-names column.

        Entries that share a gene id count as one gene. Without a ``locus_pattern`` the
        primary name is the gene id; without a name, the accession is.

        >>> arath = Config(Path("."), "ARATH", "3702", "", (), locus_pattern=r"AT[A-Z0-9]G\\d{5}")
        >>> arath.locus("PIAL1 EMB3001 At1g08910 F7G19.21", "A0A0A7EPL0")
        ('AT1G08910', 'PIAL1')
        >>> arath.locus("rbcL AtCg00490", "O03042"), arath.locus("", "X1")
        (('ATCG00490', 'rbcL'), ('X1', ''))
        >>> poptr = Config(Path("."), "POPTR", "3694", "", (), locus_prefix="Potri.",
        ...                locus_pattern=r"(?:POTRI\\.|POPTR_)((?:\\d{3}G|T)\\d{6})(?:V\\d)?")
        >>> poptr.locus("POPTR_006G066400v4", "A"), poptr.locus("NRAMP3.2 Potri.007G050600", "B")
        (('Potri.006G066400', ''), ('Potri.007G050600', 'NRAMP3.2'))
        >>> Config(Path("."), "ECOLI", "83333", "", ()).locus("metE b3829", "P25665")
        ('metE', 'metE')
        """
        names = gene_names.replace(";", " ").split()
        symbol = names[0] if names else ""
        if not self.locus_pattern:
            return symbol or accession, symbol
        pattern = re.compile(self.locus_pattern, re.IGNORECASE)
        found = [m for n in names if (m := pattern.fullmatch(n))]
        if not found:
            return accession, symbol
        gene = self.locus_prefix + (found[0].group(1) if pattern.groups else found[0].group(0)).upper()
        return gene, "" if self.locus_prefix and pattern.fullmatch(symbol) else symbol


def load_config(directory: Path, root: Path = ROOT) -> Config:
    """Read ``config.yaml`` in ``directory``. Paths in it are relative to the repository root."""
    directory = Path(directory)
    doc: dict[str, Any] = yaml.safe_load((directory / "config.yaml").read_text())
    taxon = doc["taxon"]
    orthologs = doc.get("orthologs", "RefGenomeOrthologs")
    if orthologs not in ORTHOLOG_ARCHIVES:
        raise ValueError(f"orthologs must be one of {ORTHOLOG_ARCHIVES}, not {orthologs!r}")
    scope = [root / p for p in doc.get("scope_files") or []]
    if not scope and (directory / "scope.yaml").exists():
        scope = [directory / "scope.yaml"]
    return Config(
        directory=directory,
        code=doc["code"],
        taxon=str(taxon["id"]).removeprefix("NCBITaxon:"),
        label=taxon["label"],
        components=tuple(Component(**c) for c in doc["components"]),
        gaf_url=doc.get("gaf_url"),
        panther_slug=doc.get("panther_slug"),
        orthologs=orthologs,
        locus_pattern=doc.get("locus_pattern"),
        locus_prefix=doc.get("locus_prefix", ""),
        broad_taxa=frozenset(str(t).removeprefix("NCBITaxon:")
                             for t in doc.get("broad_taxa") or ["NCBITaxon:131567", "NCBITaxon:2759"]),
        expected_organelles=tuple(doc.get("expected_organelles") or ()),
        pathway_map=root / doc["pathway_map"] if doc.get("pathway_map") else None,
        scope_files=tuple(scope),
    )
