const pontosTuristicos = [
  { id: "1", nome: "Cachoeira do Urubu Rei", descricao: "Visita e banho em uma das mais altas cascatas do Piauí.", fotos: ["cachoeira_urubu_rei1.png", "cachoeira_urubu_rei2.png", "cachoeira_urubu_rei2.png"], distancia: "16", tempo: "5" },
  { id: "2", nome: "Circuito dos Minerais", descricao: "Passeio panorâmico pelos garimpos de extração da pedra opala.", fotos: ["circuito_minerais1.png", "cachoeira_urubu_rei2.png", "cachoeira_urubu_rei3.png"], distancia: "10", tempo: "3" },
  { id: "3", nome: "City Tour", descricao: "Visita panorâmica ao casario do final do século XIX.", fotos: ["city_tour1.png", "city_tour2.png", "city_tour3.png"], distancia: "0", tempo: "3" },
  { id: "4", nome: "Mirante do Gritador", descricao: "Contemple a paisagem a 729 metros de altitude.", fotos: ["mirante_gritador1.png", "mirante_gritador2.png", "mirante_gritador3.png"], distancia: "12", tempo: "1" },
  { id: "5", nome: "Cachoeira do Salto Liso", descricao: "Visita e banho em uma das mais bonitas cascatas do Piauí.", fotos: ["cachoeira_salto_liso1.png", "cachoeira_salto_liso2.png", "cachoeira_salto_liso2.png"], distancia: "16", tempo: "4.5" },
  { id: "6", nome: "Circuito Samambaia", descricao: "Visita e banho em cachoeiras e piscina natural.", fotos: ["circuito_samambaia1.png", "circuito_samambaia2.png", "circuito_samambaia3.png"], distancia: "14", tempo: "4.5" },
  { id: "7", nome: "Cachoeira do Tombador", descricao: "Visita e banho em linda cascata de águas cristalinas.", fotos: ["cachoeira_tombador1.png", "cachoeira_tombador2.png", "cachoeira_tombador2.png"], distancia: "40", tempo: "6" },
  { id: "8", nome: "Sítios Arqueológicos Povoado Torre", descricao: "Visita aos sítios arqueológicos com pinturas rupestres.", fotos: ["sitio_arqueologico_torre1.png", "sitio_arqueologico_torre2.png", "sitio_arqueologico_torre3.png"], distancia: "8", tempo: "2" },
  { id: "9", nome: "Sítio Buritizinho", descricao: "Conheça o beneficiamento da cana-de-açúcar em estilo colonial.", fotos: ["sitio_buritizinho1.png", "sitio_buritizinho2.png", "sitio_buritizinho2.png"], distancia: "3", tempo: "2" },
  { id: "10", nome: "Crepúsculo Mirante da Arára", descricao: "Contemple a natureza no alto da serra.", fotos: ["crepusculo_mirante_arara1.png", "crepusculo_mirante_arara2.png", "crepusculo_mirante_arara3.png"], distancia: "12", tempo: "2" },
  { id: "11", nome: "Parque Ambiental Pirapora", descricao: "Passeio a pé pela história e ecologia em uma reserva ambiental.", fotos: ["parque_ambiental_pirapora1.png", "parque_ambiental_pirapora2.png", "parque_ambiental_pirapora2.png"], distancia: "0.6", tempo: "2" },
  { id: "12", nome: "Assentamento Salobro - Turismo Comunitário", descricao: "Trilha ecológica e vista de mirante bucólico.", fotos: ["assentamento_salobro1.png", "assentamento_salobro2.png", "assentamento_salobro3.png"], distancia: "10", tempo: "3" },
  { id: "13", nome: "Trilha Cânion Apertado da Hora", descricao: "Aventura e contemplação de antigas formações rochosas.", fotos: ["trilha_canion_apertado_da_hora1.png", "trilha_canion_apertado_da_hora2.png", "trilha_canion_apertado_da_hora3.png"], distancia: "13", tempo: "3" },
  { id: "14", nome: "Pedra do Leão", descricao: "Aventura com vista panorâmica da região de Pedro II.", fotos: ["pedra_leao1.png", "pedra_leao2.png", "pedra_leao3.png"], distancia: "14", tempo: "5" },
  { id: "15", nome: "Trilha dos Mirantes", descricao: "Trilha de ecoturismo com vistas panorâmicas.", fotos: ["trilha_mirante1.png", "trilha_mirante2.png", "trilha_mirante2.png"], distancia: "14", tempo: "5" },
  { id: "16", nome: "Turismo de Base Comunitária", descricao: "Sítios arqueológicos e experiências com a comunidade local.", fotos: ["turismo_base_comunitaria1.png", "turismo_base_comunitaria2.png", "turismo_base_comunitaria3.png"], distancia: "10", tempo: "5" },
  { id: "17", nome: "Sítios Arqueológicos Povoado Lapa", descricao: "Visita aos sítios arqueológicos e formações rochosas.", fotos: ["sitio_arqueologico_lapa1.png", "sitio_arqueologico_lapa2.png", "sitio_arqueologico_lapa3.png"], distancia: "57", tempo: "7" },
  { id: "18", nome: "Sítios Arqueológicos Serra do Quinto e Ladeira da Nolisa", descricao: "Visita a sítios arqueológicos com pinturas rupestres.", fotos: ["sitio_arqueologico_buriti_grande_aquiles1.png", "sitio_arqueologico_buriti_grande_aquiles2.png", "sitio_arqueologico_buriti_grande_aquiles3.png"], distancia: "9", tempo: "4" }
];

const pontoId = window.location.hash.slice(1);
const ponto = pontosTuristicos.find(item => item.id === pontoId);
const galeria = document.querySelector(".grid3");
const container = document.getElementById("container-ponto");

if (ponto && galeria && container) {
  galeria.replaceChildren();
  ponto.fotos.forEach(arquivo => {
    const url = `./static/img/${arquivo}`;
    const item = document.createElement("div");
    item.className = "grid3-item columns";
    const link = document.createElement("a");
    link.href = url;
    const img = document.createElement("img");
    img.src = url;
    img.dataset.src = url;
    img.alt = ponto.nome;
    img.className = "lazyload";
    link.appendChild(img);
    item.appendChild(link);
    galeria.appendChild(item);
  });

  const titulo = document.createElement("h1");
  titulo.textContent = ponto.nome;
  const descricaoTitulo = document.createElement("h4");
  descricaoTitulo.textContent = "Descrição";
  const descricao = document.createElement("p");
  descricao.textContent = ponto.descricao;
  const distanciaTitulo = document.createElement("h4");
  distanciaTitulo.textContent = "Distância";
  const distancia = document.createElement("p");
  distancia.textContent = `${ponto.distancia} km`;
  const tempoTitulo = document.createElement("h4");
  tempoTitulo.textContent = "Tempo médio do passeio";
  const tempo = document.createElement("p");
  tempo.textContent = `${ponto.tempo} horas`;
  container.replaceChildren(titulo, descricaoTitulo, descricao, distanciaTitulo, distancia, tempoTitulo, tempo);
} else if (container) {
  container.textContent = "Ponto turístico não encontrado. Volte à página Explore e selecione um passeio.";
}
