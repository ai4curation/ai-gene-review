# FOXRED2/ERFAD: does the sequence carry flavin-dependent halogenase signatures?

## Question

FOXRED2/ERFAD is placed by PANTHER in family PTHR43539, named "FLAVIN-BINDING
MONOOXYGENASE-LIKE PROTEIN", whose other subfamilies are flavin-containing
monooxygenases and plant YUCCA indole-3-pyruvate monooxygenases. GOA carries an
IBA row asserting `GO:0004497` monooxygenase activity on that basis.

Flavin-dependent halogenases (FDHs) are structurally close relatives of flavin
monooxygenases, so for any member of such a family the question "halogenase or
monooxygenase?" is settled by specific sequence features, not by overall fold.
This analysis asks whether the FOXRED2 sequence carries the group-A FDH
signature.

The question is prompted by an external, non-peer-reviewed conjecture
(<https://conjectures.claude.com/genome-gazing/292>) proposing that ERFAD
brominates tryptophan at C6 and is a source of human blood 6-bromotryptophan.
That conjecture is not evidence and is not used as such anywhere in this
review; this analysis is one checkable consequence of it.

## Method

`halogenase_motifs.py` (standard library only) reads the FOXRED2 sequence from
the gene's committed UniProt flat file and scans for:

- canonical `GxGxxG` dinucleotide-binding (Rossmann) motifs, shared by FDHs and
  flavin monooxygenases alike;
- the `WxWxIP` motif, which in group-A FDHs of the PrnA/RebH/Thal/PyrH type sits
  roughly 90 residues after the FAD-binding motif, packs against the
  isoalloxazine ring, occupies the position where monooxygenases bind substrate,
  and is the accepted discriminator between the two families (Dong et al. 2005,
  Science 309:2216-2219; Yeh et al. 2007, PNAS 104:3960-3965);
- a relaxed `WxW`, to show whether a strict miss is a near miss.

**Positive controls.** Two experimentally characterised tryptophan
7-halogenases, RebH (`UniProtKB:Q8KHZ8`) and PrnA (`UniProtKB:P95480`), are
scanned on every run, and the script reports whether the scan detected the motif
in them. This is not decoration. The first version of this script used the regex
`W.W..IP`, taking "WxWxIP" to mean two variable residues before `IP`; it
reported a clean, confident absence in FOXRED2 **and in both known halogenases**,
because the real motif is `WTWKIP` with a single variable residue. Without the
controls that false negative would have been indistinguishable from a finding.

Reproduce with:

```bash
python genes/human/FOXRED2/FOXRED2-bioinformatics/halogenase_motifs.py
```

## Results

| Protein | Length | `GxGxxG` | `WxWxIP` | `WxW` |
|---|---|---|---|---|
| Q8IWF2 FOXRED2/ERFAD (human) | 684 aa | 1, at 37 (`GAGPAG`) | **absent** | **absent** |
| Q8KHZ8 RebH (control) | 530 aa | 1, at 12 | present, at 282 (`WTWKIP`) | at 282 |
| P95480 PrnA (control) | 538 aa | 1, at 12 | present, at 272 (`WTWKIP`) | at 272 |

Controls detected the motif, so the scan works.

FOXRED2 carries the expected N-terminal FAD-binding Rossmann motif at residue 37
(`GAGPAG`), consistent with its demonstrated FAD binding. It carries no
`WxWxIP`. The miss is not marginal: the relaxed `WxW` pattern does not occur
anywhere in the 684-residue sequence. FOXRED2 has only 10 tryptophans in total
(positions 10, 99, 158, 251, 341, 422, 524, 552, 571, 632), none of them in the
`WxW` arrangement.

## Interpretation

FOXRED2/ERFAD is not a group-A flavin-dependent halogenase of the PrnA/RebH
type. The sequence lacks the family's diagnostic motif entirely.

## Limitations

- A missing `WxWxIP` excludes the canonical group-A FDH architecture. It does not
  exclude every halogenating chemistry: variant and non-canonical halogenases
  exist, and a flavoprotein could in principle supply reduced flavin or peroxide
  to a separate halogenating activity without itself being a halogenase. The
  conjecture that prompted this check raises exactly that alternative.
- This is a motif scan, not a structural or biochemical test. It says nothing
  about what FOXRED2 does catalyse.
- The single `GxGxxG` hit does not by itself settle whether FOXRED2 binds NAD(P)H;
  the regex reports only canonical matches, and the primary literature
  (PMID:19706418) states that NADPH use could not be determined experimentally.
- The controls establish that the scan can return a positive for group-A FDHs.
  They do not establish sensitivity to more distant halogenase families.

**Update, 2026-12-19.** That last limitation turned out to be the decisive one, so
the negative result above should not be read as evidence against halogenase
activity. PMID:41506867 characterises OroF (GenBank `YHI42577.1`), a sponge
protein of this same ERFAD family at 43% identity to human ERFAD, as an
FAD-dependent pyrrole dibrominase, and reports that it "shows no structural
similarity with known FAD-dependent halogenases and lacks the conserved
halide-binding motifs characteristic of this enzyme class". Scanning OroF with
this same script confirms it: a demonstrated FAD-dependent halogenase carries no
`WxWxIP` and no `WxW` at all, exactly like FOXRED2. The group-A test therefore
cannot detect this family's halogenase, and a negative here is uninformative
rather than contrary evidence. See
`genes/AMPQE/A0A1X7V7N8/A0A1X7V7N8-bioinformatics/RESULTS.md` for the four-way
comparison. The conclusion that FOXRED2 is not a *group-A* FDH stands; the
broader inference drawn from it in this gene's notes has been withdrawn.
