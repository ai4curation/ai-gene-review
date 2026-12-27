"""Tests for the module satisfiability engine (ai_gene_review.module_logic).

The engine compiles a module document into a boolean circuit (parts/annotons ->
AND, variant_sets -> OR) and reasons over it: route enumeration, per-context
satisfiability against an externally supplied predicate, and gate identification.

These tests exercise the logic on a hand-built toy module and on the real human
gluconeogenesis module, including an expression-grounded predicate that should
recover the textbook gluconeogenic tissue restriction.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from ai_gene_review.module_gene_symbols import descriptor_symbol
from ai_gene_review.render_modules import as_list
from ai_gene_review.module_logic import (
    _uniprot_from_gene,
    And,
    Atom,
    compile_module,
    compile_module_file,
    enumerate_routes,
    active_routes,
    is_satisfied,
    core_atoms,
    iter_atoms,
    step_id,
    unsatisfied_steps,
    abduce,
    gap_report,
)

#: Anchor module paths to the repository, not the invoking cwd, so the
#: corpus-wide tests below hold wherever pytest is started from.
MODULES_DIR = Path(__file__).parents[1] / "modules"

GLUCONEO_HUMAN = MODULES_DIR / "gluconeogenesis_human.yaml"


def _annoton(aid: str, symbol: str, acc: str) -> dict:
    return {"id": aid, "participant": {"gene": {
        "preferred_term": symbol, "term": {"id": f"UniProtKB:{acc}"}}}}


def _toy_module() -> dict:
    """Entry step (required) -> two-way isozyme choice -> two-component AND step."""
    return {"module": {"id": "toy", "parts": [
        {"order": 1, "node": {"id": "entry", "annotons": [_annoton("a", "A", "P1")]}},
        {"order": 2, "node": {"id": "iso", "variant_sets": [
            {"id": "vs", "selection": "ONE_OR_MORE", "variants": [
                {"id": "b", "annotons": [_annoton("b", "B", "P2")]},
                {"id": "c", "annotons": [_annoton("c", "C", "P3")]},
            ]}]}},
        {"order": 3, "node": {"id": "complex", "annotons": [
            _annoton("d", "D", "P4"), _annoton("e", "E", "P5")]}},
    ]}}


# --------------------------------------------------------------------------- #
# Toy-module structure                                                         #
# --------------------------------------------------------------------------- #


def test_toy_atoms_extracted():
    circuit = compile_module(_toy_module())
    symbols = sorted(a.gene_symbol for a in iter_atoms(circuit))
    assert symbols == ["A", "B", "C", "D", "E"]
    # accessions are parsed off the UniProtKB CURIE
    by_sym = {a.gene_symbol: a.uniprot for a in iter_atoms(circuit)}
    assert by_sym["A"] == "P1" and by_sym["D"] == "P4"


def test_toy_routes_expand_variant_set():
    circuit = compile_module(_toy_module())
    routes = [sorted(a.gene_symbol for a in r) for r in enumerate_routes(circuit)]
    # one OR with two branches -> two routes; AND atoms appear in both
    assert sorted(routes) == [["A", "B", "D", "E"], ["A", "C", "D", "E"]]


def test_toy_core_atoms_are_the_and_backbone():
    circuit = compile_module(_toy_module())
    assert sorted(a.gene_symbol for a in core_atoms(circuit)) == ["A", "D", "E"]


@pytest.mark.parametrize(
    "present,expected",
    [
        ({"A", "B", "D", "E"}, True),       # one isozyme branch is enough
        ({"A", "C", "D", "E"}, True),       # the other branch
        ({"A", "B", "C", "D", "E"}, True),  # both branches present
        ({"B", "C", "D", "E"}, False),      # missing required entry atom A
        ({"A", "D", "E"}, False),           # no isozyme branch satisfied
        ({"A", "B", "C", "D"}, False),      # missing one AND-component of the complex
    ],
)
def test_toy_satisfiability(present, expected):
    circuit = compile_module(_toy_module())
    assert is_satisfied(circuit, lambda atom: atom.gene_symbol in present) is expected


def test_optional_part_never_gates():
    doc = {"module": {"id": "m", "parts": [
        {"order": 1, "node": {"id": "req", "annotons": [_annoton("a", "A", "P1")]}},
        {"order": 2, "optional": True,
         "node": {"id": "opt", "annotons": [_annoton("z", "Z", "P9")]}},
    ]}}
    circuit = compile_module(doc)
    # satisfiable with only the required atom; Z is optional
    assert is_satisfied(circuit, lambda atom: atom.gene_symbol == "A") is True
    assert [a.gene_symbol for a in core_atoms(circuit)] == ["A"]


# --------------------------------------------------------------------------- #
# Real human gluconeogenesis module                                           #
# --------------------------------------------------------------------------- #


@pytest.mark.skipif(not GLUCONEO_HUMAN.exists(), reason="module file absent")
def test_gluconeogenesis_routes_and_gate():
    circuit = compile_module_file(GLUCONEO_HUMAN)
    routes = enumerate_routes(circuit)
    assert len(routes) == 4  # PCK1/PCK2 x FBP1/FBP2
    # every route runs entry -> a PEPCK -> an FBPase -> terminal G6PC1 + SLC37A4
    for r in routes:
        syms = {a.gene_symbol for a in r}
        assert {"PC", "G6PC1", "SLC37A4"} <= syms
        assert syms & {"PCK1", "PCK2"} and syms & {"FBP1", "FBP2"}
    assert sorted(a.gene_symbol for a in core_atoms(circuit)) == ["G6PC1", "PC", "SLC37A4"]


@pytest.mark.skipif(not GLUCONEO_HUMAN.exists(), reason="module file absent")
@pytest.mark.parametrize(
    "expressed,expected_sat,active",
    [
        # liver-like: gluconeogenic catalytic subunit + transporter present
        ({"PC", "PCK1", "PCK2", "FBP1", "G6PC1", "SLC37A4"}, True, 2),
        # muscle-like: G6PC1 absent (only the ubiquitous paralog would be on) -> gated
        ({"PC", "FBP2", "SLC37A4"}, False, 0),
        # terminal catalytic present but transporter missing -> still gated
        ({"PC", "PCK1", "FBP1", "G6PC1"}, False, 0),
    ],
)
def test_gluconeogenesis_expression_grounded(expressed, expected_sat, active):
    circuit = compile_module_file(GLUCONEO_HUMAN)

    def holds(atom):
        return atom.gene_symbol in expressed

    assert is_satisfied(circuit, holds) is expected_sat
    assert len(active_routes(circuit, holds)) == active


GLUCONEO_SUBSTRATES = Path("modules/gluconeogenesis_human_substrates.yaml")


@pytest.mark.skipif(not GLUCONEO_SUBSTRATES.exists(), reason="module file absent")
def test_substrate_module_glycerol_bypasses_carboxylation():
    """Glycerol entry omits PC/PEPCK, so the universal gate is only the terminal step."""
    circuit = compile_module_file(GLUCONEO_SUBSTRATES)
    routes = enumerate_routes(circuit)
    assert len(routes) == 18  # (lactate|alanine x LDH/ALT isozymes) x PEPCK x FBPase + glycerol x FBPase
    # PC is required by every pyruvate-derived route but NOT by glycerol routes,
    # so it must drop out of the AND-core; only the terminal system is universal.
    assert sorted(a.gene_symbol for a in core_atoms(circuit)) == ["G6PC1", "SLC37A4"]
    glycerol_routes = [r for r in routes if "GK" in {a.gene_symbol for a in r}]
    assert glycerol_routes
    for r in glycerol_routes:
        syms = {a.gene_symbol for a in r}
        assert "PC" not in syms and "PCK1" not in syms and "PCK2" not in syms
        assert {"GK", "GPD1", "G6PC1", "SLC37A4"} <= syms


@pytest.mark.skipif(not GLUCONEO_SUBSTRATES.exists(), reason="module file absent")
@pytest.mark.parametrize(
    "expressed,sat",
    [
        ({"GK", "GPD1", "FBP1", "G6PC1", "SLC37A4"}, True),   # glycerol-only, no PC needed
        ({"LDHA", "PC", "PCK1", "FBP1", "G6PC1", "SLC37A4"}, True),  # lactate via pyruvate
        ({"GPT", "FBP1", "G6PC1", "SLC37A4"}, False),         # alanine but missing PC/PEPCK
        ({"GK", "GPD1", "FBP1", "SLC37A4"}, False),           # missing terminal catalytic gate
    ],
)
def test_substrate_module_satisfiability(expressed, sat):
    circuit = compile_module_file(GLUCONEO_SUBSTRATES)

    def holds(atom):
        return atom.gene_symbol in expressed

    assert is_satisfied(circuit, holds) is sat


# --------------------------------------------------------------------------- #
# Microbial GapMind-style genome reconstruction                               #
# --------------------------------------------------------------------------- #

METHIONINE = Path("modules/methionine_biosynthesis.yaml")


@pytest.mark.skipif(not METHIONINE.exists(), reason="module file absent")
def test_methionine_template_structure():
    circuit = compile_module_file(METHIONINE)
    # Two required steps: reach homocysteine, then methylate it. Acylation and
    # sulfur incorporation are nested *inside* the acyl-homoserine branch, because
    # the plant and aspartate-semialdehyde routes bypass both.
    assert [step_id(c) for c in circuit.children] == [
        "homocysteine_formation", "methylation"]
    # 6 acyl-homoserine routes (2 acyl x 3 sulfur) + 1 plant route + 1 direct route,
    # x 2 synthases
    assert len(enumerate_routes(circuit)) == 16
    # every step is an OR, so no enzyme is universally required
    assert core_atoms(circuit) == []
    assert sorted({a.gene_symbol for a in iter_atoms(circuit)}) == [
        "CGS1", "HSK", "MJ0099", "MJ0100", "metA", "metB", "metC", "metE", "metH",
        "metX", "metY", "metZ"]


@pytest.mark.skipif(not METHIONINE.exists(), reason="module file absent")
@pytest.mark.parametrize(
    "present,found,gaps",
    [
        # E. coli-like: succinyl + trans-sulfuration + both synthases -> found, no gaps
        ({"metA", "metB", "metC", "metE", "metH"}, True, []),
        # H. influenzae-like: acetyl acylation route still completes
        ({"metX", "metB", "metC", "metE"}, True, []),
        # C. glutamicum-like: trans-sulfuration incomplete (no metC) but metY rescues it
        ({"metX", "metB", "metY", "metE", "metH"}, True, []),
        # Buchnera-like reduced genome: only metE -> cannot reach homocysteine at all
        ({"metE"}, False, ["homocysteine_formation"]),
        # Regression (see projects/PATHWAY_SATISFIABILITY/REVIEW.md): Synechocystis /
        # M. jannaschii reach homocysteine directly from aspartate semialdehyde and so
        # encode NO acyltransferase and NO sulfhydrylase. An earlier template modelled
        # only the acyl-homoserine entry and scored them as "metabolic dark matter".
        ({"MJ0100", "MJ0099", "metH"}, True, []),
        ({"MJ0100", "MJ0099", "metE"}, True, []),
        # ...but the direct route needs BOTH subunits: the catalytic one alone is a gap
        ({"MJ0100", "metE"}, False, ["homocysteine_formation"]),
        # Arabidopsis: no acyltransferase; homoserine kinase feeds a plant-type synthase
        ({"HSK", "CGS1", "metC", "metE"}, True, []),
        # ...but homoserine kinase must not rescue a bacterium that has lost its
        # acyltransferase: most bacteria keep the kinase for threonine synthesis, and
        # bacterial gamma-synthase does not take O-phosphohomoserine
        ({"HSK", "metB", "metC", "metE"}, False, ["homocysteine_formation"]),
        # missing only the methylation step
        ({"metA", "metB", "metC"}, False, ["methylation"]),
    ],
)
def test_methionine_genome_reconstruction(present, found, gaps):
    """Genome-presence predicate drives route selection and gap detection."""
    circuit = compile_module_file(METHIONINE)

    def holds(atom):
        return atom.gene_symbol in present

    assert is_satisfied(circuit, holds) is found
    assert [step_id(s) for s in unsatisfied_steps(circuit, holds)] == gaps


@pytest.mark.skipif(not METHIONINE.exists(), reason="module file absent")
def test_methionine_steps_are_not_grounded_in_class_level_terms():
    """A step grounded only in a broad GO class holds in every genome.

    MetZ and the aspartate-semialdehyde subunits once carried such parents, so
    homocysteine formation was satisfied in human and Rickettsia.
    """
    broad = {"GO:0016765", "GO:0016783", "GO:0051539"}
    circuit = compile_module_file(METHIONINE)
    assert not [a.node_id for a in iter_atoms(circuit) if broad & set(a.function_ids)]


# Either enzyme is enough at these steps; written as parallel annotons they were all
# required, which no organism that uses only one of them could satisfy.
@pytest.mark.parametrize(
    "module,alternatives",
    [
        ("tca_cycle", [
            {"malate_dehydrogenase_nad_activity"},
            {"ldh_like_malate_dehydrogenase_nad_activity"},
            {"malate_dehydrogenase_quinone_activity"},
        ]),
        ("lysine_biosynthesis", [
            {"dapD_type1_activity", "argD_dapC_activity", "dapE_activity"},
            {"dapD_type2_activity", "dapC_activity", "dapE_activity"},
            {"dapL1_activity"},
            {"dapL2_activity"},
        ]),
    ],
)
def test_alternative_enzymes_are_alternatives(module, alternatives):
    """Each alternative completes the module alone, and none of them is a gap."""
    circuit = compile_module_file(Path(f"modules/{module}.yaml"))
    swappable = set().union(*alternatives)
    assert swappable <= {a.node_id for a in iter_atoms(circuit)}
    for group in alternatives:
        assert is_satisfied(circuit, lambda a: a.node_id not in swappable or a.node_id in group)
    assert not is_satisfied(circuit, lambda a: a.node_id not in swappable)


def test_lysine_succinylase_route_needs_all_three_enzymes():
    circuit = compile_module_file(Path("modules/lysine_biosynthesis.yaml"))
    dapl = {"dapL1_activity", "dapL2_activity"}
    assert is_satisfied(circuit, lambda a: a.node_id not in dapl)
    assert not is_satisfied(circuit, lambda a: a.node_id not in dapl | {"dapE_activity"})


def _abduction_fixture() -> dict:
    """Fixed three-step circuit; curation additions must not change unit inputs.

    Keep the live methionine module covered by the reconstruction tests above.
    Here each tuple is one alternative route; multi-gene tuples are AND gates.
    """
    steps: list[tuple[str, list[tuple[str, ...]]]] = [
        ("acylation", [("metA",), ("metX",)]),
        ("sulfur_incorporation", [("metB", "metC"), ("metY",), ("metZ",)]),
        ("methylation", [("metE",), ("metH",)]),
    ]
    return {"module": {"id": "abduction_fixture", "parts": [
        {"order": order, "node": {
            "id": step,
            "variant_sets": [{
                "id": f"{step}_alternatives",
                "variants": [
                    {"id": f"{step}_{index}", "annotons": [
                        {"id": symbol, "participant": {"gene": {"preferred_term": symbol}}}
                        for symbol in route
                    ]}
                    for index, route in enumerate(routes)
                ],
            }],
        }}
        for order, (step, routes) in enumerate(steps, 1)
    ]}}


@pytest.mark.parametrize(
    "present,active,classification,gaps",
    [
        # complete pathway, organism known prototroph -> explained
        ({"metA", "metB", "metC", "metE"}, True, "CONSISTENT_ACTIVE", []),
        # autotroph (makes methionine) but no acylation/sulfur candidates -> abduction lead
        ({"metH"}, True, "ABDUCTION_TARGET", ["acylation", "sulfur_incorporation"]),
        # nothing encoded, known auxotroph -> engine correctly predicts the auxotrophy
        (set(), False, "CONSISTENT_INACTIVE", ["acylation", "sulfur_incorporation", "methylation"]),
        # complete pathway but asserted inactive -> overprediction
        ({"metA", "metB", "metC", "metE"}, False, "OVERPREDICTION", []),
    ],
)
def test_abduction_classification(present, active, classification, gaps):
    circuit = compile_module(_abduction_fixture())

    def holds(atom):
        return atom.gene_symbol in present

    ab = abduce(circuit, holds, asserted_active=active)
    assert ab.classification == classification
    assert ab.gap_steps == gaps
    # only abduction targets carry gap-filling hypotheses
    assert bool(ab.hypotheses) == (classification in {"ABDUCTION_TARGET", "OVERPREDICTION"})
    if classification == "ABDUCTION_TARGET":
        # the candidate canonical enzymes that were all absent are reported per gap
        assert ab.gap_candidates["acylation"] == ["metA", "metX"]
        assert ab.gap_candidates["sulfur_incorporation"] == ["metB", "metC", "metY", "metZ"]


KETOLYSIS = Path("modules/ketone_body_oxidation.yaml")


@pytest.mark.skipif(not KETOLYSIS.exists(), reason="module file absent")
def test_ketolysis_structure():
    circuit = compile_module_file(KETOLYSIS)
    assert [step_id(c) for c in circuit.children] == [
        "opt:hydroxybutyrate_import",
        "hydroxybutyrate_oxidation",
        "acetoacetate_activation",
        "acetoacetyl_coa_thiolysis",
    ]
    # optional import x two dehydrogenase lineages (bacterial HbdH, animal BDH1)
    # x two activation routes (SCOT, ATP-dependent ligase)
    assert len(enumerate_routes(circuit)) == 8
    core_symbols = {symbol for atom in core_atoms(circuit) for symbol in atom.gene_symbols}
    # the thiolase is required on every route; the dehydrogenase is a choice of
    # lineage, so neither HbdH nor BDH1 is core on its own
    assert "ACAT1" in core_symbols
    assert not {"BDH1", "HbdH"} & core_symbols


@pytest.mark.skipif(not KETOLYSIS.exists(), reason="module file absent")
@pytest.mark.parametrize(
    "present,active,classification,gaps",
    [
        # ketolytic tissue (heart/brain/...): all enzymes, asserted active
        ({"BDH1", "OXCT1", "ACAT1"}, True, "CONSISTENT_ACTIVE", []),
        # liver: SCOT/OXCT1 absent, and liver genuinely does not oxidise ketones
        ({"BDH1", "ACAT1"}, False, "CONSISTENT_INACTIVE", ["acetoacetate_activation"]),
        # if a tissue truly oxidised ketones yet lacked OXCT1, that is a lead
        ({"BDH1", "ACAT1"}, True, "ABDUCTION_TARGET", ["acetoacetate_activation"]),
    ],
)
def test_ketolysis_abduction(present, active, classification, gaps):
    circuit = compile_module_file(KETOLYSIS)

    def holds(atom):
        return any(symbol in present for symbol in atom.gene_symbols)

    ab = abduce(circuit, holds, asserted_active=active)
    assert ab.classification == classification
    assert ab.gap_steps == gaps
    if classification == "CONSISTENT_INACTIVE":
        # the liver gap pinpoints the activation step; its candidates are SCOT
        # and the ATP-dependent ligases (bacterial Aacs, human AACS)
        assert ab.gap_candidates["acetoacetate_activation"] == ["AACS", "Aacs", "OXCT1"]


def test_family_atom_uses_concrete_representatives():
    circuit = compile_module_file(KETOLYSIS)
    atoms = {atom.node_id: atom for atom in iter_atoms(circuit)}
    # a family with several representatives keeps all of them, first one names it
    ligase = atoms["aacs_ligase_activity"]
    assert ligase.gene_symbol == "Aacs"
    assert ligase.gene_symbols == ("Aacs", "AACS")
    assert ligase.uniprots == ("Q88IC8", "Q86V21")
    # the bacterial and animal dehydrogenases are separate lineage variants,
    # since BDH1 (SDR9C) is not a member of the bacterial IPR011294 family
    assert atoms["hbdh_activity"].gene_symbols == ("HbdH",)
    assert atoms["hbdh_activity"].uniprots == ("Q88IC6",)
    assert atoms["bdh1_activity"].gene_symbols == ("BDH1",)
    assert atoms["bdh1_activity"].uniprots == ("Q02338",)


@pytest.mark.parametrize("representative_label", ["Species B", "B"])
def test_explicit_gene_symbol_takes_precedence_over_family_labels(representative_label):
    """An explicit gene names the candidate; family members still supply accessions."""
    annoton = _annoton("a", "A", "P1")
    annoton["participant"]["family"] = {"representative_members": [
        {"preferred_term": representative_label, "term": {"id": "UniProtKB:P2"}},
    ]}
    circuit = compile_module({"module": {"id": "step", "annotons": [annoton]}})
    atom, = iter_atoms(circuit)
    assert atom.gene_symbols == ("A",)
    assert atom.uniprots == ("P1", "P2")
    ab = abduce(circuit, lambda candidate: False, asserted_active=True)
    assert ab.gap_candidates == {"a": ["A"]}


def test_atom_is_hashable():
    # frozen dataclass -> usable in sets (a regression we want to keep)
    atoms = set(iter_atoms(compile_module(_toy_module())))
    assert len(atoms) == 5
    assert all(isinstance(a, Atom) for a in atoms)


def test_methionine_family_gap_candidates_are_symbols():
    """Exercise the curated family-bearing input that exposed organism tokens."""
    circuit = compile_module_file(METHIONINE)
    result = abduce(circuit, lambda atom: "metH" in atom.gene_symbols, asserted_active=True)
    assert result.classification == "ABDUCTION_TARGET"
    # Every absent candidate for the gap step is reported, across all its routes --
    # the acyl-homoserine enzymes and the direct aspartate-semialdehyde pair alike.
    assert result.gap_candidates["homocysteine_formation"] == [
        "CGS1", "HSK", "MJ0099", "MJ0100", "metA", "metB", "metC", "metX", "metY", "metZ"
    ]


def test_atom_carries_step_function_ids():
    """Annoton function and participant required_function become the atom's activity ids."""
    doc = {"module": {"id": "m", "annotons": [{
        "id": "a",
        "function": {"term": {"id": "GO:0004617"}},
        "participant": {"required_function": {"term": {"id": "GO:0004617"}},
                        "family": {"representative_members": []}},
    }, {"id": "b", "participant": {"gene": {"preferred_term": "B"}}}]}}
    a, b = list(iter_atoms(compile_module(doc)))
    assert a.function_ids == ("GO:0004617",)
    assert b.function_ids == ()


