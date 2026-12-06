# Black November 2026 (guardada para usar de novo)

Campanha de novembro de 2026, do briefing da Matraca (21/10/2026). Site e loja ficaram assim até o fim de 30/11/2026; em 05/12 o site passou para a promo de Natal.

## A campanha
- Cupom **IGOR** na loja: o livro SinalizaAção sai de **R$ 149,90 por R$ 99,90**, de 1/11 às 0h a 30/11 às 23h59 (Brasília). Um cupom por pedido, para qualquer pessoa. É o "cupom do artista": quem compra apoia o Igor Bucioli.
- **Marca-páginas** exclusivo de Signária, assinado pelo Igor e pelo Luciano, de presente.
- O mini-jogo dos animais levava ao cupom IGOR em vez dos 10% de desconto.
- Depois de 30/11 o cupom IGOR voltava a dar só frete grátis (texto da nota de preço do livro, que fica no `config.js` o ano todo).
- Selo da campanha nos botões "Comprar", placa por cima da arte do livro, bloco do cupom perto do preço, uma pergunta no FAQ do livro e, na loja, faixa e caixa da campanha, etiqueta na vitrine e lembrete do cupom no carrinho.

## O que está guardado aqui
- `site/config-campanha.js`: os blocos `utm`, `campanha`, `natal` e `recompensaAnimais` do `assets/js/config.js`, como estavam.
- `site/faq-pergunta-da-campanha.html`: a pergunta do FAQ da página SinalizaAção ("Como funciona a Black November?").
- `site/traducao-en-campanha.txt`: as linhas em inglês dessa campanha (`assets/js/traducao-en.js`).
- `loja/inclusivr-visual.php.txt` e `loja/inclusivr-cupom-carrinho.php.txt`: os dois plugins da loja com a campanha (gravados como `.txt` para nunca serem executados). A campanha da loja está no bloco `IVL_CAMPANHA` do primeiro (nome, cupom, produto, datas, texto do artista e do brinde).
- A imagem do marca-páginas continua em `assets/img/campanha/` (ela também vale para o Natal).
- Tudo o mais (HTML de todas as páginas, CSS, imagens, a prévia da loja) está no commit **`75c326b`**, o último com a Black November: `git checkout 75c326b` ou `https://github.com/inclusivr-ux/inclusisitenovo2/tree/75c326b`.

## Como reusar no ano que vem
**Site** (`assets/js/config.js`):
1. Troque, dentro de `campanha`, o `id`, o `nome`, o `inicio`, o `fim`, a `chamada` (com a data final) e o `brinde`. Confira o preço (`preco`) e o cupom.
2. Acerte as datas e os textos de `recursos.recompensaAnimais.campanha` (mini-jogo).
3. Troque a pergunta do FAQ da página SinalizaAção (modelo em `site/faq-pergunta-da-campanha.html`) e acrescente as traduções em inglês no `assets/js/traducao-en.js` (modelo em `site/traducao-en-campanha.txt`).
4. A campanha liga e desliga sozinha pelas datas. Para ver antes: `?campanha=previa` no fim do endereço.

**Loja** (plugin `inclusivr-visual.php`, no servidor da loja): edite `IVL_CAMPANHA` (`nome`, `inicio`, `fim`, `fim_txt`, e `cupom`/`produto` se mudarem), suba o `IVL_VERSAO` se o CSS mudar e siga o passo a passo de publicação do `loja/LEIA-ME.md` (comparar com o servidor, backup, enviar, limpar o cache, conferir, regenerar a prévia). O cupom em si é criado no WooCommerce (no banco da loja, não aqui).

## Antes de publicar, de novo
- Conferir se o preço "de/por" do site bate com o da loja (em 2026 a loja cobrava R$ 179,90 com R$ 80 de cupom, e o site dizia "de R$ 149,90").
- Confirmar datas, estoque do marca-páginas e se o cupom continua o mesmo.
