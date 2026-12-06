# Campanhas guardadas

Cada pasta aqui guarda uma campanha que já passou, para reaproveitar no ano seguinte. Esta pasta é só do repositório: **não vai para o `public_html`** (o `.htaccess` dela nega tudo, como na pasta `loja/`).

| Pasta | Campanha | Marcação (tag) com o site e a loja inteiros |
| --- | --- | --- |
| `black-november-2026/` | Black November 2026: cupom IGOR, livro de R$ 149,90 por R$ 99,90, de 1 a 30/11/2026 | `black-november-2026` |

Para ver o site e a loja exatamente como estavam: `git checkout black-november-2026` (ou, no GitHub, escolha a marcação `black-november-2026` no seletor de branches e tags). Para pegar um arquivo só: `git show black-november-2026:caminho/do/arquivo`.
