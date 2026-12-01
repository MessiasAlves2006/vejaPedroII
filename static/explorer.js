const pontos = [
  { id: "1", nome: "Cachoeira do Urubu Rei", descricao: "Visita e banho em uma das mais altas cascatas do Piauí.", fotos1: "cachoeira_urubu_rei1.png", categoria: "Cachoeiras", distancia: "16", tempo: "5" },
  { id: "2", nome: "Circuito dos Minerais", descricao: "Passeio panorâmico pelos garimpos de extração da pedra opala.", fotos1: "circuito_minerais1.png", categoria: "Histórico e Cultural", distancia: "10", tempo: "3" },
  { id: "3", nome: "City Tour", descricao: "Visita panorâmica ao casario do final do século XIX.", fotos1: "city_tour1.png", categoria: "Histórico e Cultural", distancia: "0", tempo: "3" },
  { id: "4", nome: "Mirante do Gritador", descricao: "Contemple a paisagem a 729 metros de altitude.", fotos1: "mirante_gritador1.png", categoria: "Mirantes e Paisagens", distancia: "12", tempo: "1" },
  { id: "5", nome: "Cachoeira do Salto Liso", descricao: "Visita e banho em uma das mais bonitas cascatas do Piauí.", fotos1: "cachoeira_salto_liso1.png", categoria: "Cachoeiras", distancia: "16", tempo: "4.5" },
  { id: "6", nome: "Circuito Samambaia", descricao: "Visita e banho em cachoeiras e piscina natural.", fotos1: "circuito_samambaia1.png", categoria: "Cachoeiras", distancia: "14", tempo: "4.5" },
  { id: "7", nome: "Cachoeira do Tombador", descricao: "Visita e banho em linda cascata de águas cristalinas.", fotos1: "cachoeira_tombador1.png", categoria: "Cachoeiras", distancia: "40", tempo: "6" },
  { id: "8", nome: "Sítios Arqueológicos Povoado Torre", descricao: "Visita aos sítios arqueológicos com pinturas rupestres.", fotos1: "sitio_arqueologico_torre1.png", categoria: "Histórico e Cultural", distancia: "8", tempo: "2" },
  { id: "9", nome: "Sítio Buritizinho", descricao: "Conheça o beneficiamento da cana-de-açúcar em estilo colonial.", fotos1: "sitio_buritizinho1.png", categoria: "Histórico e Cultural", distancia: "3", tempo: "2" },
  { id: "10", nome: "Crepúsculo Mirante da Arára", descricao: "Contemple a natureza no alto da serra.", fotos1: "crepusculo_mirante_arara1.png", categoria: "Mirantes e Paisagens", distancia: "12", tempo: "2" },
  { id: "11", nome: "Parque Ambiental Pirapora", descricao: "Passeio a pé pela história e ecologia em uma reserva ambiental.", fotos1: "parque_ambiental_pirapora1.png", categoria: "Mirantes e Paisagens", distancia: "0.6", tempo: "2" },
  { id: "12", nome: "Assentamento Salobro - Turismo Comunitário", descricao: "Trilha ecológica e vista de mirante bucólico.", fotos1: "assentamento_salobro1.png", categoria: "Mirantes e Paisagens", distancia: "10", tempo: "3" },
  { id: "13", nome: "Trilha Cânion Apertado da Hora", descricao: "Aventura e contemplação de antigas formações rochosas.", fotos1: "trilha_canion_apertado_da_hora1.png", categoria: "Mirantes e Paisagens", distancia: "13", tempo: "3" },
  { id: "14", nome: "Pedra do Leão", descricao: "Aventura com vista panorâmica da região de Pedro II.", fotos1: "pedra_leao1.png", categoria: "Mirantes e Paisagens", distancia: "14", tempo: "5" },
  { id: "15", nome: "Trilha dos Mirantes", descricao: "Trilha de ecoturismo com vistas panorâmicas.", fotos1: "trilha_mirante1.png", categoria: "Mirantes e Paisagens", distancia: "14", tempo: "5" },
  { id: "16", nome: "Turismo de Base Comunitária", descricao: "Sítios arqueológicos e experiências com a comunidade local.", fotos1: "turismo_base_comunitaria1.png", categoria: "Histórico e Cultural", distancia: "10", tempo: "5" },
  { id: "17", nome: "Sítios Arqueológicos Povoado Lapa", descricao: "Visita aos sítios arqueológicos e formações rochosas.", fotos1: "sitio_arqueologico_lapa1.png", categoria: "Histórico e Cultural", distancia: "57", tempo: "7" },
  { id: "18", nome: "Sítios Arqueológicos Serra do Quinto e Ladeira da Nolisa", descricao: "Visita a sítios arqueológicos com pinturas rupestres.", fotos1: "sitio_arqueologico_buriti_grande_aquiles1.png", categoria: "Histórico e Cultural", distancia: "9", tempo: "4" }
];

const container = document.getElementById("container-principal");
if (container) {
  const categorias = [...new Set(pontos.map(ponto => ponto.categoria))];
  categorias.forEach(categoria => {
    const titulo = document.createElement("h1");
    titulo.className = "categoria-explorer";
    titulo.textContent = categoria;
    container.appendChild(titulo);

    const album = document.createElement("div");
    album.className = "album py-5 bg-body-tertiary flex";
    const inner = document.createElement("div");
    inner.className = "container";
    const row = document.createElement("div");
    row.className = "row row-cols-1 row-cols-sm-2 row-cols-md-3 g-3";

    pontos.filter(ponto => ponto.categoria === categoria).forEach(ponto => {
      const col = document.createElement("div");
      col.className = "col";
      const link = document.createElement("a");
      link.href = `./ponto.html#${ponto.id}`;
      link.style.textDecoration = "none";
      const img = document.createElement("img");
      img.src = `./static/img/${ponto.fotos1}`;
      img.dataset.src = img.src;
      img.alt = ponto.nome;
      img.className = "d-block w-100 imgExplorer lazyload";
      const body = document.createElement("div");
      body.className = "card-body";
      const nome = document.createElement("h5");
      nome.className = "card-title";
      nome.textContent = ponto.nome;
      const descricao = document.createElement("p");
      descricao.className = "card-text";
      descricao.textContent = ponto.descricao;
      body.append(nome, descricao);
      link.append(img, body);
      const card = document.createElement("div");
      card.className = "card shadow-sm";
      card.appendChild(link);
      col.appendChild(card);
      row.appendChild(col);
    });
    inner.appendChild(row);
    album.appendChild(inner);
    container.appendChild(album);
  });
}
