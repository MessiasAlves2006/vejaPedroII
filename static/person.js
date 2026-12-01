const pessoas = [
  { nome: "Messias Alves", descricao: "Membro desde 2022 e líder dos programadores do projeto. Desenvolvedor Fullstack responsável pelo Front-End e Back End do site.", email: "messiasalvesdesousa098@gmail.com", linkedin: "https://www.linkedin.com/in/messias-alves-de-sousa-a5182923a/", github: "https://github.com/ksy5", foto: "messiasgrande.jpeg" },
  { nome: "Bruno Brito", descricao: "Líder do projeto desde sua criação em 2022, programador full-stack responsável pelo Front-End e Back End do site.", email: "brunobritovd1@gmail.com", linkedin: "https://www.linkedin.com/in/bruno-brito-veloso-dantas-bb6b54321/", github: "https://github.com/Bruno-britovd", foto: "brunogrande.jpeg" },
  { nome: "Matheus", descricao: "Membro do projeto desde 2022, programador e responsável por testes de segurança.", email: "mbaroscastrom@mail.com", foto: "matheusgrande.jpeg" },
  { nome: "Diego", descricao: "Membro do projeto desde 2023, líder da equipe de Design do site.", email: "brunobritovd1@gmail.com", github: "https://github.com/Diegodearaujo244", foto: "diegogrande.png" },
  { nome: "Igor", descricao: "Membro do projeto desde 2022, integrante da equipe de Design e Marketing do site.", email: "brunobritovd1@gmail.com", foto: "igorgrande.jpeg" },
  { nome: "Riquelme", descricao: "Membro do projeto desde 2022, integrante da equipe de programação e marketing.", email: "brunobritovd1@gmail.com", github: "https://github.com/Riquelme-404", foto: "riquelmegrande.jpeg" },
  { nome: "Daniel", descricao: "Membro do projeto desde 2023, integrante da equipe de programação do site.", email: "brunobritovd1@gmail.com", github: "https://github.com/danieluchoaa", foto: "danielgrande.jpeg" },
  { nome: "Vitor", descricao: "Membro desde 2022, integrante da equipe de marketing do site.", email: "brunobritovd1@gmail.com", foto: "vitorgrande.jpeg" }
];

const nav = document.getElementById("nav-items");
const nome = document.getElementById("nome");
const descricao = document.getElementById("descricao");
const foto = document.getElementById("fotoPerfil");

function mostrarPessoa(pessoa) {
  if (!nome || !descricao || !foto) return;
  nome.textContent = pessoa.nome;
  descricao.textContent = pessoa.descricao;
  foto.src = `./static/img/${pessoa.foto}`;
  foto.alt = pessoa.nome;
  const email = document.getElementById("gmail");
  if (email) email.href = `mailto:${pessoa.email}`;
  const linkedin = document.getElementById("likedin");
  if (linkedin) {
    linkedin.href = pessoa.linkedin || "#";
    linkedin.style.display = pessoa.linkedin ? "inline" : "none";
  }
  const github = document.getElementById("github");
  if (github) {
    github.href = pessoa.github || "#";
    github.style.display = pessoa.github ? "inline" : "none";
  }
  if (nav) nav.querySelectorAll("a").forEach(link => link.classList.toggle("active", link.textContent === pessoa.nome));
}

if (nav) {
  pessoas.forEach(pessoa => {
    const li = document.createElement("li");
    li.className = "nav-item item";
    const link = document.createElement("a");
    link.href = "#";
    link.className = "nav-link text-color";
    link.textContent = pessoa.nome;
    link.addEventListener("click", event => {
      event.preventDefault();
      mostrarPessoa(pessoa);
    });
    li.appendChild(link);
    nav.appendChild(li);
  });
}
mostrarPessoa(pessoas[0]);
