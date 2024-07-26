document.addEventListener('DOMContentLoaded', () => {
    const pontoId = window.location.pathname.split('/').pop(); // Obtém o nome do ponto da URL

    fetch(`api/ponto/${pontoId}`)
        .then(response => response.json())
        .then(data => {
            // Atualiza o conteúdo da página com os dados recebidos
            document.getElementById('nomePonto').textContent = data.nome;
            document.getElementById('descricao').textContent = data.descricao;
            document.getElementById('distancia').textContent = `${data.distancia} km`;

            // Atualiza as imagens do carousel
            const carouselItems = document.querySelectorAll('.carousel-item img');
            carouselItems[0].src = data.fotos1;
            carouselItems[1].src = data.fotos2;
            carouselItems[2].src = data.fotos3;

            function quantidadePessoas(inc) {
                let quantidade = parseInt(document.getElementById('contadorPessoas').textContent, 10);
                quantidade += inc;
                if (quantidade < 0) quantidade = 0; // Não permite número negativo
                document.getElementById('contadorPessoas').textContent = quantidade;
                atualizarPreco();
            }

            // Configura a calculadora de preços
            const precoElement = document.getElementById('preco');
            const contadorPessoas = document.getElementById('contadorPessoas');
            
            function atualizarPreco() {
                const quantidade = parseInt(contadorPessoas.textContent, 10);
                let preco;
                if (quantidade === 1) {
                    preco = data.valor_uma_pessoa;
                } else if (quantidade >= 2 && quantidade <= 5) {
                    preco = data.valor_duas_cinco_pessoas;
                } else if (quantidade >= 6 && quantidade <= 10) {
                    preco = data.valor_seis_dez_pessoas;
                } else {
                    preco = data.valor_acima_dez_pessoas;
                }
                precoElement.textContent = `R$ ${preco}`;
            }

            document.querySelector('button[onclick="quantidadePessoas(-1)"]').addEventListener('click', () => {
                let quantidade = parseInt(contadorPessoas.textContent, 10);
                if (quantidade > 0) {
                    quantidade -= 1;
                    contadorPessoas.textContent = quantidade;
                    atualizarPreco();
                }
            });

            document.querySelector('button[onclick="quantidadePessoas(1)"]').addEventListener('click', () => {
                let quantidade = parseInt(contadorPessoas.textContent, 10);
                quantidade += 1;
                contadorPessoas.textContent = quantidade;
                atualizarPreco();
            });

            // Inicializa o preço
            atualizarPreco();
        })
        .catch(error => console.error('Erro ao carregar os dados do ponto:', error));
});
