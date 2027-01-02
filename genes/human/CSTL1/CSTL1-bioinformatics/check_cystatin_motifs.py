"""Compare PTHR47887 with human cystatin C in the PANTHER 19.0 release."""
import re

from ai_gene_review.etl.panther_release import PantherRelease


def positions(sequence: str, pattern: str) -> str:
    matches = [f"{m.group()}@{m.start() + 1}" for m in re.finditer(pattern, sequence)]
    return ", ".join(matches) or "absent"


def main() -> None:
    release = PantherRelease()
    control = [(key, seq) for key, seq in release.sequences("PTHR46186").items()
               if key.endswith("UniProtKB=P01034")]
    if len(control) != 1:
        raise ValueError("Expected one human cystatin C positive control.")
    family = release.sequences("PTHR47887")
    if not family:
        raise ValueError("PTHR47887 sequences missing from the release.")
    print("| Species | UniProt | Length | QxVxG | PROSITE core Q[LIVT][VAF][SAGQ]G | PW |")
    print("|---|---|---:|---|---|---|")
    for name, sequence in control + sorted(family.items()):
        species, _, identifier = name.split("|")
        acc = identifier.split("=")[1]
        values = [species, acc, str(len(sequence)), positions(sequence, "Q.V.G"),
                  positions(sequence, "Q[LIVT][VAF][SAGQ]G"), positions(sequence, "PW")]
        print("| " + " | ".join(values) + " |")


if __name__ == "__main__":
    main()
