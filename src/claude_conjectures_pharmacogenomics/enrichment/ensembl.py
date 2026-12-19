import httpx


def get_gene(gene_symbol: str) -> dict:

    url = (
        "https://rest.ensembl.org/lookup/symbol/"
        f"homo_sapiens/{gene_symbol}"
    )

    response = httpx.get(
        url,
        headers={"Accept": "application/json"},
        timeout=30
    )

    response.raise_for_status()

    return response.json()