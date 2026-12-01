// Catálogo usado pelos cards da página inicial. Caminhos locais são relativos à raiz do projeto no GitHub Pages.
const pontos = [
    { id: "1", nome: "Cachoeira do Urubu Rei", descricao_resumida: "Visita e banho em uma das mais altas cascatas do Piauí.", fotos1: "/static/img/cachoeira_urubu_rei1.png" },
    { id: "2", nome: "Circuito dos Minerais", descricao_resumida: "Passeio panorâmico pelos garimpos de extração da pedra opala.", fotos1: "/static/img/circuito_minerais1.png" },
    { id: "3", nome: "City Tour", descricao_resumida: "Visita panorâmica ao casario do final do século XIX.", fotos1: "/static/img/city_tour1.png" },
    { id: "4", nome: "Mirante do Gritador", descricao_resumida: "Contemple a paisagem a 729 metros de altitude.", fotos1: "/static/img/mirante_gritador1.png" },
    { id: "5", nome: "Cachoeira do Salto Liso", descricao_resumida: "Visita e banho em uma das mais bonitas cascatas do Piauí.", fotos1: "/static/img/cachoeira_salto_liso1.png" },
    { id: "6", nome: "Circuito Samambaia", descricao_resumida: "Visita e banho em cachoeiras e piscina natural.", fotos1: "/static/img/circuito_samambaia1.png" },
    { id: "7", nome: "Cachoeira do Tombador", descricao_resumida: "Visita e banho em linda cascata de águas cristalinas.", fotos1: "/static/img/cachoeira_tombador1.png" },
    { id: "8", nome: "Sítios Arqueológicos Povoado Torre", descricao_resumida: "Visita aos sítios arqueológicos com pinturas rupestres.", fotos1: "/static/img/sitio_arqueologico_torre1.png" },
    { id: "9", nome: "Sítio Buritizinho", descricao_resumida: "Conheça o beneficiamento da cana-de-açúcar em estilo colonial.", fotos1: "/static/img/sitio_buritizinho1.png" },
    { id: "10", nome: "Crepúsculo Mirante da Arára", descricao_resumida: "Contemple a natureza no alto da serra.", fotos1: "/static/img/crepusculo_mirante_arara1.png" },
    { id: "11", nome: "Parque Ambiental Pirapora", descricao_resumida: "Passeio a pé pela história e ecologia em uma reserva ambiental.", fotos1: "/static/img/parque_ambiental_pirapora1.png" },
    { id: "12", nome: "Assentamento Salobro - Turismo Comunitário", descricao_resumida: "Trilha ecológica e vista de mirante bucólico.", fotos1: "/static/img/assentamento_salobro1.png" },
    { id: "13", nome: "Trilha Cânion Apertado da Hora", descricao_resumida: "Aventura e contemplação de antigas formações rochosas.", fotos1: "/static/img/trilha_canion_apertado_da_hora1.png" },
    { id: "14", nome: "Pedra do Leão", descricao_resumida: "Aventura com vista panorâmica da região de Pedro II.", fotos1: "/static/img/pedra_leao1.png" },
    { id: "15", nome: "Trilha dos Mirantes", descricao_resumida: "Trilha de ecoturismo com vistas panorâmicas.", fotos1: "/static/img/trilha_mirante1.png" },
    { id: "16", nome: "Turismo de Base Comunitária", descricao_resumida: "Sítios arqueológicos e experiências com a comunidade local.", fotos1: "/static/img/turismo_base_comunitaria1.png" },
    { id: "17", nome: "Sítios Arqueológicos Povoado Lapa", descricao_resumida: "Visita aos sítios arqueológicos e formações rochosas.", fotos1: "/static/img/sitio_arqueologico_lapa1.png" },
    { id: "18", nome: "Sítios Arqueológicos Serra do Quinto e Ladeira da Nolisa", descricao_resumida: "Visita a sítios arqueológicos com pinturas rupestres.", fotos1: "/static/img/sitio_arqueologico_buriti_grande_aquiles1.png" }
];

const cardContainer = document.getElementById('cardcontainer');

if (cardContainer) {
    pontos.forEach(ponto => {
        const caminhoImagem = `./static/img/${ponto.fotos1.replace(/^.*\/static\/img\//, '')}`;
        const card = document.createElement('a');
        card.href = `./ponto.html#${ponto.id}`;
        card.style.textDecoration = 'none';
        card.innerHTML = `
            <div class="card">
                <div class="card-header">
                    <img src="${caminhoImagem}" data-src="${caminhoImagem}" class="card-img lazyload" alt="${ponto.nome}">
                </div>
                <div class="cartao-body">
                    <h2 class="card-titulo">${ponto.nome}</h2>
                    <p class="card-texto">${ponto.descricao_resumida}</p>
                </div>
            </div>`;
        cardContainer.appendChild(card);
    });
}
