const normalizarCaminhoImagem = (caminho) => {
    if (/^https?:\/\//.test(caminho)) return caminho;
    const nomeArquivo = caminho.replace(/^.*\/static\/img\//, '').replace(/^.*\/img\//, '').replace(/^\//, '');
    return `./static/img/${nomeArquivo}`;
};

pontos.forEach(ponto => {
    const caminhoImagem = normalizarCaminhoImagem(ponto.fotos1);
    const card = document.createElement('a');
    card.href = `./ponto.html#${ponto.id}`;
    card.style.textDecoration = 'none';

    card.innerHTML = `
      <div class="card">
        <div class="card-header"><img src="${caminhoImagem}" data-src="${caminhoImagem}" class="card-img lazyload lazyloading lazyloaded" alt="${ponto.nome}" /></div>
        <div class="cartao-body"><h2 class="card-titulo">${ponto.nome}</h2><p class="card-texto">${ponto.descricao_resumida}</p></div>
      </div>`;

    cardContainer.appendChild(card);
});
