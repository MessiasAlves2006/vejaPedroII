class criarPagina {
    constructor(pessoa) {
        document.getElementById('nome').textContent = pessoa.nome;
        document.getElementById('descricao').textContent = pessoa.descricao;
        document.getElementById('gmail').href = "mailto:" + pessoa.gmail;
        document.getElementById('facebook').href = pessoa.facebook;
        document.getElementById('likedin').href = pessoa.lik;
        document.getElementById('whatsapp').href = pessoa.whatsapp;
        document.getElementById('instagram').href = pessoa.instagram;
        document.getElementById('fotoPerfil').src = pessoa.fotoPerfil;
        document.getElementById('primeiraImagem').src = pessoa.imagem1;
        document.getElementById('segundaImagem').src = pessoa.imagem2;
        document.getElementById('terceiraImagem').src = pessoa.imagem3;
        document.getElementById('primeiraImagem').setAttribute('data-src', pessoa.imagem1);
        document.getElementById('segundaImagem').setAttribute('data-src', pessoa.imagem2);
        document.getElementById('terceiraImagem').setAttribute('data-src', pessoa.imagem3);

        document.getElementById('primeiraimagem').href = pessoa.imagem1;
        document.getElementById('segundaimagem').href = pessoa.imagem2;
        document.getElementById('terceiraimagem').href = pessoa.imagem3;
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
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/200x200.png?text=messias'
    },
    Bruno: bruno = {
        nome: 'Bruno Brito',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x300.png?text=Bruno'
    },
    Matheus: matheus = {
        nome: 'Matheus',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Diego: diego = {
        nome: 'Diego',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Igor: igor = {
        nome: 'Igor',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Riquelme: riquelme = {
        nome: 'Riquelme',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Daniel: daniel = {
        nome: 'Daniel',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    },
    Vitor: vitor = {
        nome: 'Vitor',
        descricao: 'uma breve descrição',
        gmail: 'email@mail.com',
        likedin: '@user1',
        instagram: '@user1',
        whatsapp: '86999555000',
        fotoPerfil: 'https://via.placeholder.com/400x400.png?text=placeholder'
    }
};

new criarPagina(pessoas.Messias);
