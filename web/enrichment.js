let geneData = null;
let enrichmentError = false;

const originalRenderDetail = renderDetail;

renderDetail = function (record) {
    originalRenderDetail(record);

    if (record?.id !== "292") return;

    const section = document.createElement("section");
    section.className = "block";

    if (enrichmentError) {
        section.textContent = "Ensembl data unavailable.";
    } else if (!geneData) {
        section.textContent = "Loading Ensembl data...";
    } else {
        section.innerHTML = `
            <h4>Gene enrichment — Ensembl</h4>

            ${geneData.genes.map(gene => `
                <div class="cohort">
                    <h3>${escapeHtml(gene.display_name)}</h3>
                    <p>${escapeHtml(gene.description)}</p>
                    <p>Chromosome: ${escapeHtml(gene.seq_region_name)}</p>
                    <p>Ensembl ID: ${escapeHtml(gene.id)}</p>
                    <p>Assembly: ${escapeHtml(gene.assembly_name)}</p>
                    <a href="https://www.ensembl.org/Homo_sapiens/Gene/Summary?g=${encodeURIComponent(gene.id)}"
                       target="_blank" rel="noopener">
                        View gene in Ensembl
                    </a>
                </div>
            `).join("")}

            <small>Source: Ensembl.
                Retrieved: ${escapeHtml(geneData.retrieved_at)}
            </small>
        `;
    }

    document.getElementById("detail").appendChild(section);
};

render();

fetch("./data/conjecture_292_enriched.json")
    .then(response => {
        if (!response.ok) throw new Error("Data unavailable");
        return response.json();
    })
    .then(data => {
        geneData = data;
    })
    .catch(() => {
        enrichmentError = true;
    })
    .finally(() => render());