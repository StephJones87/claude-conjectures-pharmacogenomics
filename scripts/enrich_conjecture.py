import json
from pathlib import Path
from datetime import datetime, timezone

from claude_conjectures_pharmacogenomics.enrichment.ensembl import (
    get_gene
)

conjecture_id = "292"
genes = ["FOXRED2", "TXNDC16"]

enriched_genes = []

for gene in genes:
    result = get_gene(gene)
    enriched_genes.append(result)

enriched_conjecture = {
    "conjecture_id": conjecture_id,
    "source": "Ensembl",
    "retrieved_at": datetime.now(timezone.utc).isoformat(),
    "genes": enriched_genes
}

output_path = Path("data/processed/conjecture_292_enriched.json")

output_path.parent.mkdir(parents=True, exist_ok=True)

with output_path.open("w", encoding="utf-8") as file:
    json.dump(enriched_conjecture, file, indent=2)

print(f"Enriched data saved to {output_path}")