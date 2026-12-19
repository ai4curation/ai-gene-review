# SRL (sarcalumenin): is the long-form cassette exon in frame in GRCh38?

Analysis date: 2026-12-19. All numbers below are produced by the scripts in this
folder from records cached in `data/`; nothing is hardcoded.

| script | what it does |
|---|---|
| `fetch_data.py` | downloads GRCh38 exon sequence, the Ensembl transcript models and the UniProt isoform sequences into `data/` |
| `frame_analysis.py` | builds and translates the long-form CDS under four splice/allele combinations; writes `frame_analysis.json` |
| `comparative_alleles.py` | reads the Ensembl Compara EPO primate alignment at the three sites where GRCh38 and UniProt's long form disagree; writes `comparative_alleles.json` |
| `gdomain_motifs.py` | reads the G-domain motif coordinates and topology features out of `../SRL-uniprot.txt` and prints the residues present at them |

Reproduce with:

```bash
python3 -I fetch_data.py
python3 -I frame_analysis.py --json frame_analysis.json
python3 -I comparative_alleles.py --json comparative_alleles.json
python3 -I gdomain_motifs.py
```

## Gene structure

*SRL* (ENSG00000185739) is on the minus strand of chr16p13.3. Sarcalumenin's two
long-known products come from one gene by alternative splicing of a single large
cassette exon (Leberer et al. 1989, PMID:2762314):

* **short form** — exon 1 spliced straight to exon 3; 473 aa; UniProt Q86TD4-2,
  which is the *displayed* sequence of the entry and is MANE Select
  (ENST00000399609 / NM_001098814.2 / CCDS42113.1). This is the historical
  "53-kDa glycoprotein".
* **long form** — exon 1, then the cassette exon at chr16:4,206,727-4,208,104,
  then exon 3; 932 aa; UniProt Q86TD4-1, a **non-displayed** isoform whose
  sequence rests on curator inference (`VSP_060763`, `ECO:0000305`). This is
  sarcalumenin proper, the "160-kDa glycoprotein", whose 459-residue insert is
  the acidic Ca²⁺-binding domain (26.8% Asp+Glu).

`frame_analysis.py` confirms the exon arithmetic: exon 1 is 74 bp with a 13 bp
5′ UTR, so it contributes exactly 20 codons (the signal peptide), and the
downstream exons contribute the 453 residues shared with the short form.

## The reference allele puts the cassette exon out of frame

The cassette exon is **1378 bp** in GRCh38, which is **not** a multiple of three
(1378 mod 3 = 1). Splicing it in therefore shifts the reading frame.
rs58255304 is a C homopolymer at chr16:4,206,755-4,206,759 inside that exon,
28 bp from its 3′ (donor) end; dbSNP gives REF = CCCCC with deletion alleles
CCCC and CCC. Deleting one C makes the exon **1377 bp = 459 codons exactly**.

Translating the long-form CDS built from GRCh38 under each alternative:

| model | cassette | length | product | matches UniProt | keeps the 453-aa C-terminal domain |
|---|---|---|---|---|---|
| short form (exon skipped) | — | 4201 nt | **473 aa** | **Q86TD4-2 exactly** | yes |
| long form, reference allele | 1378 bp (mod 3 = 1) | 5579 nt | **486 aa** | none | **no** |
| long form, 1 bp deleted | 1377 bp (mod 3 = 0) | 5578 nt | **932 aa** | 2 residues off (below) | yes |
| long form, donor at 4,206,953 | 1152 bp (mod 3 = 0) | 5353 nt | 857 aa | none | yes |
| long form, donor at 4,206,989 | 1116 bp (mod 3 = 0) | 5317 nt | 845 aa | none | yes |

The short-form control reproduces Q86TD4-2 residue for residue, so the exon
assembly and translation are correct.

**Only the deletion allele encodes the full-length long form.** On the reference
allele the frame holds for the first 470 residues — nearly the whole acidic
domain — and then runs into a stop 16 residues later, giving a 486-aa product
(`...EGESHHCCPGRDGGCK`) that has lost the **entire 453-residue C-terminal
domain**, i.e. everything the short form consists of, including the
dynamin-type G domain.

Independent corroboration from the annotation pipelines:

* Ensembl's two transcripts that splice in the full 1378-bp exon
  (ENST00000572111, ENST00001030358) are classified **nonsense_mediated_decay**
  and their translations are **486 aa** — the same length this analysis computes
  for the reference allele.
* Ensembl's *protein-coding* long-form transcripts all avoid the homopolymer by
  using an alternative 5′ donor 226 or 262 nt upstream: ENST00000990818 /
  ENST00000967600 / ENST00001030351 (donor 4,206,953) translate to **857 aa**
  and ENST00001030349 (donor 4,206,989) to **845 aa** — again exactly the
  lengths computed here.
* **No RefSeq or Ensembl transcript represents the 932-aa form.** Every RefSeq
  for the locus is a short form (NP_001092284.1) or an N-terminally truncated
  isoform 3 (NP_001310596.1, NP_001310597.1). UniProt's Q86TD4-1 is the only
  database record of the full-length protein.
