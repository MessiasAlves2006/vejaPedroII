const normalizarCaminhoImagem = (caminho) => {
    if (/^https?:\/\//.test(caminho)) return caminho;
    const nomeArquivo = caminho.replace(/^.*\/static\/img\//, '').replace(/^.*\/img\//, '').replace(/^\//, '');
    return `./static/img/${nomeArquivo}`;
};

const pontos = [];
