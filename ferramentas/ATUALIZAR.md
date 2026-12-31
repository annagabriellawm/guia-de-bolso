# Como atualizar o app público

- App: https://guia-de-bolso-do-generalista.netlify.app/ (Netlify, plano gratuito, projeto público)
- Repositório: annagabriellawm/guia-de-bolso, branch `main`. O Netlify publica sozinho a cada envio (sem comando de build).
- Fonte do conteúdo: artifact "Guia de bolso do generalista" no Claude, https://claude.ai/artifact/XhQQK9TwCDA6bYRaGxdHMH. Editar lá, nunca direto aqui.

## Passos
1. Baixar o `index.html` atual do artifact.
2. Se o conteúdo mudou, atualizar `const VERSAO = 'AAAA-MM-DD'` no artifact (data mostrada no app; após 3 meses aparece aviso de versão antiga).
3. Na raiz do repositório: `python3 ferramentas/gerar_app.py <index_do_artifact.html>`
4. Conferir no navegador: início, busca por "presao" (o 1º é Hipertensão), um fluxograma, uma calculadora, um PDF, sem internet.
5. Enviar para `main` e testar o endereço do Netlify depois de cerca de 1 minuto.

## Não mudar
- O endereço do Netlify: favoritos e anotações ficam presos a ele.
- `sw.js` (funcionamento sem internet), `manifest.webmanifest` e ícones, salvo necessidade.
- A barra inferior sobe só em `.netlify.app`, por causa do selo do plano gratuito.

## Observações
- GitHub Pages ativo e sem limite de créditos: https://annagabriellawm.github.io/guia-de-bolso/ (cópia sempre atual, útil quando o Netlify parar).
- Netlify gratuito: 300 créditos por mês, 15 por publicação (cerca de 20 envios).
- Repositório público: não colocar dados de pacientes, senhas ou anotações pessoais.

## Fonte e ferramentas (30/12/2026)
- `fonte/guia.html`: copia do index.html do artifact. Editar aqui, atualizar o artifact com ela e so depois gerar o app.
- `ferramentas/editar.py`: troca texto dos cartoes com conferencia. `ferramentas/testar.py`: testa todas as telas.
- `ferramentas/CONFERENCIA.md`: o que ja foi conferido contra a fonte e o que falta.
- Um unico push por rodada: cada push gasta creditos do plano gratis do Netlify.
- Repositorio publico: nada de paciente, senha ou dado pessoal.
