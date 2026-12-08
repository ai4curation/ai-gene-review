"""Stream an OBO file and keep the stanzas ([Term] or [Typedef]) whose id is in the given comma-separated set."""
import sys
ids = set(sys.argv[1].split(","))
keep, buf, out = False, [], []
for line in sys.stdin:
    if line.startswith("["):
        if keep: out.append("".join(buf))
        buf, keep = [line], False
        continue
    buf.append(line)
    if line.startswith("id: ") and line[4:].strip() in ids: keep = True
if keep: out.append("".join(buf))
sys.stdout.write("\n".join(out))