def test_serine_module_steps_have_activities():
    atoms = list(iter_atoms(compile_module_file(MODULES_DIR / "phosphorylated_serine_biosynthesis.yaml")))
    assert [a.function_ids for a in atoms] == [("GO:0004617",), ("GO:0004648",), ("GO:0036424",)]


# --------------------------------------------------------------------------- #
# Grounding: a participant may ground through gene or gene_product            #
# --------------------------------------------------------------------------- #


def test_gene_product_participant_is_grounded():
    """An ANY_WITH_FUNCTION step's exemplar `gene_product` grounds its atom.

    Reading only `participant.gene` left such steps with no symbol and no
    accession, so no genome- or expression-keyed oracle could ever satisfy
    them and their modules were unsatisfiable in every context.
    """
    doc = {"module": {"id": "m", "annotons": [{
        "id": "holin",
        "participant": {
            "selector_type": "ANY_WITH_FUNCTION",
            "required_function": {"term": {"id": "GO:0140911"}},
            "gene_product": {"preferred_term": "t (Bacteriophage T4)",
                             "term": {"id": "UniProtKB:P06808"}},
        },
    }]}}
    (atom,) = list(iter_atoms(compile_module(doc)))
    assert atom.uniprot == "P06808"
    assert atom.gene_symbol == "t"


