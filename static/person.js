let Acontur = ["Acontur", "Algo Sobre a Acontur.", "email@mail.com", "www.facebook.com/user", "5586999999999", "www.instragram.com/user", "/static/img/circuito_samambaia1.png", "/static/img/mirante_gritador1.png", "/static/img/trilha_mirante1.png"];

document.getElementById('nome').textContent = Acontur[0];
document.getElementById('descricao').textContent = Acontur[1];
document.getElementById('gmail').href = Acontur[2];
document.getElementById('facebook').href = Acontur[3];
document.getElementById('whatsapp').href = Acontur[4];
document.getElementById('instagram').href = Acontur[5];

document.getElementById('primeiraImagem').src = Acontur[6];
document.getElementById('segundaImagem').src = Acontur[7];
document.getElementById('terceiraImagem').src = Acontur[8];
document.getElementById('primeiraImagem').setAttribute('data-src', Acontur[6]);
document.getElementById('segundaImagem').setAttribute('data-src', Acontur[7]);
document.getElementById('terceiraImagem').setAttribute('data-src', Acontur[8]);

document.getElementById('primeiraimagem').href = Acontur[6];
document.getElementById('segundaimagem').href = Acontur[7];
document.getElementById('terceiraimagem').href = Acontur[8];