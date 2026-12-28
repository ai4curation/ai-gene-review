# FGL1 review notes

## Two rows removed as wrong on the record

- `GO:0005577` fibrinogen complex, TAS, **PMID:8390249** (the HFREP-1 cloning paper). Removed. That paper's
  own abstract says the protein "lacked a platelet-binding site, a cross-linking region and a
  thrombin-sensitive site, which are crucial for fibrin clot formation", and proposes it only as a new
  member of the fibrinogen *family*. The fibrinogen complex is the FGA/FGB/FGG hexamer; FGL1 homodimerises
  with itself. Filed as `WRONG_TERM` / `DELETE_ROW` at `PROBABLE`.
- `GO:0007596` blood coagulation, IEA from InterPro `IPR037579` (FIB_ANG-like). Removed, with a `WRONG_TERM`
  defect against InterPro: the signature spans fibrinogen- and angiopoietin-like proteins that mostly do not
  clot, and FGL1 specifically cannot.

Both rest on the cited record itself rather than on a reading of unavailable full text, so they are
`PROBABLE` rather than `CONFIRMED`.

## NEW row

`GO:0008083` growth factor activity (IDA, PMID:19880967). GOA records the hepatocyte proliferation process
but no molecular function for the hepatokine activity, which left the second core function without a term.
The receptor is unknown, which the term does not require; it is raised in `suggested_questions`.

## Plasma membrane row

`GO:0005886` `is_active_in` (IDA, PMID:40101708) is modified to `GO:0009897` external side of plasma
membrane. FGL1 is secreted and has no anchor of its own, but the paper's abstract reports that
membrane-bound, not soluble, FGL1 triggers LAG3 ubiquitination; a membrane-bound ligand engaging a receptor
on another cell sits on the outer leaflet, so the row's own evidence resolves the side. The abstract does not
say how the membrane-bound form was tethered, so the replacement is not a core location; the core location
stays extracellular region.

## Not checked

PANTHER data is unreachable here (`just phylo` fails), so no node placement was checked for the four IBA
rows; the extracellular matrix row is kept as non-core rather than overruled.
