"""The pathway-satisfiability oracles refuse to answer what they cannot answer.

``modules/experimental/gluconeogenesis-context/`` is outside ``testpaths`` and is not
covered by the ``--doctest-modules src`` target, so the doctests in ``kegg_oracle`` and
``zonation_oracle`` never run in CI. These tests pin the two guards those doctests
describe, both of which exist because their absence produced a published false result
(see ``projects/PATHWAY_SATISFIABILITY/REVIEW.md``):

* ``kegg_oracle.holds_for`` raises rather than returning ``False`` for a step it has no
  KO for, so "not in my lookup table" can no longer pass for "not in this genome". That
  conflation is what reported *Synechocystis* and *M. jannaschii* as methionine
  "metabolic dark matter" when both encode the route under K23975/K23976.
* ``zonation_oracle.expressed`` requires an absolute floor as well as a
  relative-to-own-peak threshold, so a gene the tissue does not express cannot satisfy a
  step by sitting at its own tiny maximum. Without it ``Fbp2`` -- the muscle isozyme,
  ~1000x below ``Fbp1`` and not expressed by liver -- satisfied the FBPase step.

No network: ``holds_for`` and ``expressed`` are pure, and the committed caches are read
from disk.
"""

from __future__ import annotations

import importlib.util
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

import pytest

ORACLE_DIR = (
    Path(__file__).resolve().parents[1]
    / "modules"
    / "experimental"
    / "gluconeogenesis-context"
)


def _load(name: str) -> ModuleType:
    """Import an oracle module by path; it is not on ``sys.path`` as a package."""
    spec = importlib.util.spec_from_file_location(name, ORACLE_DIR / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


@dataclass(frozen=True)
class _Atom:
    """The only attribute the predicate reads off an engine atom."""

    gene_symbol: str | None


@pytest.fixture(scope="module")
def kegg_oracle() -> ModuleType:
    return _load("kegg_oracle")


@pytest.fixture(scope="module")
def zonation_oracle() -> ModuleType:
    return _load("zonation_oracle")


# --------------------------------------------------------------------------- #
# kegg_oracle.holds_for: an unmapped step is undecidable, not absent            #
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    "symbol,expected",
    [("metA", True), ("metX", False)],
)
def test_holds_for_decides_mapped_symbols(
    kegg_oracle: ModuleType, symbol: str, expected: bool
) -> None:
    """A symbol in the step->KO table is answered from the presence row."""
    holds = kegg_oracle.holds_for(
        {"metA": True, "metX": False}, {"metA": "K00651", "metX": "K00641"}
    )
    assert holds(_Atom(symbol)) is expected


def test_holds_for_raises_on_a_step_with_no_ko(kegg_oracle: ModuleType) -> None:
    """The regression guard: an unmapped step must not read as a genome gap.

    Returning ``False`` here is what made an incomplete ``STEP_KO`` table
    indistinguishable from an organism genuinely lacking the gene.
    """
    holds = kegg_oracle.holds_for({"metA": True}, {"metA": "K00651"})
    with pytest.raises(kegg_oracle.UnmappedStepError):
        holds(_Atom("MJ0100"))


def test_step_ko_covers_every_atom_of_the_methionine_module(
    kegg_oracle: ModuleType,
) -> None:
    """The table and the module it is used with must not drift apart.

    This is the pairing that failed: the module gained the aspartate-semialdehyde
    route while the table still listed seven KOs. With ``holds_for`` raising, such a
    drift is now loud, and this test makes it loud at the table rather than mid-run.
    """
    from ai_gene_review.module_logic import compile_module_file, iter_atoms

    module = Path(__file__).resolve().parents[1] / "modules" / "methionine_biosynthesis.yaml"
    symbols = {a.gene_symbol for a in iter_atoms(compile_module_file(module)) if a.gene_symbol}
    assert symbols, "module compiled to no grounded atoms"
    assert symbols <= set(kegg_oracle.STEP_KO), (
        "steps with no KEGG Orthology id: " f"{sorted(symbols - set(kegg_oracle.STEP_KO))}"
    )


