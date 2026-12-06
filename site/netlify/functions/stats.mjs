// Public aggregate metrics (counts only). Used by the daily/weekly checks.
import { getStore } from "@netlify/blobs";
const GOAL = { metaDispuestos19: 15, metaGuias: 50 };
// Objetivos de captación (experimentales): 100 visitantes, 20 guías, 5 interesados en Pro.
const META = { visitantes: 100, guias: 20, interesadosPro: 5 };
const NOCUENTA = new Set(["test", "interno"]); // pruebas propias, excluidas de los objetivos
export default async () => {
  const store = getStore({ name: "metricas", consistency: "strong" });
  const { blobs } = await store.list();
  const porDia = {}, total = {}, canales = {};
  for (const b of blobs.sort((a, z) => a.key.localeCompare(z.key))) {
    const c = (await store.get(b.key, { type: "json" })) || {};
    porDia[b.key] = c;
    for (const [k, v] of Object.entries(c)) {
      total[k] = (total[k] || 0) + v;
      const m = k.match(/^(src|gsrc|psrc)_(.+)$/);
      if (m) {
        const ch = (canales[m[2]] ||= { visitas: 0, guias: 0, interesadosPro: 0 });
        ch[{ src: "visitas", gsrc: "guias", psrc: "interesadosPro" }[m[1]]] += v;
      }
    }
  }
  const sum = (f) => Object.entries(canales).filter(([k]) => !NOCUENTA.has(k)).reduce((a, [, c]) => a + c[f], 0);
  const dispuestos19 = (total.pago_19 || 0) + (total.pago_29 || 0) + (total.pago_49 || 0);
  const guias = (total.enlace || 0) + (total.imprimir || 0);
  const captacion = { meta: META, visitantes: sum("visitas"), guias: sum("guias"), interesadosPro: sum("interesadosPro") };
  return Response.json({
    generado: new Date().toISOString(), total, porDia, canales, captacion,
    objetivo: { ...GOAL, dispuestos19, guias, cumplido: dispuestos19 >= GOAL.metaDispuestos19 && guias >= GOAL.metaGuias },
  }, { headers: { "Cache-Control": "no-store", "Access-Control-Allow-Origin": "*" } });
};
export const config = { path: "/api/stats" };
