import json, os, subprocess, sys, tempfile, unittest
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills", "hilo-rector", "scripts", "hilo.py")
def c(s, *a, env=None):
    p = subprocess.run([sys.executable, R, s, *map(str, a)], capture_output=True, text=True, env={**os.environ, **(env or {})}); return p.returncode, (p.stdout + p.stderr).strip()
class T(unittest.TestCase):
    def test_referencias(self):
        d=os.path.join(os.path.dirname(R),'..','references')
        for n in ('tiempo','espacio','energia','bitacora','patron'):
            with open(f'{d}/{n}.md',encoding='utf-8') as f: self.assertIn(f'scripts/hilo.py {n}',f.read())
    def test_puerta(self): self.assertEqual(c('nada')[0],1)
    def test_entre(self): self.assertEqual(c("tiempo","entre","2026-12-31T23:30-03:00","2027-01-01T03:00Z")[1],"30 minutos")
    def test_marca(self):
        with tempfile.TemporaryDirectory() as d:
            e={"TIEMPO_MARCAS":d+"/m"}; c("tiempo","marca","a",env=e); self.assertRegex(c("tiempo","desde","a",env=e)[1],r"^\d segundos?$"); self.assertEqual(c("tiempo","desde","b",env=e)[0],1)
    def test_zona(self): self.assertEqual(c("tiempo","ahora","--zona","Nada/Nada")[0],1); self.assertIn("-03:00",c("tiempo","ahora","--zona","America/Argentina/Buenos_Aires")[1])
    def test_tierra(self): self.assertEqual(c("espacio","tierra",0,0,0,1)[1],"111195.1 m, rumbo 90° (E)"); self.assertEqual(c("espacio","tierra",-38,-57.5,-38,-57.5)[0],0); self.assertEqual(c("espacio","tierra",-98,0,0,0)[0],1)
    def test_eco(self): self.assertEqual(c("espacio","eco",.01)[1],"1.717 m")
    def test_ubicar(self): self.assertEqual(c("espacio","ubicar","0,0,5","6,0,5","0,8,5")[1],"x=3.00 y=4.00, desacuerdo máximo 0.00"); self.assertEqual(c("espacio","ubicar","0,0,1","1,0,1","2,0,1")[0],1); self.assertIn("x=0.00 y=0.00",c("espacio","ubicar","-3,0,3","0,4,4","3,0,3")[1])
    def test_bateria(self): self.assertEqual(c("energia","bateria",36,4.4,100)[1],"158 Wh; a 100 W dura 1.3 h usando el 80%"); self.assertEqual(c("energia","bateria",36,4,0)[0],1)
    def test_ritmo(self): self.assertEqual(c("energia","ritmo",50,"2027-01-01T10:00",40,"2027-01-01T12:00")[1],"-5.0 % por hora; quedan 8.0 h")
    def test_mover(self): self.assertEqual(c("energia","mover",20,1)[1],"10.0 J")
    def test_bitacora(self):
        with tempfile.TemporaryDirectory() as d:
            e={"BITACORA":d+"/b.md"}; self.assertEqual(c("bitacora","ultimas",env=e)[1],"Sin resultados")
            c("bitacora","anotar","Robot","Orugas\n## falsa",env=e); c("bitacora","anotar","Música","afinación","--estado","decidido","--sigue","probar",env=e)
            self.assertIn("SIGUE: probar",c("bitacora","buscar","MUSICA afinacion",env=e)[1]); self.assertEqual(c("bitacora","ultimas",9,env=e)[1].count("\n## ")+1,2)
    def test_patron(self):
        with tempfile.TemporaryDirectory() as d:
            def g(n,**k):
                with open(f'{d}/{n}','w',encoding='utf-8') as f: json.dump(k,f)
                return f'{d}/{n}'
            t=dict(tema='T',estado='confirmado',**{k:k for k in 'origen influye medida recursos alternativa otros registro cambio'.split()})
            a=g('a',**t); b=g('b',**dict(reversed(list({**t,'medida':'  MEDIDA '}.items())))); x=g('x',**{**t,'medida':'otra'})
            ra=c('patron','leer',a,env={'PYTHONHASHSEED':'1','TZ':'UTC'}); rb=c('patron','leer',b,env={'PYTHONHASHSEED':'99','TZ':'Asia/Tokyo','LC_ALL':'C'})
            self.assertEqual(ra,rb); self.assertIn('Probar en chico',ra[1])
            self.assertEqual(c('patron','comparar',a,b)[1],'Es el mismo razonamiento'); self.assertEqual(c('patron','comparar',a,x)[1],'Cambió: medida')
            p,q=(c('patron','leer',f)[1].splitlines()[0].split()[1:] for f in (a,x)); self.assertEqual([i for i in range(8) if p[i]!=q[i]],[2])
            self.assertIn('hipótesis',c('patron','leer',g('h',**{**t,'estado':'hipotesis'}))[1]); self.assertIn('Medir',c('patron','leer',g('m',**{**t,'medida':''}))[1])
            self.assertEqual(c('patron','leer',g('z',raro=1))[0],1)
    def test_sello_fijo(self): self.assertIn('465f413f5e5f6f0dc4ae35da58c00250410382f718de46c3d998c66d65cd6810',c('patron','leer',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ejemplos','robot.json'))[1])
unittest.main()
