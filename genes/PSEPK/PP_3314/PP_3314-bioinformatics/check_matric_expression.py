"""Summarize PP_3314 array signals in the GSE25512 physical matric-stress series."""
import csv
import gzip
from io import StringIO
from statistics import mean
from urllib.request import urlopen


FTP = "https://ftp.ncbi.nlm.nih.gov/geo"
PLATFORM = f"{FTP}/platforms/GPL11nnn/GPL11234/soft/GPL11234_family.soft.gz"
MATRIX = f"{FTP}/series/GSE25nnn/GSE25512/matrix/GSE25512_series_matrix.txt.gz"


def download(url):
    with urlopen(url, timeout=45) as response:
        return gzip.decompress(response.read()).decode()


def table(text, section):
    data = text.split(f"!{section}_table_begin\n")[1].split(f"!{section}_table_end")[0]
    return csv.DictReader(StringIO(data), delimiter="\t")


def summarize():
    spots = {r["ID"]: r["ProbeName"] for r in table(download(PLATFORM), "platform")
             if r["ORF"] == "PP_3314"}
    matrix = download(MATRIX)
    title_line = next(line for line in matrix.splitlines() if line.startswith("!Sample_title\t"))
    titles = next(csv.reader([title_line], delimiter="\t"))[1:]
    rows = table(matrix, "series_matrix")
    labels = dict(zip(rows.fieldnames[1:], titles, strict=True))
    signals = {r["ID_REF"]: r for r in rows if r["ID_REF"] in spots}
    if not spots or signals.keys() != spots.keys():
        raise ValueError("Platform and matrix must identify the same PP_3314 spots")
    groups = ["Control at -0.5 kPa C", "4 hr at -0.4 MPa P", "24 hr at -0.4 MPa P",
              "72 hr at -0.4 MPa P"]
    averages = []
    print("Spot IDs and probe names:", ", ".join(f"{k} ({v})" for k, v in spots.items()))
    print("Group\tSamples\tMean signal\tDifference from control")
    for group in groups:
        columns = [key for key, label in labels.items() if label.startswith(group)]
        if not columns:
            raise ValueError(f"Missing samples for {group}")
        # Each array is a biological sample. Average the spots within each array first.
        averages.append(mean(mean(float(r[col]) for r in signals.values()) for col in columns))
        print(f"{group}\t{len(columns)}\t{averages[-1]:.3f}\t{averages[-1]-averages[0]:.3f}")


if __name__ == "__main__":
    summarize()
