"""Edita os cartoes de fonte/guia.html com seguranca. Uso:
  from ferramentas.editar import Guia
  g = Guia(); g.ver('dispepsia'); g.sub('dispepsia', 'texto velho', 'texto novo'); g.fonte('dispepsia', 'referencia com DOI'); g.salvar()
Cada troca exige achar o texto exatamente 1 vez. Nao usar aspas duplas retas no texto novo."""
import json
class Guia:
    def __init__(self, arq='fonte/guia.html'):
        self.arq = arq; self.s = open(arq, encoding='utf-8').read(); self.i = self.s.index('const FLOWS = ') + 14
        self.F, self.e = json.JSONDecoder().raw_decode(self.s[self.i:]); self.D = {f['id']: f for f in self.F}
    def listar(self, area=None):
        for f in self.F:
            if area is None or f['area'] == area: print(f['id'], '|', f['area'], '|', f['name'])
    def ver(self, id):
        f = self.D[id]; print(f['name'], '| rev', f.get('rev'), '\nFONTE:', f['source'])
        for p in f['steps']:
            print('*', p['title'])
            for b in p['bullets']: print('   -', b)
        for k in ('tree', 'refer', 'warnings'): print(k, json.dumps(f.get(k), ensure_ascii=False))
    def sub(self, id, a, b):
        t = json.dumps(self.D[id], ensure_ascii=False); assert t.count(a) == 1, (id, a, t.count(a)); self.D[id] = json.loads(t.replace(a, b))
    def passo(self, id, titulo): return next(p for p in self.D[id]['steps'] if p['title'].startswith(titulo))['bullets']
    def fonte(self, id, ref): self.D[id]['source'] += '; ' + ref
    def aviso(self, id, t): self.D[id].setdefault('warnings', []).append(t)
    def bruto(self, a, b):
        """Fora dos cartoes (calculadoras, ferramentas)."""
        assert self.s.count(a) == 1, (a, self.s.count(a)); self._grava(); self.s = self.s.replace(a, b); self.__reler()
    def _grava(self): self.s = self.s[:self.i] + json.dumps([self.D[f['id']] for f in self.F], ensure_ascii=False) + self.s[self.i + self.e:]
    def __reler(self):
        self.i = self.s.index('const FLOWS = ') + 14; self.F, self.e = json.JSONDecoder().raw_decode(self.s[self.i:]); self.D = {f['id']: f for f in self.F}
    def salvar(self): self._grava(); self.__reler(); open(self.arq, 'w', encoding='utf-8').write(self.s); print('salvo', len(self.s))