def test_explicit_gene_takes_precedence_over_gene_product():
    doc = {"module": {"id": "m", "annotons": [{
        "id": "a",
        "participant": {"gene": {"preferred_term": "A", "term": {"id": "UniProtKB:P1"}},
                        "gene_product": {"preferred_term": "B",
                                         "term": {"id": "UniProtKB:P2"}}},
    }]}}
    (atom,) = list(iter_atoms(compile_module(doc)))
    assert (atom.gene_symbol, atom.uniprot) == ("A", "P1")


# --------------------------------------------------------------------------- #
# No curated module may be vacuously satisfiable                              #
# --------------------------------------------------------------------------- #


def _curated_modules() -> list[Path]:
    return sorted(MODULES_DIR.glob("*.yaml"))


@pytest.fixture(scope="session")
def curated_corpus() -> dict[Path, And]:
    """Compile every curated module once; shared by the corpus-wide tests.

    Compiling inlines `module_ref` targets, so doing it per test made the three
    corpus tests re-walk the whole of `modules/` three times over.
    """
    return {path: compile_module_file(path) for path in _curated_modules()}


def test_no_curated_module_is_satisfied_by_an_empty_context(curated_corpus):
    """A module satisfied when nothing holds asserts no requirement at all.

    This happens when every part of a module is marked `optional: true`:
    `compile_module` turns an optional part into OR(filled, empty), so a node
    whose parts are all optional admits the empty route and is vacuously true.
    Alternative mechanisms belong in a `variant_sets`, whose selection requires
    a branch. Caught `phage_single_gene_lysis`, which every genome satisfied,
    including genomes encoding no lysis protein at all.
    """
    vacuous = [
        path.name
        for path, circuit in curated_corpus.items()
        if list(iter_atoms(circuit)) and is_satisfied(circuit, lambda atom: False)
    ]
    assert vacuous == [], (
        "these modules are satisfied by a context in which no step holds: "
        + ", ".join(vacuous)
    )


