# GDF10 (human) curation notes

UniProt: P55107 (GDF10_HUMAN). HGNC:4215. Gene synonym BMP3B. 478 aa precursor;
signal peptide 1-33, prodomain 34-368, mature chain 369-478 (PRO_0000033845).
Secreted; cystine-knot TGF-beta family fold (Pfam PF00019 TGF_beta; PANTHER
PTHR11848:SF145 GROWTH/DIFFERENTIATION FACTOR 10; PIRSF BMP3/GDF10).

## What GDF10 is

GDF10 (growth/differentiation factor 10), also called BMP-3b, is a secreted,
disulfide-linked dimeric ligand of the TGF-beta superfamily. In the mature
C-terminal domain it is ~83% identical to BMP-3 and, like BMP-3, forms a
divergent subgroup distinct from the osteogenic BMPs
[source: PMID:8679252 "In the mature carboxy-terminal domain GDF-10 is more homologous to BMP-3 (83% amino acid sequence identity) than to any other previously identified TGF-beta family member"].
It is expressed in femur, brain, lung, skeletal muscle, pancreas and testis
[source: PMID:8670277 "human BMP-3b transcripts were detected primarily in femur, brain, lung, skeletal muscle, pancreas and testis"],
and in mouse in uterus, adipose tissue and brain [PMID:8679252].

## It is an atypical, antagonistic BMP that signals via Smad2/3, not Smad1/5/8

The defining functional feature of GDF10/BMP-3b is that, unlike the osteogenic
BMPs, it activates the activin/TGF-beta (Smad2/3) branch and antagonises
canonical BMP (Smad1/5/8) signalling.

- In mouse C2C12 cells, BMP-3b activated activin/TGF-beta-responsive promoters
  and Smad2/3, failed to activate Smad1/5/8, and inhibited BMP-2-induced
  osteoblast markers (Runx2, osteocalcin, type-1 collagen) and Id-1
  [source: PMID:22155034 "BMP-3b directly activated Smad2/3 phosphorylation and activin/TGF-β target gene PAI-1 mRNA expression"],
  [source: PMID:22155034 "BMP-3b suppressed the expression of osteoblastic markers including Runx2, osteocalcin and type-1 collagen induced by BMP-2, -4, -6 and -7"].
  Its functional receptors were a combination of ALK-4 and ActRIIA, acting
  through receptors other than the BMP type I receptors ALK-2/-3/-6
  [source: PMID:22155034 "the activity of BMP-3b was functionally facilitated by a combination of ALK-4 and ActRIIA"],
  [source: PMID:22155034 "these BMP-3b effects were mediated via receptors other than ALK-2, -3 and -6"].
  Conclusion: "BMP-3b plays an inhibitory role in the process of osteoblast
  differentiation, in which BMP-3b and BMP-2 are mutually antagonistic"
  [source: PMID:22155034 "BMP-3b plays an inhibitory role in the process of osteoblast differentiation, in which BMP-3b and BMP-2 are mutually antagonistic"].
- Independently, in neurons GDF10 was shown to "signal through TGFβ receptors
  (TGFβR)" and, "Unlike other GDFs, GDF10 signals through TGFβRI and RII and
  downstream transcription factors Smad2/3, and not BMPRI/II and Smad1/5"
  [source: PMID:26502261 "Unlike other GDFs, GDF10 signals through TGFβRI and RII and downstream transcription factors Smad2/3, and not BMPRI/II"].

So the core molecular identity is a **secreted TGF-beta-family cytokine /
receptor ligand that drives TGF-beta-receptor (Smad2/3) signalling**. GO's
preferred MF for TGF-beta-superfamily ligands is cytokine activity (GO:0005125),
asserted as IBA (family-wide) and IC (PMID:22155034); this is the core function
for the batch (LIGANDS_IN_SIGNALING).

## Post-stroke axonal sprouting / neural repair (not yet in GOA)

GDF10 is strongly induced in peri-infarct cortical neurons after stroke in mouse,
non-human primate and human, and is a secreted paracrine signal that initiates
axonal sprouting and functional recovery
[source: PMID:26502261 "GDF10 is a stroke-induced signal for axonal sprouting and functional recovery"],
[source: PMID:26502261 "GDF10 promotes axonal outgrowth in vitro in mouse, rat and human neurons through TGFβRI and TGFβRII signaling"].
It acts through TGFβRI/II -> Smad2/3, downregulates PTEN and upregulates PI3K
signalling, and induces axon-guidance molecules
[source: PMID:26502261 "GDF10 downregulated PTEN, upregulated PI3 kinase signaling and induced specific axonal guidance molecules"].
Localisation after stroke is extracellular, "as expected of a secreted protein"
[source: PMID:26502261 "is seen in the extracellular matrix, as expected of a secreted protein in the peri-infarct cortex"].

