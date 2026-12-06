import html,pathlib
L=["Español","English","Français","Deutsch","Italiano"]
M=[
("1. Reserva confirmada",[
"¡Hola {nombre}! Gracias por reservar {alojamiento}. Tu reserva está confirmada del {llegada} al {salida}. Unos días antes te enviaré las instrucciones de llegada. Si tienes cualquier pregunta, escríbeme por aquí.",
"Hi {nombre}! Thank you for booking {alojamiento}. Your stay is confirmed from {llegada} to {salida}. A few days before arrival I'll send you the check-in instructions. Any questions, just message me here.",
"Bonjour {nombre} ! Merci d'avoir réservé {alojamiento}. Votre séjour est confirmé du {llegada} au {salida}. Quelques jours avant votre arrivée, je vous enverrai les instructions d'accès. Pour toute question, écrivez-moi ici.",
"Hallo {nombre}! Vielen Dank für Ihre Buchung von {alojamiento}. Ihr Aufenthalt vom {llegada} bis {salida} ist bestätigt. Einige Tage vor der Anreise schicke ich Ihnen die Check-in-Informationen. Bei Fragen schreiben Sie mir gerne hier.",
"Ciao {nombre}! Grazie per aver prenotato {alojamiento}. Il tuo soggiorno è confermato dal {llegada} al {salida}. Qualche giorno prima dell'arrivo ti invierò le istruzioni per il check-in. Per qualsiasi domanda, scrivimi qui."]),
("2. Instrucciones de llegada",[
"¡Hola {nombre}! Ya queda poco. Aquí tienes la guía del alojamiento con la dirección, cómo entrar, el WiFi y las normas: {enlace}. El check-in es a partir de las {hora}. ¡Buen viaje!",
"Hi {nombre}! Not long to go now. Here is the house guide with the address, how to get in, the WiFi and the house rules: {enlace}. Check-in is from {hora}. Safe travels!",
"Bonjour {nombre} ! C'est bientôt. Voici le guide du logement avec l'adresse, l'accès, le WiFi et le règlement : {enlace}. L'arrivée est possible à partir de {hora}. Bon voyage !",
"Hallo {nombre}! Bald ist es so weit. Hier ist der Gästeleitfaden mit Adresse, Zugang, WLAN und Hausordnung: {enlace}. Check-in ist ab {hora} Uhr möglich. Gute Reise!",
"Ciao {nombre}! Manca poco. Ecco la guida dell'alloggio con indirizzo, accesso, WiFi e regole della casa: {enlace}. Il check-in è dalle {hora}. Buon viaggio!"]),
("3. Petición de documentación (registro de viajeros)",[
"Hola {nombre}: la normativa española (RD 933/2021) nos obliga a registrar los datos de todos los huéspedes. ¿Podrías enviarnos antes de la llegada los datos de cada huésped de 14 años o más, a través de {canal}? Muchas gracias.",
"Hi {nombre}: Spanish law (RD 933/2021) requires us to register the details of all guests. Could you please send us the details of each guest aged 14 or over before arrival, via {canal}? Thank you very much.",
"Bonjour {nombre} : la loi espagnole (RD 933/2021) nous oblige à enregistrer les informations de tous les voyageurs. Pourriez-vous nous transmettre avant votre arrivée les informations de chaque voyageur de 14 ans ou plus, via {canal} ? Merci beaucoup.",
"Hallo {nombre}, das spanische Gesetz (RD 933/2021) verpflichtet uns, die Daten aller Gäste zu registrieren. Könnten Sie uns vor der Anreise die Daten aller Gäste ab 14 Jahren über {canal} zusenden? Vielen Dank.",
"Ciao {nombre}, la legge spagnola (RD 933/2021) ci obbliga a registrare i dati di tutti gli ospiti. Potresti inviarci prima dell'arrivo i dati di ogni ospite dai 14 anni in su, tramite {canal}? Grazie mille."]),
("4. Bienvenida tras la llegada",[
"¡Bienvenido/a, {nombre}! Espero que hayáis llegado bien. Si necesitas algo durante la estancia, escríbeme. Recuerda que en la guía tienes el WiFi y mis recomendaciones: {enlace}",
"Welcome, {nombre}! I hope you arrived safely. If you need anything during your stay, just message me. The WiFi details and my recommendations are in the guide: {enlace}",
"Bienvenue, {nombre} ! J'espère que vous êtes bien arrivés. Si vous avez besoin de quoi que ce soit, écrivez-moi. Le WiFi et mes recommandations sont dans le guide : {enlace}",
"Willkommen, {nombre}! Ich hoffe, Sie sind gut angekommen. Wenn Sie während des Aufenthalts etwas brauchen, schreiben Sie mir. WLAN und meine Tipps finden Sie im Gästeleitfaden: {enlace}",
"Benvenuto/a, {nombre}! Spero che siate arrivati bene. Se hai bisogno di qualcosa durante il soggiorno, scrivimi. Il WiFi e i miei consigli sono nella guida: {enlace}"]),
("5. Recordatorio de normas de ruido",[
"Hola {nombre}, un recordatorio amable: el horario de silencio del edificio es de {desde} a {hasta}. Los vecinos os lo agradecerán. ¡Gracias por vuestra comprensión!",
"Hi {nombre}, just a friendly reminder: quiet hours in the building are from {desde} to {hasta}. The neighbours will appreciate it. Thank you for your understanding!",
"Bonjour {nombre}, petit rappel amical : les heures de silence dans l'immeuble sont de {desde} à {hasta}. Les voisins vous en remercieront. Merci de votre compréhension !",
"Hallo {nombre}, eine freundliche Erinnerung: Die Ruhezeiten im Haus sind von {desde} bis {hasta} Uhr. Die Nachbarn werden es Ihnen danken. Vielen Dank für Ihr Verständnis!",
"Ciao {nombre}, un gentile promemoria: l'orario di silenzio nel palazzo è dalle {desde} alle {hasta}. I vicini ve ne saranno grati. Grazie per la comprensione!"]),
("6. Recordatorio de salida",[
"¡Hola {nombre}! Te recuerdo que mañana la salida es antes de las {hora}. Antes de irte, deja las llaves donde las encontraste y saca la basura, por favor. ¡Gracias y buen viaje de vuelta!",
"Hi {nombre}! Just a reminder that check-out tomorrow is by {hora}. Before you leave, please leave the keys where you found them and take the rubbish out. Thank you and safe trip home!",
"Bonjour {nombre} ! Petit rappel : demain, le départ est avant {hora}. Avant de partir, merci de laisser les clés là où vous les avez trouvées et de sortir les poubelles. Merci et bon retour !",
"Hallo {nombre}! Zur Erinnerung: Check-out ist morgen bis {hora} Uhr. Bitte lassen Sie die Schlüssel dort, wo Sie sie gefunden haben, und bringen Sie den Müll hinaus. Danke und gute Heimreise!",
"Ciao {nombre}! Ti ricordo che domani il check-out è entro le {hora}. Prima di partire, lascia le chiavi dove le hai trovate e porta fuori la spazzatura, per favore. Grazie e buon rientro!"]),
("7. Respuesta a una incidencia",[
"Hola {nombre}, siento mucho lo de {problema}. Gracias por avisarme. Ya estoy en ello: {solucion}. Te mantengo informado/a y, si necesitas algo más mientras tanto, dímelo.",
"Hi {nombre}, I'm very sorry about {problema}. Thank you for letting me know. I'm already on it: {solucion}. I'll keep you updated, and if you need anything else in the meantime, just tell me.",
"Bonjour {nombre}, je suis vraiment désolé(e) pour {problema}. Merci de m'avoir prévenu(e). Je m'en occupe : {solucion}. Je vous tiens informé(e) ; en attendant, n'hésitez pas si vous avez besoin d'autre chose.",
"Hallo {nombre}, das mit {problema} tut mir sehr leid. Danke für Ihre Nachricht. Ich kümmere mich bereits darum: {solucion}. Ich halte Sie auf dem Laufenden. Wenn Sie in der Zwischenzeit etwas brauchen, sagen Sie Bescheid.",
"Ciao {nombre}, mi dispiace molto per {problema}. Grazie per avermelo segnalato. Me ne sto già occupando: {solucion}. Ti tengo aggiornato/a e, se nel frattempo ti serve altro, dimmelo."]),
("8. Agradecimiento y reseña",[
"¡Gracias por alojaros en {alojamiento}, {nombre}! Ha sido un placer. Si os ha gustado, una reseña nos ayuda muchísimo. ¡Esperamos volver a veros!",
"Thank you for staying at {alojamiento}, {nombre}! It was a pleasure hosting you. If you enjoyed your stay, a review would help us a lot. We hope to see you again!",
"Merci d'avoir séjourné à {alojamiento}, {nombre} ! Ce fut un plaisir de vous accueillir. Si votre séjour vous a plu, un avis nous aiderait beaucoup. Au plaisir de vous revoir !",
"Vielen Dank für Ihren Aufenthalt in {alojamiento}, {nombre}! Es war uns eine Freude. Wenn es Ihnen gefallen hat, hilft uns eine Bewertung sehr. Wir hoffen, Sie bald wiederzusehen!",
"Grazie per aver soggiornato a {alojamiento}, {nombre}! È stato un piacere ospitarvi. Se il soggiorno vi è piaciuto, una recensione ci aiuterebbe molto. Speriamo di rivedervi presto!"]),
]
h=['<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>HolaHuésped Pro · Pack de mensajes</title><style>body{font:11pt/1.45 system-ui,sans-serif;color:#1f2a2e;margin:0}h1{color:#c8553d;margin:0 0 4px}h2{color:#245c63;border-bottom:2px solid #c8553d;padding-bottom:4px;margin:22px 0 8px;break-after:avoid}.m{margin:6px 0 8px;padding:6px 10px;background:#f6f2ec;border-radius:6px;break-inside:avoid}.m b{color:#245c63}p.i{color:#5d6b70}@page{size:A4;margin:16mm}</style><body>',
'<h1>HolaHuésped Pro · 8 mensajes para huéspedes en 5 idiomas</h1><p class="i">Copia y pega en Airbnb, Booking o WhatsApp. Sustituye lo que va entre llaves: {nombre}, {alojamiento}, {llegada}, {salida}, {hora}, {enlace} (el enlace de tu guía HolaHuésped), {canal}, {desde}, {hasta}, {problema}, {solucion}. El mensaje 3 es orientativo y no sustituye el asesoramiento legal sobre el registro de viajeros.</p>']
for t,ms in M:
    h.append('<h2>'+html.escape(t)+'</h2>')
    for l,m in zip(L,ms): h.append('<div class="m"><b>'+l+':</b> '+html.escape(m)+'</div>')
h.append('<p class="i" style="margin-top:20px">© HolaHuésped · Licencia de uso para tus propios alojamientos.</p></body></html>')
pathlib.Path('/tmp/hh/pack/mensajes.html').write_text(''.join(h))