@pytest.mark.parametrize("principal_executioners,expected", [
    (set(), False),
    ({"casp3_executioner"}, True),
    ({"casp7_executioner"}, True),
    ({"casp3_executioner", "casp7_executioner"}, True),
])
@pytest.mark.parametrize("optional_branches_present", [False, True])
def test_apoptotic_execution_requires_a_principal_executioner(
    curated_corpus, principal_executioners, expected, optional_branches_present,
):
    """Either principal caspase contributes; contextual branches cannot replace both."""
    circuit = curated_corpus[MODULES_DIR / "apoptotic_execution_phase.yaml"]
    principal_ids = {"casp3_executioner", "casp7_executioner"}

    def holds(atom):
        aid = atom.node_id.rsplit("#", 1)[-1]
        if aid in principal_ids:
            return aid in principal_executioners
        return optional_branches_present

    assert is_satisfied(circuit, holds) is expected


# --------------------------------------------------------------------------- #
# Grounding: an ungrounded atom is satisfiable by nothing                     #
# --------------------------------------------------------------------------- #

#: Participant slots `_atom_from_annoton` reads for a symbol or accession. An
#: ungrounded atom whose participant carries a *usable* descriptor in one of
#: these is an engine defect: the grounding was there to be read and was not.
READ_GROUNDING_SLOTS = ("gene", "gene_product", "family", "protein_complex")

