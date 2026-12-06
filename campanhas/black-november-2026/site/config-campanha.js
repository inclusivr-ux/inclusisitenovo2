/* =============================================================================
   BLACK NOVEMBER 2026: blocos do assets/js/config.js (como estavam em 26/11/2026)
   -----------------------------------------------------------------------------
   Este arquivo não é carregado pelo site: é só a cópia guardada para o ano que vem.
   Para reusar, copie cada bloco para o config.js (no lugar do bloco de mesmo nome),
   troque datas e textos e confira o preço. Ver LEIA-ME.md desta pasta.
   Blocos: utm, campanha, natal, recompensaAnimais (dentro de recursos).
   ============================================================================= */



/* ----- utm ----- */
     Cada botão já manda o seu nome em utm_content (ex.: "hero", "cabecalho"). */
  utm: { source: 'site', medium: 'botao', campaign: 'relancamento-2026' },

/* ----- campanha e natal ----- */
  /* ---------------------------------------------------------------------------
     CAMPANHA: BLACK NOVEMBER 2026 (briefing da Matraca, 21/10/2026)
     Com o cupom IGOR, o livro sai de R$ 149,90 por R$ 99,90, de 1/11 às 0h até
     30/11 às 23h59. Um cupom por pedido; vale para qualquer pessoa.
     Durante a campanha aparecem: o selo nos botões "Comprar", a placa por cima da
     arte do livro, o bloco do cupom com o marca-páginas de presente e o prêmio do
     mini-jogo dos animais (que em novembro leva ao cupom IGOR).
     Vale só entre "inicio" e "fim" (horário de Brasília). Depois do fim, tudo some
     sozinho. Para ver antes, abra qualquer página com ?campanha=previa no fim do endereço.
     Nos textos, {cupom} vira o código do cupom em destaque.
     --------------------------------------------------------------------------- */
  campanha: {
    ativa: true,
    id: 'black-november-2026',
    nome: 'Black November',
    inicio: '2026-11-01T00:00:00-03:00',
    fim: '2026-11-30T23:59:59-03:00',
    cupom: 'IGOR',
    /* Durante a campanha, o preço mostrado no site muda para este: */
    preco: { de: 'R$ 149,90', por: 'R$ 99,90' },
    /* O cupom aparece em destaque ao lado do preço ("com o cupom IGOR"); a nota completa a informação. */
    notaPreco: 'Um cupom por pedido. O valor final aparece na loja.',
    chamada: 'Black November: com o cupom {cupom}, o livro sai de R$ 149,90 por R$ 99,90 até 30 de novembro.',
    cupomHistoria: '{cupom} é o cupom do artista: quem compra com ele apoia o Igor Bucioli, o artista surdo que desenhou o livro.',
    /* Caixa da campanha no botão "Livro SinalizaAção" do topo do início:
       'abaixo' = logo abaixo do botão (pedido de 28/10); 'acima' = no canto de cima do botão. */
    seloTopoInicio: 'abaixo',
    /* Presente da campanha (aparece com a imagem do marca-páginas). Deixe '' para esconder. */
    brinde: 'De presente: um marca-páginas exclusivo de Signária, assinado pelo Igor e pelo Luciano.'
  },

  /* Natal: quando as datas de corte da entrega forem definidas, escreva a frase aqui.
     Ela aparece perto do preço entre "inicio" e "fim". Exemplo (sugestão do briefing,
     ainda sem confirmar): 'Para chegar antes do Natal pelo Módico, peça até 2/12.' */
  natal: {
    inicio: '2026-11-16T00:00:00-03:00',
    fim: '2026-12-24T23:59:59-03:00',
    texto: ''
  },


/* ----- recursos.recompensaAnimais (mini-jogo dos animais) ----- */
    /* Prêmio de quem encontra os 5 animais. A pessoa tira um print da tela do
       prêmio e envia para a equipe, que confere e manda o cupom. */
    recompensaAnimais: {
      /* Frase no rodapé. O que estiver entre *asteriscos* fica em destaque. */
      chamada: 'Encontre os cinco e ganhe *10% de desconto* em todos os produtos da loja.',
      titulo: 'Você encontrou os 5 animais!',
      desconto: '10% de desconto',
      texto: 'Seu Zé agradece a ajuda! Você ganhou 10% de desconto em todos os produtos da loja InclusiVR.',
      instrucoes: 'Tire um print desta tela e envie para a equipe da InclusiVR. Válido 1 vez por CPF.',
      mensagemWhatsapp: 'Olá, InclusiVR! Encontrei os 5 animais no site e quero meu cupom de 10%. Vou mandar o print.',
      /* Durante a campanha, o mini-jogo leva ao cupom da campanha (briefing da Matraca).
         Para manter os 10% também em novembro, troque o bloco abaixo por: campanha: null */
      campanha: {
        chamada: 'Encontre os cinco animais: em novembro, o prêmio é o cupom *{cupom}*, com o livro por R$ 99,90.',
        desconto: 'Cupom {cupom}',
        texto: 'Seu Zé agradece a ajuda! Em novembro, o presente dele é o cupom {cupom}: com ele, o livro SinalizaAção sai por R$ 99,90 até 30 de novembro.',
        instrucoes: 'É só usar o cupom {cupom} na loja. Um cupom por pedido.'
      }
    },
