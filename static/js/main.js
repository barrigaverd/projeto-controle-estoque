/*Esperar a pagina html carregar*/
document.addEventListener("DOMContentLoaded", function() {
    fetch("/produtos")
        .then(function(response) {
            return response.json();
        })
        .then(function(dados) {
            //Pegar o elemento da tabela (o tbody).
            tbody_element = document.querySelector("#corpo-tabela");
            //Limpar qualquer conteúdo que ele possa ter (boa prática).
            tbody_element.innerHTML = "";
            //Fazer um loop (iteração) em cada produto dentro do array dados.
            dados.forEach(function(produto) {
                
                //Para cada produto, criar uma nova linha de tabela (<tr>).
                let nova_linha = document.createElement("tr");

                //Dentro dessa linha, criar as colunas (<td>) com os dados do produto (ex: produto.nome, produto.categoria, etc.).
                nova_linha.innerHTML = `
                    <td>${produto.nome}</td>
                    <td>${produto.categoria}</td>
                    <td>${produto.quantidade}</td>
                    <td>${produto.preco_venda}</td>
                `;

                //Adicionar essa nova linha ao tbody.
                tbody_element.appendChild(nova_linha);
            });
        })
});