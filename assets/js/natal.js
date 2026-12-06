/* InclusiVR — Natal em Signária 2026
   Liga a camada de Natal (natal.css) só enquanto a campanha "natal-2026" do config.js
   estiver no período (ou com ?campanha=previa). Depois do fim, o site volta ao normal
   sozinho. Os enfeites ficam escondidos do leitor de tela; as luzinhas só piscam se o aparelho não pedir "reduzir movimento". */
(function () {
  'use strict';
  var C = window.INCLUSIVR_CONFIG || {};
  var IVR = window.InclusiVR || {};
  var camp = C.campanha || {};
  if (!IVR.campanhaAtiva || camp.id !== 'natal-2026') return;
  document.documentElement.classList.add('natal');

  /* o primeiro bloco de cada página (topo do início, "abertura" do livro e de Quem somos, topo do app, do blog e do contato) */
  var hero = document.querySelector('main > section:first-of-type') || document.querySelector('.hero');
  if (!hero) return;
  function enfeite(classe) {
    var el = document.createElement('div');
    el.className = classe;
    el.setAttribute('aria-hidden', 'true');
    return el;
  }
  hero.insertBefore(enfeite('natal-flocos'), hero.firstChild);
  /* bloco inicial da página inicial (.hero): festões de luzinhas penduradas; nas outras páginas, o fio em zigue-zague de sempre */
  var luzes = enfeite(hero.classList.contains('hero') ? 'natal-luzes natal-luzes--festao' : 'natal-luzes');
  luzes.innerHTML = '<i class="la"></i><i class="lb"></i><i class="lc"></i>';
  hero.insertBefore(luzes, hero.firstChild);
  hero.appendChild(enfeite('natal-neve'));

  /* enfeites pendurados por fios (bolinhas ou estrelinhas, pinheirinhos e floquinhos).
     Cada fio nasce exatamente onde o branco começa: na borda ondulada de neve do bloco inicial (onda = true) o ponto muda de um fio para o outro
     (os valores g são a altura da borda de neve no desenho de 400x40 px: --g/40 da altura da neve); em borda reta o fio sai do topo do bloco. */
  function pendurados(tipo, onda) {
    var seq = tipo === 'bolas' ? ['b1', 'b2', 'b3', 'b4', 'b3', 'b1', 'b2'] : ['estrela', 'pa', 'floco', 'estrela', 'pb', 'floco', 'pa'];
    var pos = [18, 142, 262, 378], g = [10.4, 29.4, 10.2, 29.2];
    var el = enfeite('natal-pend' + (onda ? ' natal-pend--onda' : ''));
    var larg = Math.max(window.innerWidth || 0, (window.screen && window.screen.width) || 0, 1280);
    var k = 0;
    for (var t = 0; t * 480 < larg; t++) {
      for (var j = 0; j < pos.length; j++, k++) {
        var it = document.createElement('i');
        it.className = 'natal-pend__i natal-pend__i--' + seq[k % seq.length];
        it.style.setProperty('--x', (t * 480 + pos[j]) + 'px');
        it.style.setProperty('--g', g[j]);
        el.appendChild(it);
      }
    }
    return el;
  }

  /* placa piscante "Promo de Natal!" nos botões de compra pequenos (cabeçalho e menu do celular) */
  var placa = camp.placaNatal || 'Promo de Natal!';
  var nomes = document.querySelectorAll('.botao--sm [data-campanha-nome]');
  for (var i = 0; i < nomes.length; i++) nomes[i].textContent = placa;

  /* bolinhas penduradas no começo da seção do livro, na página inicial */
  var livro = document.querySelector('.livro-inicio-secao');
  if (livro) livro.insertBefore(pendurados('bolas', true), livro.firstChild);

  /* mais enfeites, um por bloco da página inicial (parados e escondidos do leitor de tela) */
  var extras = [
    ['.livro-inicio-secao', 'natal-presentes'],
    ['.cena-signaria', 'natal-boneco'],
    ['#baixar-cartas', 'natal-boneco natal-boneco--chao'],
    ['.futuro', 'natal-flocos-fundo natal-flocos-fundo--cheio'],
    ['#produtos', 'natal-flocos-fundo natal-flocos-fundo--cheio'],
    ['.somos', 'natal-bandeirolas'],
    ['.fale', 'natal-meias']
  ];
  extras.forEach(function (par) {
    var bloco = document.querySelector(par[0]);
    if (bloco) bloco.appendChild(enfeite(par[1]));
  });

  /* páginas internas: um enfeite por bloco, conforme a cor do fundo (a página inicial já tem os seus acima) */
  if (!document.querySelector('.cena-signaria')) {
    var escuroRe = /sup-(noite|indigo|roxo-profundo)/;
    /* variedade: cada tipo de enfeite tem o seu rodízio e, entre os blocos sem bolinhas, um sim e um não */
    var rodizioEscuro = ['natal-pinheirinhos', 'natal-penduricalhos', 'natal-flocos-fundo', 'natal-penduricalhos'];
    var rodizioClaro = ['natal-penduricalhos', 'natal-flocos-fundo', 'natal-penduricalhos'];
    var ie = 0, ic = 0, vez = 0, degrau = 0;
    var blocos = document.querySelectorAll('main > section.secao');
    for (var b = 0; b < blocos.length; b++) {
      var bloco = blocos[b];
      if (bloco === hero || bloco.classList.contains('vr-imersao') || bloco.classList.contains('campanha-secao') || bloco.classList.contains('secao--compacta') || bloco.querySelector('[class^="natal-"]')) continue;
      var fecha = bloco.classList.contains('fechamento');
      if (fecha) continue; /* o presente do canto ficava solto perto do rodapé: saiu */
      var escuro = escuroRe.test(bloco.className);
      var antes = bloco.previousElementSibling;
      var antesEscuro = antes && escuroRe.test(antes.className);
      /* fundo claro logo depois de um bloco escuro: começa com bolinhas e alterna com estrelinhas/floquinhos;
         o fio nasce onde o branco começa (segue a onda de neve se o bloco de cima é o inicial; senão sai do topo do bloco) */
      if (!escuro && antesEscuro) { bloco.appendChild(pendurados(degrau++ % 2 === 0 ? 'bolas' : 'penduricalhos', antes === hero)); continue; }
      if (vez++ % 2 === 1) continue;
      var tipo = escuro ? rodizioEscuro[ie++ % rodizioEscuro.length] : rodizioClaro[ic++ % rodizioClaro.length];
      bloco.appendChild(tipo === 'natal-penduricalhos' ? pendurados('penduricalhos', false) : enfeite(tipo + (tipo === 'natal-flocos-fundo' && !escuro ? ' natal-flocos-fundo--claro' : '')));
    }
  }

  /* urso da linha do tempo (Quem somos): gorro, laço no potinho de mel e presentes ao lado */
  var urso = document.querySelector('.historia__urso');
  if (urso && urso.parentNode) {
    var caixa = document.createElement('span');
    caixa.className = 'urso-natal';
    urso.parentNode.insertBefore(caixa, urso);
    caixa.appendChild(urso);
    ['chifres', 'laco', 'presentes'].forEach(function (nome) {
      var i = document.createElement('i');
      i.className = 'urso-natal__' + nome;
      i.setAttribute('aria-hidden', 'true');
      caixa.appendChild(i);
    });
  }

  /* azevinho na quina da cartela da cena da cidade */
  var cartela = document.querySelector('.cena-signaria__cartela');
  if (cartela) cartela.appendChild(enfeite('natal-azevinho'));

  /* rodapé: pinheiros nevados no alto e um recado de boas festas (texto de verdade, não fica escondido) */
  var rodape = document.querySelector('footer.rodape');
  if (rodape) {
    var caca = rodape.querySelector('.caca');
    (caca || rodape).appendChild(enfeite('natal-pinheiros'));
    var frase = rodape.querySelector('.rodape__frase');
    if (frase) {
      var boas = document.createElement('p');
      boas.className = 'rodape__natal';
      boas.textContent = 'Feliz Natal da equipe InclusiVR!';
      frase.parentNode.insertBefore(boas, frase.nextSibling);
    }
  }
})();