* UniProt flags the one long-form cDNA clone in the entry,
  CAD89901.1 (EMBL AL831973), as `ALT_FRAME` with
  `SEQUENCE CAUTION ... Type=Frameshift`.

## UniProt's long form sits on the non-reference haplotype

The computed 932-aa deletion-allele product differs from Q86TD4-1 at exactly
**two** residues, and both are common coding polymorphisms in the cassette exon:

| protein position | GRCh38 | Q86TD4-1 | variant | gnomAD v4 genome AF of the UniProt allele |
|---|---|---|---|---|
| 294 | Asn | Ser | rs9924822 chr16:4,207,285 T>C | 0.543 |
| 296 | Ser | Ala | rs9922726 chr16:4,207,280 A>C | 0.610 |

So UniProt's long-form isoform corresponds to a haplotype carrying the
non-reference allele at all three sites — the deletion at rs58255304 plus
rs9924822-C and rs9922726-C. At each site that non-reference allele is the
**major** allele in gnomAD v4: the rs58255304 deletion allele has genome
AF = 0.545 (AN = 151,968; 24,102 homozygotes), so the frame-disrupting reference
allele is the *minor* allele at roughly 45%, and about a fifth of people are
homozygous for it.

## The reference allele is also the derived allele

`comparative_alleles.py` reads the Ensembl Compara EPO primate alignment at the
three sites. At the homopolymer, human GRCh38 has **5 C**; **all 18 other rows**
— bonobo, chimpanzee, gorilla, orangutan, gibbon, vervet, both macaques, mouse
lemur, and every reconstructed ancestral node including the human-chimp ancestor
— have **4 C**. The human reference base is likewise the minority state at
chr16:4,207,280 (A vs C in 15/16 other rows) and at chr16:4,207,285 (T vs C in
11/16).

This matches the rabbit ortholog, where the equivalent insert was cloned and
reported as an **in-frame insertion of 1308 nucleotides** encoding a 436-residue
acidic insert (Leberer et al. 1989, PMID:2762314).

## The dynamin-type G domain, and why luminal topology matters

`gdomain_motifs.py` reads the G-motif coordinates out of
`../SRL-uniprot.txt` and prints the residues present at them. The motifs the
InterPro2GO GTP-binding mapping (IPR030381) rests on are **intact** in the
473-aa shared C-terminal domain:

| motif | positions | residues | consensus |
|---|---|---|---|
| G1 (P-loop / Walker A) | 100-107 | `GPWSVGKS` | matches GxxxxGK[ST] |
| G3 (switch II) | 190-193 | `DTPG` | matches DxxG |
| G4 (guanine specificity) | 255-258 | `NKAD` | matches N[KQ]xD |

So the domain assignment is not a mis-call. What argues against GTP binding being
this protein's function is **topology**, not sequence: the same record gives a
20-residue signal peptide and two N-glycosylation sites whose sequons the script
confirms (Asn281 `NVT`, Asn389 `NVS`). N-linked glycosylation happens only on the
luminal face of the ER/SR, and cytosolic GTP does not reach the SR lumen. No
nucleotide binding by sarcalumenin has ever been assayed; the 2023 review calls
these motifs "presumed" (PMID:36899851).

## Caveats

* rs58255304 is a **1-bp indel in a homopolymer**, the class of variant that
  short-read sequencing and assembly call least reliably. The direction of the
  comparison (reference = 5 C, everything else = 4 C) is exactly what a
  single-base assembly artefact would also look like, and the primate alignment
  cannot distinguish a real derived insertion in the human lineage from an error
  in GRCh38 itself. Either way the conclusion for curation is the same: the
  reference sequence does not encode the long form and the common human allele
  does.
* GRCh38 carries the minor allele at all three sites, which is unusual but not
  by itself evidence of assembly error — the reference is a mosaic of donor
  haplotypes.
* The 857-aa and 845-aa alternative-donor products are *in frame* and keep both
  domains, so they are plausible real proteins; this analysis cannot say which
  of 932 / 857 / 845 predominates in muscle. Via Open Targets, rs58255304 is the
  lead variant of the GTEx v10 skeletal-muscle LeafCutter sQTL for the
  distal-donor junction chr16:4,204,634-4,206,727 (beta +1.20 for the deletion
  allele, p = 1.6 x 10^-254) and of the exon-level QTL for the cassette exon
  itself (beta +0.60, p = 1.3 x 10^-126); the proximal-donor junction
  chr16:4,204,634-4,206,953 is an sQTL in the FUSION muscle data whose lead is
  the tightly linked rs9924822 (beta -0.82 for the C allele, p = 8.1 x 10^-31).
  The deletion allele therefore favours the distal, full-length donor. These are
  catalogue records, not re-analyses performed here.
* No mass-spectrometry evidence was examined here for which long-form protein is
  actually present in human muscle.

## Files

* `frame_analysis.json` — per-model CDS and protein lengths, UniProt matches
* `comparative_alleles.json` — per-species states at the three sites
* `data/` — cached Ensembl and UniProt records (not edited by hand)
