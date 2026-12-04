from pathlib import Path

ENTRY = "Human review: food adequate, door service slow, laptop bed warm; fired for banning 3am zoomies, rehired at breakfast."

output_path = Path("/output/entry.txt")
output_path.write_text(ENTRY, encoding="utf-8")
