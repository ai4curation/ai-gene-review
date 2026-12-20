# DCN literature notes

## Mechanobiology Batch E pass - 2026-11-29

DCN fits Batch E as an extracellular-matrix mechanics modifier, not as a direct
sensor of stretch, shear, membrane tension, or substrate stiffness. Its direct
mechanism is binding to collagen fibrils through the decorin core protein,
thereby constraining lateral fibril fusion, fibril diameter, and fibril spacing
in load-bearing matrices.

The Dcn knockout skin and tendon phenotype ties that molecular role to tissue
mechanics: the primary mouse knockout paper reports [PMID:9024701, ABSTRACT,
"Decorin is a member of the expanding group of widely distributed small
leucine-rich proteoglycans that are expected to play important functions in
tissue assembly."] The same abstract reports [PMID:9024701, ABSTRACT, "mice
harboring a targeted disruption of the decorin gene are viable but have fragile
skin with markedly reduced tensile strength."] Ultrastructurally, loss of
decorin caused coarse, irregular collagen fibrils, and the authors concluded
[PMID:9024701, ABSTRACT, "The data indicate uncontrolled lateral fusion of
collagen fibrils in the decorindeficient mice and provide an explanation for the
reduced tensile strength of the skin."]

That evidence supports the existing `GO:0030199` collagen fibril organization
proposal and the collagen-binding core. It does not support adding `response to
mechanical stimulus`, because the paper tests the mechanical consequence of a
changed matrix architecture rather than DCN detecting a mechanical input and
initiating a sensory response.

DCN also fits the TGF-beta / SMAD fibrotic-remodeling axis in the project plan by
binding TGF-beta isoforms in the extracellular matrix. The human-core-protein
binding paper reports [PMID:8093006, ABSTRACT, "The proteoglycan core proteins,
expressed from human cDNAs as fusion proteins with Escherichia coli
maltose-binding protein, each bound TGF-beta 1."] Its abstract also places that
biochemistry upstream of receptor competition and ECM sequestration: [PMID:8093006,
ABSTRACT, "They may regulate TGF-beta activities by sequestering TGF-beta into
extracellular matrix."] That supports the existing TGF-beta binding and negative
regulation rows, again as matrix growth-factor buffering rather than as a primary
mechanical sensor.

The local Batch E chain is altered DCN abundance or loss -> altered collagen
fibril architecture and TGF-beta availability in the ECM -> changed matrix
tensile properties plus fibrotic signaling tone -> tissue fragility or
fibrosis-linked remodeling phenotypes.

## Mature tendon and collagen fibril diameter

Beach et al. induced decorin or biglycan knockdown separately in mature mice and compared the patellar tendons with wild-type controls. Fibril diameter increased in both knockdown groups. The mechanical readouts distinguished the two groups [PMID:35171523 "knockdown of decorin resulted in minor alterations to tendon structure and no changes to mechanics"]. The reductions in insertion modulus and maximum stress occurred after biglycan knockdown. The adult tendon experiment supports a role for decorin in fibril organization and limits how far the tensile-strength result from constitutive knockout skin can be generalized. The authors also caution that pre-existing decorin protein could persist over the 30-day observation period.
