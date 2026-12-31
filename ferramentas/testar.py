"""Abre cada cartao na largura de celular e procura erro, link morto, texto cru e tela larga.
Uso: python3 ferramentas/testar.py [arquivo]   (padrao: fonte/guia.html). Esperado: tudo vazio."""
import json, re, sys, os, tempfile
from playwright.sync_api import sync_playwright
arq = sys.argv[1] if len(sys.argv) > 1 else 'fonte/guia.html'; s = open(arq, encoding='utf-8').read()
i = s.index('const FLOWS = ') + 14; F, _ = json.JSONDecoder().raw_decode(s[i:])
ids = sorted({f['id'] for f in F} | set(re.findall(r"\[\[([\w-]+)\|", s)))
tmp = os.path.join(tempfile.mkdtemp(), 'g.html'); open(tmp, 'w', encoding='utf-8').write(s if '<html' in s[:300].lower() else '<!doctype html><html><head><meta charset="utf-8"></head><body>' + s + '</body></html>')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); er, morto, largo, cru = [], [], [], []
    pg.on('pageerror', lambda e: er.append(str(e))); pg.goto('file://' + tmp)
    def ir(h): pg.evaluate("h=>{location.hash=h}", h); pg.wait_for_timeout(25)
    for x in ids:
        ir('area=Orto'); base = pg.inner_text('#main')[:60]; ir(x); t = pg.inner_text('#main')
        if t[:60] == base: morto.append(x)
        if '[[' in t: cru.append(x)
        if pg.evaluate("document.documentElement.scrollWidth") > 390: largo.append(x)
    print('telas', len(ids), '| mortos', morto, '| texto cru', cru, '| largos', largo, '| erros', er); b.close()