Participation-test note (CLAUDE.md "Do not add what curators deliberately declined
to add"): GDF10 is the secreted signal; the neurons perform the axon
outgrowth/sprouting. The ligand does not itself extend the axon. I therefore do
NOT add a NEW process annotation (axonogenesis / regeneration) on GDF10; this
important role is captured as the cytokine/ligand activity initiating TGF-beta
receptor signalling, and is recorded here and in suggested_questions as a
curation/knowledge item for the coordinator. (EPO was separately shown to promote
axonal sprouting partly by upregulating GDF10, PMID:31381959 — context only.)

## Other roles

- **Adipogenesis**: UniProt (from mouse ortholog P97737) states GDF10 "Plays an
  inhibitory role in the process of adipogenesis"; GDF10 mRNA is abundant in
  adipose tissue [PMID:8679252]. Captured by the fat cell differentiation IEA
  (GO:0045444), kept non-core.
- **Skeletal / osteogenesis**: expressed in bone; early work framed it as
  bone-morphogenetic/skeletal (naming papers). The mechanistically supported role
  is inhibitory (negative regulation of ossification, GO:0030279 IDA). The
  skeletal-system-development rows are kept non-core (developmental context).

## IBA / phylogeny (GDF10-phylo.yaml, PANTHER 19.0, PTHR11848)

- GDF10 = leaf PTN002483803, subfamily PTHR11848:SF145, in the Euteleostomi
  GDF10/BMP3B clade under node PTN002626375.
- GO:0005125 cytokine activity, GO:0005576 extracellular region, GO:0007178
  ser/thr-kinase-receptor signalling: all IBD at the family root PTN000218063;
  GDF10 is inside the seed clade (target_in_seed_clade: true). Sound family-wide
  terms -> ACCEPT.
- **GO:0045669 positive regulation of osteoblast differentiation (IBA)**: IBD node
  PTN002626375 (Euteleostomi), single seed RGD:621512 = rat Gdf10/Bmp3b ortholog
  (P55108, a one-to-one ortholog of human GDF10). This directly contradicts the
  mechanistically-characterised INHIBITORY role of GDF10 on osteoblast
  differentiation (PMID:22155034: Smad2/3 activation, antagonism of BMP-induced
  osteoblast markers; no Smad1/5/8 activation). Because the seed is a true
  ortholog (an adverse fact for overruling) but the *direction* conflicts with
  direct experimental evidence on the gene, I MARK_AS_OVER_ANNOTATED (not REMOVE)
  and flag a possible direction defect on the rat ortholog's source annotation to
  the coordinator. I have not read the rat annotation's primary source, so I do
  not assert a confirmed wrong-direction source defect.

## Action summary

- ACCEPT: GO:0005125 cytokine activity (IBA, IC); GO:0005576 extracellular region
  (IBA is_active_in, IEA, ISS); GO:0007178 ser/thr-kinase-receptor signalling
  (IBA); GO:0007179 TGF-beta receptor signaling pathway (TAS); GO:0030279 negative
  regulation of ossification (IDA, IEA).
- MODIFY -> GO:0005125 cytokine activity: GO:0008083 growth factor activity (IEA,
  TAS). GDF10 is an inhibitory/antagonistic ligand with no specific
  growth-factor (mitogen) evidence; the InterPro/legacy mapping reflects the
  generic TGF-beta C-terminal domain, and GO:0008083 ("stimulates a cell to grow
  or proliferate") is the wrong sibling. Lateral correction to the GO-preferred
  cytokine activity (already ACCEPTed on the gene).
- KEEP_AS_NON_CORE: GO:0001501 skeletal system development (IEA, TAS);
  GO:0001649 osteoblast differentiation (IEA); GO:0031012 extracellular matrix
  (HDA); GO:0045444 fat cell differentiation (IEA).
- MARK_AS_OVER_ANNOTATED: GO:0045669 positive regulation of osteoblast
  differentiation (IBA) — see phylo note.

## PubMed queries run
- "GDF10 stroke axonal sprouting" -> PMID:26502261 (Li 2015 Nat Neurosci, cached),
  31381959 (EPO/GDF10), 26874223 (review), 26718278 (news).
- "GDF10 BMP3b adipogenesis TGF-beta" -> PMID:22155034 (cached).