#: Slots the engine knowingly does not read, so an atom grounded only through
#: one of them is expected to come out ungrounded until that is fixed.
#: (`protein_complex` used to be listed here. The engine now compiles a complex
#: with ``active_units`` into an AND over one atom per unit, settling the
#: any-of versus all-of question as all-of: a complex needs every subunit.)
#: `ortholog_of`/`homolog_of` name a reference gene rather than the ortholog
#: actually required in context, so grounding on it would assert the presence
#: of the wrong gene. `domain` names a region, not a gene product. A
#: participant with none of these slots, such as a descriptor-less
#: ANY_WITH_FUNCTION step, needs an activity-keyed oracle.
UNREAD_GROUNDING_SLOTS = ("ortholog_of", "homolog_of", "domain")

#: Every entity-grounding slot on `ParticipantSelector`, i.e. those whose range
#: is a Descriptor naming *what plays the role* rather than constraining it
#: (`required_function`, `required_domain` and `taxon` are constraints). Kept
#: as the union of the two tuples above so that adding a slot to the schema and
#: leaving it unread fails the partition test below rather than going silent --
#: which is how `gene_product` was missed in the first place. The partition test
#: recognises a new slot by its Descriptor range, so an entity slot added as a
#: bare `string`/`uriorcurie` would still have to be listed here by hand.
ENTITY_GROUNDING_SLOTS = (*READ_GROUNDING_SLOTS, *UNREAD_GROUNDING_SLOTS)


