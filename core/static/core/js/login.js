const checkbox = document.getElementById("permanecer-logado");
const mensagem = document.getElementById("ajuda-permanecer-logado");

mensagem.textContent = "Marque esta opção se você deseja permanecer logado.";

checkbox.addEventListener("change", function () {
    if (checkbox.checked) {
        mensagem.textContent = "Você permanecerá logado mesmo após fechar o navegador.";

        localStorage.setItem("permanecerLogado", "true");
    } else {
        mensagem.textContent = "Marque esta opção se você deseja permanecer logado.";

        localStorage.removeItem("permanecerLogado");
    }
});