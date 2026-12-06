"""Genera el panel de captación (Markdown) a partir de /api/stats. Uso: python3 tools/panel.py stats.json > panel.md"""
import json,sys,datetime
s=json.load(open(sys.argv[1]));c=s.get('canales',{});cap=s.get('captacion',{});m=cap.get('meta',{'visitantes':100,'guias':20,'interesadosPro':5})
t=s.get('total',{});pd=s.get('porDia',{})
# Los ref arbitrarios con 1 sola visita se agrupan para que nadie pueda escribir texto en el panel público
CON=set("google bing duckduckgo yahoo ecosia facebook instagram reddit airbnb linkedin x whatsapp telegram github ia rankia forocoches directo otro guia test interno".split())
g={}
for k,v in c.items():
    kk=k if (k in CON or v['visitas']>=2 or k.startswith(('fb','reddit','asoc','blog','dir'))) else 'otros-ref'
    a_=g.setdefault(kk,{'visitas':0,'guias':0,'interesadosPro':0})
    for f in a_:a_[f]+=v[f]
c=g
hoy=datetime.date.today();d7=[(hoy-datetime.timedelta(i)).isoformat() for i in range(7)]
def win(days,pre):return sum(v for d in days for k,v in pd.get(d,{}).items() if k.startswith(pre+'_') and k[len(pre)+1:] not in('test','interno'))
def bar(a,b):n=min(10,int(10*a/b)) if b else 0;return '▓'*n+'░'*(10-n)
L=["# 📊 Panel de captación de HolaHuésped","",f"Actualizado: {s.get('generado','')[:16].replace('T',' ')} UTC · solo contadores anónimos agregados (sin cookies, sin IP).","",
"## Objetivos experimentales","","| Métrica | Actual | Meta | Progreso | Últimos 7 días |","|---|---:|---:|---|---:|"]
for lab,k,pre in [("Visitantes (sesiones)","visitantes","src"),("Guías creadas","guias","gsrc"),("Interesados en pagar Pro","interesadosPro","psrc")]:
    a=cap.get(k,0);L.append(f"| {lab} | {a} | {m[k]} | {bar(a,m[k])} | {win(d7,pre)} |")
L+=["","## Canales","","| Canal | Visitas | Guías | Interesados Pro | Conversión a guía |","|---|---:|---:|---:|---:|"]
for k,v in sorted(c.items(),key=lambda x:(-x[1]['visitas'],-x[1]['guias'])):
    conv=f"{100*v['guias']/v['visitas']:.0f} %" if v['visitas'] else "–"
    L.append(f"| {k}{' (excluido)' if k in('test','interno') else ''} | {v['visitas']} | {v['guias']} | {v['interesadosPro']} | {conv} |")
if not c:L.append("| (sin datos todavía) | | | | |")
seo={k[4:]:v for k,v in t.items() if k.startswith('seo_')}
L+=["","## Otras señales","",f"- Guías abiertas por huéspedes (bucle viral): {t.get('guia_vista',0)}",f"- Clics en «Pro»: {t.get('pro_clic',0)} · votos de precio: "+", ".join(f"{p} €: {t.get('pago_'+p,0)}" for p in ['0','9','19','29','49'])]
if seo:L.append("- Visitas a páginas de recursos: "+", ".join(f"{k}: {v}" for k,v in sorted(seo.items(),key=lambda x:-x[1])))
L+=["","Pruebas propias: abrir la web con `?ref=test` (se excluye) o una vez con `?notrack=1` (deja de contar ese navegador)."]
print("\n".join(L))
