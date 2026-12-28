"""Print the human MAIP1 record in the published MitoCarta3.0 inventory."""
from bs4 import BeautifulSoup
import requests

url = "https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html"
response = requests.get(url, timeout=45)
response.raise_for_status()
soup = BeautifulSoup(response.content, "html.parser")
rows = [[td.get_text(" ", strip=True) for td in row.select("td")] for row in soup.select("tr")]
record, = [row for row in rows if row and row[0] == "MAIP1"]
print("MitoCarta3.0 human", record[0], record[2], record[4], record[5], sep="\t")
