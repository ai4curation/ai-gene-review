# HWP1 notes

HWP1 is reviewed in UniProt as P46593 (`HWP1_CANAL`). The fetched Swiss-Prot
record has no `DR   PANTHER` entry, so this review has no PAINT/IBA assertions
to adjudicate; the GOA seed is built from CGD experimental rows plus one
UniProtKB-SubCell membrane projection and one ARBA cell-wall projection.

## Literature synthesis

- Staab, Bradway, Fidel and Sundstrom 1999 established the host-adhesion model
  for Hwp1: the abstract describes Hwp1 as "A hypha-specific surface protein"
  that "serve[s] as a substrate for mammalian transglutaminases" and reports
  that C. albicans strains lacking Hwp1 could not make stable attachments to
  human buccal epithelial cells. This supports adhesion to host epithelial
  surfaces, not the `GO:0044652` endothelial-cell term currently present in the
  UniProtKB GO row.

- Staab, Bahn, Tai, Cook and Sundstrom 2004 connected that adhesion mechanism
  to GPI-dependent wall anchorage: the abstract reports that most
  transglutaminase-modifiable Hwp1 is covalently attached to beta-glucan in
  hyphae through a C-terminal GPI remnant. The biochemical data line up with
  Mao, Zhang and Wong 2003, where Hwp1-GFP was released from membrane fractions
  by PI-PLC and from walls by beta-glucanase, and with Mao, Zhang, Gast and
  Wong 2008, where 47 C-terminal amino acids from Hwp1p were enough to route
  GFP to the cell wall.

- The hyphal-wall location is directly supported in several ways. Staab, Ferrer
  and Sundstrom 1996 used anti-Hwp1 immunofluorescence to detect the protein on
  hyphal surfaces and in host-tissue colonization. Daniels et al. 2003 found
  Hwp1 on a/alpha, a/a and alpha/alpha hyphal walls and additionally on the a/a
  side of mating conjugation bridges. Sosinska et al. 2008 detected Hwp1 among
  covalently linked GPI proteins from isolated C. albicans walls.

- Nobile, Nett, Andes and Mitchell 2006 supports the biofilm role: the abstract
  reports a thin in vitro hwp1/hwp1 biofilm, defective retention of nonadherent
  cells, and a severe rat-catheter defect where the mutant yielded only yeast
  microcolonies. Nobbs, Vickerman and Jenkinson 2010 extended the adhesin view
  in a surrogate display system, where S. cerevisiae expressing Hwp1 attached
  to salivary pellicle, polystyrene and silicone and gained lower-level binding
  to Streptococcus gordonii cells. Martorano-Fernandes et al. 2023 showed that
  Hwp1 is also needed for S. mutans to enhance dual-species C. albicans biofilm
  formation.

- The 2005 Sharkey et al. paper is the key interpretive guardrail for older HWP1
  phenotypes. Its abstract concludes that the flanking hisG repeats in the
  recyclable disruption cassette negatively influenced URA3 expression and
  caused the previously reported hwp1 filamentation and virulence phenotypes.
  That supports CGD's NOT row for filamentous growth and makes the "required for
  ... normal hyphal development" phrase in UniProt's FUNCTION block suspect.
