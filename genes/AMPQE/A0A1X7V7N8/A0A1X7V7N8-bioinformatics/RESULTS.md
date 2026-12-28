# ERFAD family (PTHR43539:SF23): which claims can the sequence bear?

## Question

*Amphimedon queenslandica* `A0A1X7V7N8` carries four GO annotations and nothing
else: monooxygenase activity, FAD binding, ERAD and ER lumen, **all four IEA from
a single TreeGrafter propagation** (`GO_REF:0000118`, node PTN000545585). There is
no experimental work on this protein, and the UniProt name itself is machine
generated (`ECO:0008006|Google:ProtNLM`). This analysis asks which of the four
claims the sequence can support, by comparing the sponge protein with the only
characterised member of its family and with a member whose chemistry is known.

Proteins compared, all in PANTHER `PTHR43539` with Pfam `PF13738`:

| Protein | Source | What is known |
|---|---|---|
| `A0A1X7V7N8` | *A. queenslandica*, UniProt | the reviewed gene; no experimental data |
| `Q8IWF2` FOXRED2/ERFAD | human, UniProt | ER-luminal, binds FAD (IDA); reaction unknown |
| `YHI42577.1` OroF | *Axinella corrugata*, GenBank `PX316405` | **demonstrated FAD-dependent pyrrole dibrominase** |
| `YHI42576.1` g31552 | *A. corrugata*, GenBank `PX316405` | second ERFAD-like paralog in the same cluster |

## Method

`erfad_family_motifs.py` (standard library only) scans for:

- canonical `GxGxxG` dinucleotide-binding (Rossmann) motifs;
- the C-terminal ER-retention signal, PROSITE **PS00014** (`ER_TARGET`), pattern
  `[KRHQSA]-[DENQ]-E-L` anchored at the extreme C-terminus. ER-lumen *residence*
  requires retention; a signal peptide on its own gives only transit through the ER;
- `WxWxIP`, the group-A flavin-dependent halogenase (PrnA/RebH) discriminator.

**Positive controls.** RebH (`Q8KHZ8`) and PrnA (`P95480`) are scanned for `WxWxIP`
on every run and the result is asserted, so a broken regex cannot produce a silent
false negative — which is exactly what happened to an earlier version of the sibling
FOXRED2 scan.

```bash
python genes/AMPQE/A0A1X7V7N8/A0A1X7V7N8-bioinformatics/erfad_family_motifs.py
```

## Results

| Protein | Length | `GxGxxG` | PS00014 ER retention | `WxWxIP` |
|---|---|---|---|---|
| `A0A1X7V7N8` *A. queenslandica* | 618 | 27, 205 | **absent** | absent |
| `Q8IWF2` FOXRED2 human | 684 | 37 | **KEEL** | absent |
| `YHI42577.1` OroF | 621 | 32, 211 | **absent** | absent |
| `YHI42576.1` g31552 | 694 | 36, 215 | **absent** | absent |
| `Q8KHZ8` RebH (control) | 530 | 12 | absent | present at 282 |
| `P95480` PrnA (control) | 538 | 12 | absent | present at 272 |

Controls detected the motif, so the scan works.

## Interpretation

**1. The `WxWxIP` test cannot detect this family's halogenase, so a negative result
is uninformative here.** OroF brominates pyrrole-2-carboxylic acid with FAD, NADPH
and bromide, and it carries no `WxWxIP` and no `WxW` at all. A demonstrated
FAD-dependent halogenase therefore fails the group-A test exactly as FOXRED2 and the
sponge protein do. Whatever chemistry this family uses, it is not group-A
architecture, which is consistent with the primary report that OroF "shows no
structural similarity with known FAD-dependent halogenases".

**2. ER-lumen residence is not supported for the sponge protein.** `A0A1X7V7N8` has a
predicted signal peptide (SignalP, residues 1-20) so it enters the secretory pathway,
but it lacks the C-terminal retention signal. Human FOXRED2 is the only protein here
that carries it (`KEEL`, PROSITE `PS00014`, UniProt `FT MOTIF 681..684` "Prevents
secretion from ER"). Both *Axinella* proteins lack it too. The propagated
`located_in endoplasmic reticulum lumen` row rests on transit, not residence.

**3. FAD binding is the one claim the sequence does support.** The N-terminal
Rossmann motif is present in all four family members at a consistent position
(27-37), and FAD binding is experimentally demonstrated for the human member.

**4. The sponge proteins carry a second canonical Rossmann motif that human FOXRED2
lacks** (205, 211, 215 versus none). This is suggestive rather than decisive: the
primary FOXRED2 paper's in silico analysis argued that ERFAD uses both FAD and NADPH,
so a non-canonical second site in FOXRED2 is not excluded by a regex that reports only
canonical matches.

## Limitations

- Motif scans, not structural or biochemical tests. Nothing here establishes what any
  of these proteins catalyses.
- A missing `WxWxIP` excludes group-A FDH architecture only. Result 1 shows that this
  is precisely why the absence cannot be read as evidence against halogenase activity
  in this family.
- The absence of a retention motif in `A0A1X7V7N8` is read off an automated gene model
  (`PE 4: Predicted`, from the 2010 *A. queenslandica* genome). A truncated or
  mispredicted C-terminus would produce the same result, so result 2 is suggestive
  rather than proven. That two independent *Axinella* proteins from a separate,
  manually curated deposit also lack it makes a shared gene-model artefact less likely,
  but does not exclude one.
- Sequence similarity to OroF does not transfer its activity to any other member. The
  oro cluster is a secondary-metabolite pathway; the comparison bounds what sequence
  features can discriminate, and says nothing about what the sponge protein does.