def _descriptor_is_usable(slot: str, descriptor: dict) -> bool:
    """True when a descriptor actually offers a symbol or a UniProt accession.

    Separates an engine defect (a usable grounding that was dropped) from a
    curation defect (a descriptor too ambiguous to ground, e.g. a label that is
    not symbol-first and carries no accession). Both exist in the corpus.

    Usability is evaluated on whichever descriptor actually holds the
    grounding, which is why `family` reads its `representative_members` rather
    than the family descriptor itself. **Any slot moved into
    `READ_GROUNDING_SLOTS` needs its case added here in the same change.**
    A `protein_complex` descriptor usually carries a non-symbol-first
    `preferred_term` and no `term`, so read as a plain descriptor it would
    evaluate False and every complex with groundable subunits would report as
    "unusable descriptor" instead of as a dropped grounding. Its case therefore
    reads `active_units`, as the engine does.
    """
    if slot == "protein_complex":
        # A complex grounds through its units, each compiled to its own atom and
        # checked under its own id: the per-unit entries `_participant_slots`
        # adds are what guard a dropped unit grounding. A complex with units
        # produces no atom under the annoton id, so this case only classifies
        # the slot (usable when any unit carries a usable read-slot descriptor)
        # for the partition test and for complexes compiled without units.
        return any(
            _descriptor_is_usable(unit_slot, (unit.get("participant") or {})[unit_slot])
            for unit in as_list(descriptor.get("active_units"))
            for unit_slot in ("gene", "gene_product", "family")
            if (unit.get("participant") or {}).get(unit_slot)
        )
    candidates = (
        as_list(descriptor.get("representative_members"))
        if slot == "family"
        else [descriptor]
    )
    # Both predicates are the engine's own (`_symbol_from_gene` defers to
    # `descriptor_symbol`), imported rather than restated: the guard's job is to
    # agree with the engine about what counts as groundable, so a copy of the
    # accession rule that silently stopped matching a broadened one would
    # reclassify a dropped grounding as an unusable descriptor and go quiet --
    # this PR's own bug class, inside the guard against it.
    return any(
        descriptor_symbol(candidate or {}) or _uniprot_from_gene(candidate or {})
        for candidate in candidates
    )


def _participant_slots(document: dict) -> dict[str, dict[str, bool]]:
    """Map each annoton id to the grounding slots it carries, and their usability."""
    slots: dict[str, dict[str, bool]] = {}

    def walk(node: dict) -> None:
        for annoton in as_list(node.get("annotons")):
            participant = annoton.get("participant") or {}
            slots[str(annoton.get("id"))] = {
                slot: _descriptor_is_usable(slot, participant[slot])
                for slot in ENTITY_GROUNDING_SLOTS
                if participant.get(slot)
            }
            # Each active unit compiles to an atom under its own id, named as
            # the engine names a unit without one.
            units = as_list((participant.get("protein_complex") or {}).get("active_units"))
            for index, unit in enumerate(units, start=1):
                unit_participant = unit.get("participant") or {}
                slots[str(unit.get("id") or f"{annoton.get('id', '?')}_unit{index}")] = {
                    slot: _descriptor_is_usable(slot, unit_participant[slot])
                    for slot in ENTITY_GROUNDING_SLOTS
                    if unit_participant.get(slot)
                }
        for part in as_list(node.get("parts")):
            walk(part["node"])
        for variant_set in as_list(node.get("variant_sets")):
            for variant in as_list(variant_set.get("variants")):
                walk(variant)

    walk(document["module"])
    return slots


