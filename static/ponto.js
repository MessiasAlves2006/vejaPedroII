document.addEventListener('DOMContentLoaded', () => {
    const pontoId = window.location.pathname.split('/').pop();
    fetch(`/ponto/json/${pontoId}`)
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return response.json();
    })
    .then(data => {
        // Loga o objeto completo para verificar sua estrutura
        console.log(data);

        // Verifica se a propriedade 'ponto' existe
        if (data.ponto) {
            const ponto = data.ponto;

            document.getElementById('nome').textContent = ponto.nome;
            document.getElementById('descricao').textContent = ponto.descricao;
            document.getElementById('distancia').textContent = `${ponto.distancia} km`;
            document.getElementById('tempo').textContent = `${ponto.tempo_passeio} hrs`;

            // Montar a URL correta para as imagens
            const baseUrl = '/';
            const imglow = "/static/img/";

            const primeiraImagem = document.getElementById('primeiraImagem');
            const segundaImagem = document.getElementById('segundaImagem');
            const terceiraImagem = document.getElementById('terceiraImagem');

            // Configurar src e data-src
            primeiraImagem.src = imglow + ponto.fotos1;
            segundaImagem.src = imglow + ponto.fotos2;
            terceiraImagem.src = imglow + ponto.fotos3;

            primeiraImagem.setAttribute('data-src', baseUrl + ponto.fotos1);
            segundaImagem.setAttribute('data-src', baseUrl + ponto.fotos2);
            terceiraImagem.setAttribute('data-src', baseUrl + ponto.fotos3);

            // Configurar href
            document.getElementById('primeiraimagem').href = baseUrl + ponto.fotos1;
            document.getElementById('segundaimagem').href = baseUrl + ponto.fotos2;
            document.getElementById('terceiraimagem').href = baseUrl + ponto.fotos3;

            // Forçar o lazyload a processar as novas imagens
            if ('lazySizes' in window) {
                lazySizes.loader.unveil(primeiraImagem);
                lazySizes.loader.unveil(segundaImagem);
                lazySizes.loader.unveil(terceiraImagem);
            }

            // Montar a mensagem para WhatsApp
            const nomeLocal = ponto.nome;
            const mensagem = `Olá, vi sobre ${nomeLocal} no Veja Pedro II. Gostaria de obter informações sobre as opções de roteiros e como participar.`;
            const whatsappUrl = `https://wa.me/558694109118?text=${encodeURIComponent(mensagem)}`;
            document.getElementById('whatsapp').href = whatsappUrl;
            
             // Adicione os valores ao objeto global para acesso na função quantidadePessoas
             window.valoresPonto = {
                valorUmaPessoa: parseFloat(ponto.valor_uma_pessoa),
                valorDuasCincoPessoas: parseFloat(ponto.valor_duas_cinco_pessoas),
                valorSeisDezPessoas: parseFloat(ponto.valor_seis_dez_pessoas),
                valorAcimaDezPessoas: parseFloat(ponto.valor_acima_dez_pessoas)
            };
        
            atualizarPrecoPorSelecao();

        } else {
            console.log("A propriedade 'ponto' não foi encontrada no objeto retornado.");
        }
    })
    .catch(error => {
        console.error('Houve um problema com a requisição fetch:', error);
    });
});

function quantidadePessoas(delta) {
    const contadorElement = document.getElementById('contadorPessoas');
    let quantidade = parseInt(contadorElement.innerText) + delta;

    if (quantidade < 10) {
        quantidade = 10;
        document.getElementById('quantidadeSelect').value = '6-10';
        document.getElementById('controleAcimaDez').classList.add('d-none');
    }

    contadorElement.innerText = quantidade;
    atualizarPreco(quantidade);
}

function atualizarPreco(quantidade) {
    const precoElement = document.getElementById('preco');
    let preco = 0;

    if (quantidade === 1) {
        preco = window.valoresPonto.valorUmaPessoa;
    } else if (quantidade > 1 && quantidade <= 5) {
        preco = window.valoresPonto.valorDuasCincoPessoas;
    } else if (quantidade > 5 && quantidade <= 10) {
        preco = window.valoresPonto.valorSeisDezPessoas;
    } else if (quantidade > 10) {
        preco = window.valoresPonto.valorAcimaDezPessoas * quantidade;
    }

    precoElement.innerText = `R$ ${preco.toFixed(2)}`;
}

function atualizarPrecoPorSelecao() {
    const selectElement = document.getElementById('quantidadeSelect');
    const selectedValue = selectElement.value;
    const controleAcimaDez = document.getElementById('controleAcimaDez');
    const contadorElement = document.getElementById('contadorPessoas');

    if (selectedValue === 'acima10') {
        controleAcimaDez.classList.remove('d-none');
        contadorElement.innerText = 10; // Inicializa o contador manual com 10
        atualizarPreco(10);
    } else {
        controleAcimaDez.classList.add('d-none');
        contadorElement.innerText = 0; // Reseta o contador manual
        let quantidade = 0;
        if (selectedValue === '1') {
            quantidade = 1;
        } else if (selectedValue === '2-5') {
            quantidade = 5; // Usar o valor máximo do intervalo para calcular o preço
        } else if (selectedValue === '6-10') {
            quantidade = 10; // Usar o valor máximo do intervalo para calcular o preço
        }
        atualizarPreco(quantidade);
    }
}