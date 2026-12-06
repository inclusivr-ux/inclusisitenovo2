# Site de Natal da InclusiVR (2026)

Camada de Natal "Natal em Signária" do site da InclusiVR. Desde 06/12/2026 ela faz parte deste repositório (`inclusisitenovo2`): o site principal e o do Natal são o mesmo código, e a camada só aparece nas datas da campanha. Antes ela vivia no repositório `sitenatal`, que ficou apenas como cópia de prévia e não recebe mais mudanças.

## Como funciona
- A camada de Natal liga sozinha: `assets/js/natal.js` só acrescenta a classe `natal` ao `<html>` enquanto a campanha `natal-2026` de `assets/js/config.js` estiver ativa (de 05/12/2026 a 31/12/2026, horário de Brasília; datas confirmadas pela equipe em 06/12). Fora do período, o site volta ao normal.
- Para ver a camada fora do período, abra qualquer página com `?campanha=previa` no fim do endereço.
- Todo o visual fica em `assets/css/natal.css` e `assets/img/natal/` (SVGs próprios). Os enfeites são elementos `aria-hidden` criados pelo `natal.js`, escondidos do leitor de tela e na impressão. As luzinhas piscam devagar, mas ficam paradas se o aparelho pedir "reduzir movimento".

## Oferta
Livro por R$ 99,90 com o cupom IGOR ("de R$ 149,90"), configurada em `campanha` no `config.js`. O marca-páginas de Signária vai de presente na promoção (`brinde` no `config.js`, com a frase também no FAQ da página SinalizaAção). A frase de prazo de entrega (`natal.texto`) está vazia.

## O que a camada acrescentou ao site
- Novos: `assets/css/natal.css`, `assets/js/natal.js`, `assets/img/natal/`.
- Alterados: todas as páginas HTML (link do CSS e do JS, utm `natal-2026`), `assets/js/config.js`, `assets/js/animacoes.js` (gorro na abelha) e `assets/js/traducao-en.js` (textos em inglês). A página inicial ganha a etiqueta "Natal em Signária", o gorro da Aia e o azevinho do Seu Zé.

## Pendências antes de publicar
- Aprovação do Igor sobre as ilustrações (gorro da Aia, azevinho do Seu Zé, cachecol da onça, chifres do urso) e da equipe sobre o gorro na logo.
- Pausa das luzinhas que piscam (critério de acessibilidade WCAG 2.2.2).
- Preço da loja (R$ 179,90 com cupom de R$ 80) diferente do "de R$ 149,90" do site.
- A loja (loja.inclusivr.com.br) ainda não tem a camada de Natal.
