# Reproduce the polymerase contact measurements

Download the [8RDJ coordinates](https://files.rcsb.org/download/8RDJ.cif.gz) and run `just contacts /absolute/path/to/8RDJ.cif.gz` from this directory using the repository environment. The compressed input used here has SHA-256 `566c81f6a69b199f0b3ea58d6f788603642643ccbd44ade94cf456d08dd22bac`.

The shared script uses Biopython 1.85, NumPy 2.3.2 and SciPy 1.16.1. It reads entity types and author chain IDs from the mmCIF, selects the requested polypeptide in model 1, and measures the minimum distance to any modeled DNA heavy atom, zinc ion or magnesium ion. Both β′ and β″ were checked independently with the same script. See [RESULTS.md](RESULTS.md) for the chain-specific output.
