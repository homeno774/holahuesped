import json,html,pathlib,sys,importlib.util
B=pathlib.Path(__file__).resolve().parent.parent;T=json.load(open(B/'tools/T.json'))
BASE=sys.argv[1] if len(sys.argv)>1 else 'https://holahuesped.netlify.app'
OUT=B/'site/public';OUT.mkdir(parents=True,exist_ok=True)
LN={"es":"Español","en":"Inglés","fr":"Francés","de":"Alemán","it":"Italiano"}
spec=importlib.util.spec_from_file_location('pk',B/'tools/pack_data.py');pk=importlib.util.module_from_spec(spec);spec.loader.exec_module(pk)
e=html.escape
TRK=(B/'tools/track.js').read_text()
CSS="body{margin:0;font:17px/1.65 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#1f2a2e;background:#fbf7f2}main{max-width:780px;margin:0 auto;padding:28px 20px 60px}h1{font-size:clamp(28px,4vw,40px);line-height:1.12;letter-spacing:-.5px}h2{color:#245c63;margin-top:34px}a{color:#245c63}.cta{display:block;background:#c8553d;color:#fff;text-decoration:none;padding:18px 22px;border-radius:14px;font-weight:700;margin:28px 0}.cta small{display:block;font-weight:500;opacity:.9}.box{background:#fff;border:1px solid #e7ded3;border-radius:12px;padding:12px 16px;margin:10px 0}.box b{color:#245c63}table{border-collapse:collapse;width:100%;background:#fff;font-size:15px}td,th{border:1px solid #e7ded3;padding:8px;vertical-align:top;text-align:left}th{background:#f3ece3}.top{font-weight:800;text-decoration:none;color:#1f2a2e}.muted{color:#5d6b70;font-size:14px}footer{color:#5d6b70;font-size:14px;margin-top:40px;border-top:1px solid #e7ded3;padding-top:14px}"
def page(slug,title,desc,body):
    h=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{BASE}/{slug}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><style>{CSS}</style></head><body><main><a class="top" href="./">🏠 HolaHuésped</a><h1>{e(title)}</h1>{body}