def test_committed_presence_cache_encodes_the_direct_route(
    kegg_oracle: ModuleType,
) -> None:
    """Synechocystis and M. jannaschii carry the two-subunit route, and only they do."""
    matrix = kegg_oracle.load_cache()
    for org in ("syn", "mja"):
        assert matrix[org]["MJ0100"] and matrix[org]["MJ0099"], org
        assert not (matrix[org]["metA"] or matrix[org]["metX"]), (
            f"{org} should encode no canonical acyltransferase"
        )
    for org in ("eco", "bsu", "hin", "cgl", "buc", "rpr"):
        assert not matrix[org]["MJ0100"], org


def test_committed_presence_cache_keeps_the_plant_route_out_of_prokaryotes(
    kegg_oracle: ModuleType,
) -> None:
    """Homoserine kinase is nearly universal; the plant gamma-synthase is what decides."""
    matrix = kegg_oracle.load_cache()
    assert sum(row["HSK"] for row in matrix.values()) == 7
    assert not any(row["CGS1"] for row in matrix.values())


# --------------------------------------------------------------------------- #
# zonation_oracle.expressed: a relative threshold needs an absolute floor       #
# --------------------------------------------------------------------------- #

# Halpern 2017 profiles, L1 (pericentral) .. L9 (periportal), from the committed cache.
FBP1 = [0.000607337, 0.0008626, 0.000963197, 0.00130423, 0.00162695, 0.00170077,
        0.00189092, 0.00202371, 0.00207242]
FBP2 = [7.62931e-08, 6.00655e-07, 1.06989e-06, 8.62265e-07, 4.7858e-07, 5.94968e-07,
        8.62685e-07, 8.44661e-07, 7.0364e-07]


def test_expressed_accepts_a_gene_the_tissue_expresses(
    zonation_oracle: ModuleType,
) -> None:
    """Fbp1 at the periportal pole clears both tests."""
    assert zonation_oracle.expressed(FBP1, 8, 0.5) is True


def test_expressed_rejects_the_pericentral_pole_on_the_relative_test(
    zonation_oracle: ModuleType,
) -> None:
    """Fbp1 at L1 is expressed, but below half its own peak."""
    assert zonation_oracle.expressed(FBP1, 0, 0.5) is False


def test_expressed_rejects_an_unexpressed_gene_at_its_own_peak(
    zonation_oracle: ModuleType,
) -> None:
    """The regression guard: Fbp2 sits at relative 1.0 at L3 and must still fail.

    Peak normalisation alone admitted the muscle isozyme here, which let it satisfy
    the FBPase step in the pericentral layers that Fbp1 could not carry.
    """
    assert zonation_oracle.relative_profile(FBP2)[2] == pytest.approx(1.0)
    assert zonation_oracle.expressed(FBP2, 2, 0.5) is False


def test_the_absolute_floor_sits_in_an_empty_gap(zonation_oracle: ModuleType) -> None:
    """The floor's value is not load-bearing, which is why 1e-5 is safe.

    Scoped to the gluconeogenesis module's own genes, which are what the floor
    adjudicates. Of those, every gene mouse liver expresses stays above the floor at
    every layer and the two it does not express stay below it at every layer, so a
    floor anywhere in that gap does the same work.

    Deliberately not scoped to the whole cache: it also holds the porto-central
    landmark genes, and a pole-specific landmark such as ``Glul`` legitimately falls to
    ~1e-16 at the opposite pole. Landmarks are read through ``relative_profile`` to
    orient the axis, never through ``expressed`` to satisfy a step, so the floor does
    not apply to them.
    """
    profiles = zonation_oracle.load_profiles()
    expressed_by_liver = ["Pcx", "Pck1", "Fbp1", "G6pc", "Slc37a4"]
    not_expressed_by_liver = ["Fbp2", "Pck2"]

    on_min = min(min(profiles[g]) for g in expressed_by_liver)
    off_max = max(max(profiles[g]) for g in not_expressed_by_liver)

    assert off_max < zonation_oracle.ABSOLUTE_FLOOR < on_min
    assert on_min / off_max > 30, "the gap the floor sits in has narrowed"