@pytest.fixture(scope="session")
def curated_slots() -> dict[Path, dict[str, dict[str, bool]]]:
    """Parse each module once for its participants' grounding slots."""
    return {
        path: _participant_slots(yaml.safe_load(path.read_text()))
        for path in _curated_modules()
    }


def test_every_participant_slot_is_classified_read_or_unread(curated_slots):
    """A grounding slot the schema gains must be classified, not ignored.

    `ENTITY_GROUNDING_SLOTS` is the union of the read and unread tuples, so a
    new `ParticipantSelector` descriptor slot (a `paralog_of`, say) that the
    engine does not read is invisible to the guard below until it is listed
    here. This makes the omission itself fail.
    """
    schema = yaml.safe_load(
        (MODULES_DIR.parent / "src/ai_gene_review/schema/gene_review.yaml").read_text()
    )
    attributes = schema["classes"]["ParticipantSelector"]["attributes"]
    entity_slots = {
        slot
        for slot, spec in attributes.items()
        if "Descriptor" in str(spec.get("range", ""))
        and slot not in ("required_function", "required_domain", "taxon")
    }
    overlap = sorted(set(READ_GROUNDING_SLOTS) & set(UNREAD_GROUNDING_SLOTS))
    assert overlap == [], (
        "these slots are listed as both read and unread, so the guard below "
        f"silently treats them as read: {overlap}"
    )
    assert entity_slots == set(ENTITY_GROUNDING_SLOTS), (
        "ParticipantSelector's entity-grounding slots are not all classified; "
        f"unclassified: {sorted(entity_slots - set(ENTITY_GROUNDING_SLOTS))}, "
        f"stale: {sorted(set(ENTITY_GROUNDING_SLOTS) - entity_slots)}"
    )


def test_no_ungrounded_atom_comes_from_a_slot_the_engine_reads(
    curated_corpus, curated_slots
):
    """Guard the direction the empty-context test structurally cannot see.

    An empty context is *meant* to leave a module unsatisfied, so that test
    passes just as happily when an atom is unsatisfiable by construction. This
    is the dual guard, and it is deliberately keyed on the *cause* rather than
    on a total: a count over a growing corpus would fail an unrelated PR that
    merely adds a 195th `PROTEIN_COMPLEX` module, and name the wrong reason.
    Keyed this way it stays quiet for the known-unread slots and fires the day
    a slot the engine does read stops being read -- which is exactly how
    `participant.gene_product` went missing, silently and with no validation
    error.

    Only *usable* descriptors count: one too ambiguous to yield a symbol and
    carrying no accession is a curation defect, not a dropped grounding.
    """
    offenders = []
    for path, circuit in curated_corpus.items():
        slots = curated_slots[path]
        for atom in iter_atoms(circuit):
            if atom.is_grounded:
                continue
            if "#" in atom.node_id:
                # Compiled from a `module_ref`; its own file covers it. Looking
                # the bare id up in the referring document's slot map would
                # report this file for another's atom on an id collision.
                continue
            annoton_id = atom.node_id
            dropped = sorted(
                slot
                for slot, usable in slots.get(annoton_id, {}).items()
                if usable and slot in READ_GROUNDING_SLOTS
            )
            if dropped:
                offenders.append(f"{path.name}:{annoton_id} carries {dropped}")
    assert offenders == [], (
        "these steps are ungrounded although their participant carries a "
        "usable descriptor in a slot the engine reads, so a grounding is being "
        "dropped: " + ", ".join(offenders[:10])
    )


def test_report_corpus_grounding_counts(curated_corpus, capsys):
    """Report, without asserting, how much of the corpus is still ungroundable.

    These are the numbers quoted in PR #5333: they are visibility, not a
    ratchet, because asserting a total over a growing corpus erodes into a
    constant that gets bumped. The invariant that can only improve is the
    cause-keyed test above.
    """
    ungrounded = [
        atom
        for circuit in curated_corpus.values()
        for atom in iter_atoms(circuit)
        if not atom.is_grounded
    ]
    dead = [
        path.name
        for path, circuit in curated_corpus.items()
        if list(iter_atoms(circuit))
        and not is_satisfied(circuit, lambda atom: atom.is_grounded)
    ]
    with capsys.disabled():
        print(
            f"\n  corpus grounding: {len(ungrounded)} ungrounded atoms; "
            f"{len(dead)} of {len(curated_corpus)} modules unsatisfiable in "
            "every context"
        )


# --------------------------------------------------------------------------- #
# Protein complexes compile to an AND over their active units                 #
# --------------------------------------------------------------------------- #

COMPLEX_DOC = {
    "module": {
        "id": "m",
        "parts": [{"node": {"id": "step", "annotons": [{
            "id": "cx",
            "participant": {"protein_complex": {"active_units": [
                {"id": "u1", "participant": {"gene_product": {"term": {"id": "UniProtKB:P11111"}}}},
                {"id": "u2", "participant": {"family": {"term": {"id": "PANTHER:PTHR9"}}}},
            ]}},
        }]}}],
    }
}