<p>¿Necesitas el cartel del WiFi? Usa el <a href="generador-qr-wifi.html">generador de QR del WiFi gratis</a>.</p><a class="cta" href="./#app">Crea gratis la guía completa de tu piso con estos textos ya traducidos<small>WiFi con QR, normas, reciclaje, salida y emergencias. Sin registro.</small></a>
<footer>HolaHuésped · herramienta gratuita para anfitriones · <a href="legal.html">Información legal y privacidad</a> · Sin cookies ni datos personales.</footer></main><script>{TRK}</script><script>if(window.HHT&&HHT.ok()&&location.protocol==='https:'&&!/bot|crawl|spider|headless/i.test(navigator.userAgent)){{try{{navigator.sendBeacon('https://holahuesped.netlify.app/api/e',new Blob([JSON.stringify({{t:'seo_{slug[:-5]}'}})],{{type:'text/plain'}}))}}catch(e){{}}}}</script></body></html>'''
    (OUT/slug).write_text(h);return slug
def blocks(keys,intro=""):
    out=[]
    for k,lab in keys:
        out.append(f'<h2>{e(lab)}</h2>'+''.join(f'<div class="box"><b>{LN[l]}:</b> {e(T[l][k].replace("{a}","23:00").replace("{b}","08:00"))}</div>' for l in LN))
    return ''.join(out)
pages=[]
pages.append(page('normas-de-la-casa-piso-turistico-en-ingles.html','Normas de la casa para pisos turísticos en inglés, francés, alemán e italiano','Las normas de la casa más habituales de un piso turístico traducidas a 5 idiomas, listas para copiar en tu guía o anuncio de Airbnb y Booking.',
 '<p>Estas son las normas que más usan los anfitriones en España, traducidas a los idiomas de la mayoría de turistas. Cópialas en tu anuncio, tu guía de bienvenida o un cartel. Si prefieres no copiar una a una, el generador de HolaHuésped las añade con una casilla.</p>'+
 blocks([('smoke','Prohibido fumar'),('party','Sin fiestas ni eventos'),('quiet','Horario de silencio'),('petsNo','No se admiten mascotas'),('guests','Sin visitas no registradas'),('energy','Ahorro de energía'),('shoes','Quitarse los zapatos')])))
pages.append(page('aviso-registro-viajeros-huespedes-idiomas.html','Cómo explicar a tus huéspedes el registro de viajeros (texto en 5 idiomas)','Texto para explicar a huéspedes extranjeros por qué deben dar su documento de identidad según el Real Decreto 933/2021, en español, inglés, francés, alemán e italiano.',
 '<p>Desde la entrada en vigor del Real Decreto 933/2021, los alojamientos turísticos en España deben registrar los datos de identidad de sus huéspedes. Muchos viajeros extranjeros no lo conocen y desconfían cuando les pides el pasaporte. Este texto les explica en su idioma por qué lo pides.</p><p class="muted">Texto informativo. No sustituye el trámite oficial ni el asesoramiento profesional: consulta los requisitos vigentes de tu comunidad autónoma.</p>'+
 blocks([('regTxt','Aviso de registro de viajeros')])+
 '<h2>Mensaje para pedir los datos antes de la llegada</h2>'+''.join(f'<div class="box"><b>{l}:</b> {e(t)}</div>' for l,t in zip(pk.L,pk.M[2][1]))))
pages.append(page('reciclaje-contenedores-colores-turistas.html','Contenedores de reciclaje en España explicados para turistas (5 idiomas)','Qué va en cada contenedor amarillo, azul, verde, marrón y gris, explicado en español, inglés, francés, alemán e italiano para tu piso turístico.',
 '<p>Los colores de los contenedores cambian de un país a otro y los turistas suelen equivocarse. Deja esta chuleta en tu piso o en tu guía.</p><p class="muted">Los colores son los más habituales en España; algunos municipios usan otros sistemas (por ejemplo, sin contenedor marrón). Compruébalo en tu ayuntamiento.</p>'+
 '<div style="overflow-x:auto"><table><tr><th>Idioma</th><th>🟡</th><th>🔵</th><th>🟢</th><th>🟤</th><th>⚪</th></tr>'+''.join('<tr><th>'+LN[l]+'</th>'+''.join('<td>'+e(T[l][k].split(':',1)[1].strip())+'</td>' for k in ['yellow','blue','green','brown','grey'])+'</tr>' for l in LN)+'</table></div>'))
pages.append(page('mensajes-airbnb-huespedes-plantillas-idiomas.html','Mensajes para huéspedes de Airbnb en 5 idiomas: plantillas para copiar','Plantillas de mensajes para huéspedes en español, inglés, francés, alemán e italiano: confirmación de reserva, instrucciones de llegada y petición de reseña.',
 '<p>Tres de los mensajes que más envía un anfitrión, en los cinco idiomas más habituales. Sustituye lo que va entre llaves.</p>'+
 ''.join('<h2>'+e(t.split('. ',1)[1])+'</h2>'+''.join(f'<div class="box"><b>{l}:</b> {e(x)}</div>' for l,x in zip(pk.L,ms)) for t,ms in [pk.M[0],pk.M[1],pk.M[7]])))
pages.append(page('instrucciones-salida-check-out-huespedes-idiomas.html','Instrucciones de salida (check-out) para huéspedes en 5 idiomas','Lista de salida para tu piso turístico en español, inglés, francés, alemán e italiano: llaves, basura, vajilla, ventanas y luces, más el mensaje de recordatorio del día anterior.',
 '<p>La salida es el momento con más malentendidos: llaves que se quedan dentro, basura en la cocina, luces encendidas. Deja estas instrucciones en tu guía o en un cartel junto a la puerta, y envía el recordatorio el día antes.</p>'+
 blocks([('oKeys','Llaves'),('oTrash','Basura'),('oDishes','Vajilla'),('oWindows','Ventanas y luces'),('energy','Climatización')])+
 '<h2>Mensaje de recordatorio de salida (día anterior)</h2>'+''.join(f'<div class="box"><b>{l}:</b> {e(t)}</div>' for l,t in zip(pk.L,pk.M[5][1]))))
pages.append(page('plantilla-guia-bienvenida-apartamento-turistico.html','Plantilla de guía de bienvenida para apartamento turístico (gratis y en 5 idiomas)','Qué debe incluir la guía o libro de bienvenida de tu piso turístico o Airbnb, con una plantilla gratuita que se rellena una vez y se traduce a inglés, francés, alemán e italiano.',
 '<p>Una buena guía de bienvenida (también llamada libro de bienvenida o manual de la casa) ahorra mensajes repetidos, evita malentendidos y mejora las reseñas. Estas son las secciones que no deberían faltar en un piso turístico en España:</p>'+
 '<h2>1. Llegada</h2><p>Dirección exacta, hora de entrada, cómo se recogen o se abren las llaves y dónde aparcar. Si usas caja de llaves o cerradura con código, envía el código por mensaje privado, no en un documento público.</p>'+
 '<h2>2. WiFi</h2><p>Nombre de la red y contraseña, mejor con un código QR que conecta el móvil al escanearlo. Puedes crear el cartel con el <a href="generador-qr-wifi.html">generador de QR del WiFi</a>.</p>'+
 '<h2>3. Normas de la casa</h2><p>Tabaco, fiestas, horario de silencio, mascotas y visitas. Tienes las más habituales <a href="normas-de-la-casa-piso-turistico-en-ingles.html">traducidas a 5 idiomas</a>.</p>'+
 '<h2>4. Basura y reciclaje</h2><p>Dónde están los contenedores y qué va en cada color; los turistas extranjeros suelen confundirlos. Ver la <a href="reciclaje-contenedores-colores-turistas.html">chuleta de reciclaje en 5 idiomas</a>.</p>'+
 '<h2>5. Registro de viajeros</h2><p>Explica por qué pides el documento de identidad (Real Decreto 933/2021) para que el huésped no desconfíe: <a href="aviso-registro-viajeros-huespedes-idiomas.html">texto listo en 5 idiomas</a>.</p>'+
 '<h2>6. Salida</h2><p>Hora límite y qué hacer antes de irse: llaves, basura, vajilla, ventanas. Ver las <a href="instrucciones-salida-check-out-huespedes-idiomas.html">instrucciones de check-out en 5 idiomas</a>.</p>'+
 '<h2>7. Recomendaciones y teléfonos</h2><p>Tus restaurantes, supermercado y farmacia cercanos, tu teléfono y el 112 (emergencias, gratuito y atendido en varios idiomas).</p>'+
 '<h2>Formato: papel, PDF o enlace</h2><p>Lo ideal es tener las dos cosas: una copia impresa en el piso y un enlace que envías con el mensaje de llegada, para que el huésped lo tenga en el móvil antes de llegar.</p>'))
urls=['','generador-qr-wifi.html']+pages
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}/{u}</loc></url>' for u in urls)+'</urlset>')
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print(pages)
