const d={name:"Apartamento Mar Azul",host:"Lucía",ssid:"MarAzul_5G",wifipass:"pa;ss\"1",access:"Caja de llaves junto a la puerta.\nCódigo 1234",recs:"Bar Pepe – tapas\nMercado Central",phones:"Taxi: +34 963 70 33 33",langs:["es","en","fr","de"]};
const json=JSON.stringify({d,p:0});
const cs=new CompressionStream("deflate-raw");const w=cs.writable.getWriter();w.write(new TextEncoder().encode(json));w.close();
const ab=await new Response(cs.readable).arrayBuffer();
console.log("z"+Buffer.from(ab).toString("base64url"));
