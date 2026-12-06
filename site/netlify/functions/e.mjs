// Anonymous event counter. Stores ONLY daily counts per event name.
// No IP, user agent, cookies or identifiers are read or stored.
import { getStore } from "@netlify/blobs";
const OK = /^(prueba|traducir|visita|guia_vista|enlace|imprimir|pro_clic|pago_(0|9|19|29|49)|aloj_(0|1|2-3|4-10|11\+)|seo_[a-z0-9-]{3,60}|(src|gsrc|psrc)_[a-z0-9-]{1,20})$/;
export default async (req) => {
  if (req.method !== "POST") return new Response(null, { status: 405 });
  let t;
  try { t = JSON.parse((await req.text()).slice(0, 200)).t; } catch { return new Response(null, { status: 400 }); }
  if (typeof t !== "string" || !OK.test(t)) return new Response(null, { status: 400 });
  const store = getStore({ name: "metricas", consistency: "strong" });
  const day = new Date().toISOString().slice(0, 10);
  for (let i = 0; i < 5; i++) {
    const cur = await store.getWithMetadata(day, { type: "json" });
    const counts = (cur && cur.data) || {};
    counts[t] = (counts[t] || 0) + 1;
    const opts = cur ? { onlyIfMatch: cur.etag } : { onlyIfNew: true };
    const res = await store.setJSON(day, counts, opts);
    if (res.modified) break;
  }
  return new Response(null, { status: 204 });
};
export const config = { path: "/api/e" };
