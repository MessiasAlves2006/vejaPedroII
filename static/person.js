let Acontur = ["Acontur", "Lorem ipsum dolor sit amet consectetur adipisicing elit. Consequuntur cum odio facere rem deserunt explicabo voluptatibus autem porro, vel error illo. Quod, totam explicabo dolores dicta doloribus excepturi numquam Dolorum atque dolore, beatae libero autem, ea odit aut mollitia rerum aspernatur quos ut, numquam ab. Ullam fuga quo, similique accusamus aliquid, ea temporibus esse sint ipsa maxime impedit quisquamAnimi tempore ipsum laborum ducimus, esse natus aliquam? Ea enim sint quo laborum voluptas rerum! Neque velit veritatis id nihil ab, cupiditate at, earum, reprehenderit distinctio nobis molestiae! Libero, numquam?Magni exercitationem nesciunt excepturi corrupti corporis repudiandae fugit hic doloremque iusto dolores facilis in rerum architecto, ab ut et quisquam ea repellat dicta distinctio aspernatur atque. Pariatur libero nam porro?", "email@mail.com", "www.facebook.com/user", "5586999999999", "www.instragram.com/user", "https://via.placeholder.com/400x300.png?text=Imagem+principal", "https://via.placeholder.com/400x300.png?text=Imagem+secundaria", "https://via.placeholder.com/400x300.png?text=Imagem+secundaria"];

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