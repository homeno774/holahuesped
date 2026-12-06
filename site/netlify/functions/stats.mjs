// Public aggregate metrics (counts only). Used by the weekly check.
import { getStore } from "@netlify/blobs";
const GOAL = { metaDispuestos19: 15, metaGuias: 50 };
export default async () => {
  const store = getStore({ name: "metricas", consistency: "strong" });
  const { blobs } = await store.list();
  const porDia = {}, total = {};
  for (const b of blobs.sort((a, z) => a.key.localeCompare(z.key))) {
    const c = (await store.get(b.key, { type: "json" })) || {};
    porDia[b.key] = c;
    for (const [k, v] of Object.entries(c)) total[k] = (total[k] || 0) + v;
  }
  const dispuestos19 = (total.pago_19 || 0) + (total.pago_29 || 0) + (total.pago_49 || 0);
  const guias = (total.enlace || 0) + (total.imprimir || 0);
  return Response.json({
    generado: new Date().toISOString(), total, porDia,
    objetivo: { ...GOAL, dispuestos19, guias, cumplido: dispuestos19 >= GOAL.metaDispuestos19 && guias >= GOAL.metaGuias },
  }, { headers: { "Cache-Control": "public, max-age=300" } });
};
export const config = { path: "/api/stats" };
