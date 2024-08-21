var larguraViewport = window.innerWidth;

class criarPagina {
    constructor(pessoa) {
        document.querySelectorAll('.text-color').forEach((tab) => {
            tab.addEventListener('click', function () {
                // Remove a classe 'active' de todas as abas
                document.querySelectorAll('.text-color').forEach((tab) => {
                    tab.classList.remove('active');
                });
        
                // Adiciona a classe 'active' à aba clicada
                this.classList.add('active');
            });
        });
        document.getElementById('nome').textContent = pessoa.nome;
        document.getElementById('descricao').textContent = pessoa.descricao;
        document.getElementById('gmail').href = "mailto:" + pessoa.gmail;
        document.getElementById('likedin').href = pessoa.likedin;
        document.getElementById('whatsapp').href = pessoa.whatsapp;
        document.getElementById('instagram').href = pessoa.instagram;
        if (larguraViewport < 978) {
            document.getElementById('fotoPerfil').src = pessoa.fotoperfilPequeno;
        }
        else {
            document.getElementById('fotoPerfil').src = pessoa.fotoPerfilGrande;
        }
    }
};

class criarPaginaAcontur {
    constructor(pessoa) {
        document.getElementById('nome').textContent = pessoa.nome;
        document.getElementById('descricao').textContent = pessoa.descricao;
        document.getElementById('primeiraImagem').src = pessoa.imagem1;
        document.getElementById('segundaImagem').src = pessoa.imagem2;
        document.getElementById('terceiraImagem').src = pessoa.imagem3;
        document.getElementById('primeiraImagem').setAttribute('data-src', pessoa.imagem1);
        document.getElementById('segundaImagem').setAttribute('data-src', pessoa.imagem2);
        document.getElementById('terceiraImagem').setAttribute('data-src', pessoa.imagem3);
        document.getElementById('primeiraimagem').href = pessoa.imagem1;
        document.getElementById('segundaimagem').href = pessoa.imagem2;
        document.getElementById('terceiraimagem').href = pessoa.imagem3;
        document.getElementById('gmail').href = "mailto:" + pessoa.gmail;
        document.getElementById('facebook').href = pessoa.facebook;
        document.getElementById('whatsapp').href = pessoa.whatsapp;
        document.getElementById('instagram').href = pessoa.instagram;
    }
};

let pessoas = {
    Acontur: acontur = {
        nome: 'Acontur',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        facebook: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        imagem1: 'https://via.placeholder.com/400x400.png?text=placeholder',
        imagem2: 'https://via.placeholder.com/400x400.png?text=placeholder',
        imagem3: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Messias: messias = {
        nome: 'Messias Alves',
        descricao: 'Desenvolvedor fullstack responsavel pela estrutura do site em html 5 e em javasrcipt resumindo  a acabeca do projeto',
        gmail: 'messiasalvesdesousa098@gmail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: `https://wa.me/558695695005?text=${encodeURIComponent("Ola! Messias vi sobre você no VejaP2.")}`,
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Messias',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Messias'
    },
    Bruno: bruno = {
        nome: 'Bruno Brito',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Bruno',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Bruno'
    },
    Matheus: matheus = {
        nome: 'Matheus',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Matheus',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Matheus'
    },
    Diego: diego = {
        nome: 'Diego',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Diego',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Diego'
    },
    Igor: igor = {
        nome: 'Igor',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Igor',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Igor'
    },
    Riquelme: riquelme = {
        nome: 'Riquelme',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Riquelme',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Riquelme'
    },
    Daniel: daniel = {
        nome: 'Daniel',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Daniel',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Daniel'
    },
    Vitor: vitor = {
        nome: 'Vitor',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoperfilPequeno: 'https://via.placeholder.com/150x150.png?text=Vitor',
        fotoPerfilGrande: 'https://via.placeholder.com/400x300.png?text=Vitor'
    }
};

if (window.location.pathname.includes('/acontur')) {
    new criarPaginaAcontur(pessoas.Acontur);
}

else {
    new criarPagina(pessoas.Messias);
}


// Exemplo de array em JavaScript com pessoas
const items = [
    {
      nome: "Messias",
      objeto: 'Messias',
      funcao: 'criarPagina(pessoas.Messias)'
    },
    {
      nome: "Bruno",
      objeto: 'Bruno',
      funcao: 'criarPagina(pessoas.Bruno)'
    },
    {
      nome: "Diego",
      objeto: 'Diego',
      funcao: 'criarPagina(pessoas.Diego)'
    },
    {
      nome: "Igor",
      objeto: 'Igor',
      funcao: 'criarPagina(pessoas.Igor)'
    },
    {
      nome: "Daniel",
      objeto: 'Daniel',
      funcao: 'criarPagina(pessoas.Daniel)'
    },
    {
      nome: "Matheus",
      objeto: 'Matheus',
      funcao: 'criarPagina(pessoas.Matheus)'
    },
    {
      nome: "Riquelme",
      objeto: 'Riquelme',
      funcao: 'criarPagina(pessoas.Riquelme)'
    },
    {
      nome: "Vitor",
      objeto: 'Vitor',
      funcao: 'criarPagina(pessoas.Vitor)'
    }
  ];

  // Função para gerar os itens de lista dinamicamente
  function gerarNavItems(items) {
    const navItemsContainer = document.getElementById('nav-items');
    navItemsContainer.innerHTML = ''; // Limpa o conteúdo anterior, se houver

    items.forEach((pessoa, index) => {
      const liClass = index === 0 ? "nav-link text-color active" : "nav-link text-color"; // A primeira pessoa ativa por padrão
      const liItem = `
        <li class="nav-item item">
          <a class="${liClass}" onclick="new ${pessoa.funcao}">${pessoa.nome}</a>
        </li>
      `;

      navItemsContainer.insertAdjacentHTML('beforeend', liItem);
    });
  }

  // Chama a função passando o array 'pessoas'
  gerarNavItems(items);