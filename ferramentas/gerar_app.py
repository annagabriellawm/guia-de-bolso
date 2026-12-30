"""Gera o index.html do aplicativo a partir do index.html do artifact do Claude.
Uso: python3 ferramentas/gerar_app.py <index_do_artifact.html>   (rodar na raiz do repositorio)
Reaproveita do index.html atual o que nao muda: fontes embutidas, bibliotecas de PDF e cabecalho do app."""
import re, sys
velho = open('index.html', encoding='utf-8').read(); novo = open(sys.argv[1], encoding='utf-8').read()
def um(p, s, f=re.S):
    m = re.search(p, s, f); assert m, 'nao achei: ' + p; return m.group(0)
fontes = um(r"(?:@font-face\{[^}]*\}\n)+", velho)
libs = um(r'<script type="text/plain" id="lib-jspdf">.*?id="lib-fonte">.*?</script>\n', velho)
topo = um(r'<link rel="manifest".*?(?=<title>)', velho)
sw = um(r"<script>if \('serviceWorker' in navigator.*?</script>\n", velho)
pdf = um(r"const pdfLib = async.*?\n", velho)
# o artifact pode vir embrulhado em outra pagina: fica so o documento do guia
i = novo.rfind('<!DOCTYPE html>'); novo = re.sub(r'\s*</body></html>\s*$', '\n', novo[i:]) if i > 0 else novo
s = re.sub(r'<link[^>]*fonts\.g[^>]*>\n?', '', novo)
s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '<meta name="robots" content="noindex">\n<meta name="author" content="Anna Gabriella Wiggin">\n', s)
s = s.replace('<style>', '<style>\n' + fontes, 1)
s, n = re.subn(r'const pdfLib = \(\) =>.*?\n', lambda m: pdf, s, count=1); assert n == 1, 'pdfLib mudou'
k = s.index('<script>'); s = s[:k] + libs + s[k:]
s = s.replace('<title>', topo + '<title>', 1)
k = s.rindex('</body>'); s = s[:k] + sw + s[k:]
for x in ('Anna Gabriella Wiggin', 'const FLOWS = ', 'const VERSAO = '): assert x in s, 'faltou ' + x
assert 'fonts.googleapis' not in s
open('index.html', 'w', encoding='utf-8').write(s); print('ok', len(s), re.search(r"const VERSAO = '([\d-]+)'", s).group(1))
