import sys,pathlib,datetime,html
B=pathlib.Path(__file__).resolve().parent.parent
tit=sys.argv[1] if len(sys.argv)>1 else ''
mail=sys.argv[2] if len(sys.argv)>2 else ''
lib=(B/'lib/package/dist/qrcode.js').read_text()+"\n"+(B/'lib/package/dist/qrcode_UTF8.js').read_text()
h=(B/'procode.txt').read_text().split()[1]
rows=''
if tit: rows+=f'<tr><th>Titular y responsable</th><td>{html.escape(tit)}</td></tr>'
if mail: rows+=f'<tr><th>Contacto</th><td>{html.escape(mail)}</td></tr>'
if mail:
    cp=f'<h3>Si nos escribes</h3><p>Si escribes a {html.escape(mail)}, {"el responsable indicado arriba" if tit else "el titular del proyecto"} usará tu correo y tu mensaje solo para responderte, con base en tu propia solicitud (art. 6.1.b RGPD), y los borrará cuando la conversación termine. Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a esa misma dirección.</p>'
else:
    cp='<h3>Contacto</h3><p>Este proyecto no ofrece por ahora un canal de contacto ni recoge datos personales de ningún tipo.</p>'
BASE='https://homeno774.github.io/holahuesped'
rep={'/*HHTRACK*/':(B/'tools/track.js').read_text(),'__BASE__':BASE,'/*QRLIB*/':lib,'__PRO_HASH__':h,'__TITULAR_ROWS__':rows,'__CONTACT_PRIVACY__':cp,
     '__CONTACT_FOOTER__':(f' · Contacto: {html.escape(mail)}' if mail else ''),'__FECHA__':datetime.date.today().strftime('%d/%m/%Y')}
OUT=B/'site/public';OUT.mkdir(parents=True,exist_ok=True)
NAMES={'app.html':'index.html','legal.html':'legal.html','qr.html':'generador-qr-wifi.html'}
for f in NAMES:
    s=(B/'src'/f).read_text()
    for k,v in rep.items(): s=s.replace(k,v)
    import re
    left=re.findall(r'__[A-Z_]{4,}__',s)
    assert not left,(f,left)
    (OUT/NAMES[f]).write_text(s)
print('ok', 'titular' if tit else 'anonimo', 'mail' if mail else 'sin-mail')