@pytest.mark.parametrize(
    "present, expected",
    [
        ({"u1", "u2"}, True),
        ({"u1"}, False),
        ({"u2"}, False),
        (set(), False),
    ],
)
def test_complex_needs_every_active_unit(present, expected):
    """A complex holds only when every active unit holds (all-of, not any-of)."""
    circuit = compile_module(COMPLEX_DOC)
    assert is_satisfied(circuit, lambda atom: atom.node_id in present) is expected


def test_complex_units_are_atoms_and_gaps_name_the_unit():
    """Each unit is its own grounded atom, and a missing unit is the reported gap."""
    circuit = compile_module(COMPLEX_DOC)
    atoms = {atom.node_id: atom for atom in iter_atoms(circuit)}
    assert set(atoms) == {"u1", "u2"}
    assert atoms["u1"].uniprot == "P11111"
    assert atoms["u2"].family_ids == ("PANTHER:PTHR9",)
    gaps = gap_report(circuit, lambda atom: atom.node_id == "u1")
    assert [g.path for g in gaps] == [("step", "cx", "u2")]


def test_complex_without_units_stays_one_atom():
    """A complex that lists no active units keeps compiling to a single atom."""
    doc = {"module": {"id": "m", "parts": [{"node": {"id": "step", "annotons": [
        {"id": "cx", "participant": {"protein_complex": {"preferred_term": "some complex"}}}
    ]}}]}}
    assert [atom.node_id for atom in iter_atoms(compile_module(doc))] == ["cx"]


def test_shared_unit_with_different_functions_stays_two_steps():
    """One subunit in two complexes with different functions is two core steps."""
    unit = {"id": "pop1", "participant": {"gene": {"term": {"id": "UniProtKB:P1"}}}}
    doc = {"module": {"id": "m", "annotons": [
        {"id": "rnase_p", "function": {"term": {"id": "GO:0004526"}},
         "participant": {"protein_complex": {"active_units": [unit]}}},
        {"id": "rnase_mrp", "function": {"term": {"id": "GO:0000171"}},
         "participant": {"protein_complex": {"active_units": [unit]}}}]}}
    circuit = compile_module(doc)
    assert sorted(a.function_ids for a in core_atoms(circuit)) == [("GO:0000171",), ("GO:0004526",)]
    assert [len(route) for route in enumerate_routes(circuit)] == [2]


def test_complex_can_compile_to_one_atom_for_step_level_oracles():
    """``expand_complexes=False`` keeps one atom per complex annoton, under its id.

    Committed audit scripts written before units became atoms expand
    ``active_units`` themselves and key their oracles on the annoton id.
    """
    doc = {"module": {"id": "m", "parts": [{"node": {"id": "step", "annotons": [
        {"id": "cx", "participant": {"protein_complex": {"active_units": [
            {"id": "u1", "participant": {"gene": {"term": {"id": "UniProtKB:P1"}}}},
            {"id": "u2", "participant": {"gene": {"term": {"id": "UniProtKB:P2"}}}}]}}}
    ]}}]}}
    assert [a.node_id for a in iter_atoms(compile_module(doc))] == ["u1", "u2"]
    assert [a.node_id for a in iter_atoms(compile_module(doc, expand_complexes=False))] == ["cx"]


def test_complex_units_carry_their_own_or_the_complex_function():
    """A unit atom carries the unit's own function, else the complex annoton's.

    Function-keyed oracles and REALIZER inference read ``function_ids``, so a
    complex step compiled to units must not lose the function it asserted.
    """
    doc = {"module": {"id": "m", "parts": [{"node": {"id": "step", "annotons": [{
        "id": "cx",
        "function": {"term": {"id": "GO:0005085"}},
        "participant": {"protein_complex": {"active_units": [
            {"id": "u1", "function": {"term": {"id": "GO:0003924"}},
             "participant": {"gene_product": {"term": {"id": "UniProtKB:P11111"}}}},
            {"id": "u2", "participant": {"family": {"term": {"id": "PANTHER:PTHR9"}}}},
        ]}},
    }]}}]}}
    atoms = {atom.node_id: atom for atom in iter_atoms(compile_module(doc))}
    assert atoms["u1"].function_ids == ("GO:0003924",)
    assert atoms["u2"].function_ids == ("GO:0005085",)


def test_atoms_sharing_an_id_share_their_selector(curated_corpus):
    """Atom ids are one namespace for annotons and complex units within a module.

    The same unit id legitimately recurs when one subunit sits in several
    complexes of a module, and route merging, core-atom detection, the organelle
    census and context detectors all key atoms on ``node_id``. That is safe only
    while every atom with a given id names the same participant; two different
    selectors under one id would be read as one step by every consumer that
    keys on the id. Route merging and core detection compare atoms by value,
    so a unit that inherits different functions from two complexes (RNase P
    and MRP subunits) stays two steps there; the key therefore leaves out
    ``function_ids`` and checks only that the id names one participant. It
    includes ``label``, which is part of an atom's value: a shared unit whose
    label differed between two complexes would otherwise stop being merged.
    """
    offenders = []
    for path, circuit in curated_corpus.items():
        selectors: dict[str, set] = {}
        for atom in iter_atoms(circuit):
            key = (atom.label, atom.gene_symbols, atom.uniprots, atom.family_ids, atom.domain_ids)
            selectors.setdefault(atom.node_id, set()).add(key)
        offenders += [f"{path.name}:{node_id}" for node_id, keys in selectors.items() if len(keys) > 1]
    assert offenders == [], "these atom ids name more than one selector: " + ", ".join(offenders[:10])
