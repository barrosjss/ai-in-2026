// Fruver del Centro · alerta de lotes por vencer
// Revisa los lotes en bodega que vencen hoy o mañana y le manda un correo al dueño.
// Secretos: RESEND_API_KEY y ALERTA_EMAIL. SUPABASE_URL y SUPABASE_SERVICE_ROLE_KEY ya vienen en Supabase.
import { createClient } from "jsr:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
};

// Fecha en Colombia como YYYY-MM-DD
const dia = (d: Date) =>
  new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bogota" }).format(d);

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });

  const sb = createClient(
    Deno.env.get("SUPABASE_URL")!,
    Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!,
  );
  const hoy = dia(new Date());
  const manana = dia(new Date(Date.now() + 864e5));

  const { data: lotes, error } = await sb
    .from("lotes")
    .select("*")
    .eq("estado", "en bodega")
    .lte("vence", manana)
    .order("vence");
  if (error) return json({ error: error.message }, 500);
  if (!lotes?.length) return json({ enviados: 0, mensaje: "Ningún lote vence hoy ni mañana." });

  const filas = lotes
    .map((l) =>
      `<tr><td><b>${l.producto}</b> (${l.codigo})</td><td>${l.cantidad} ${l.unidad}</td>` +
      `<td>Estante ${l.ubicacion}</td><td>${l.vence <= hoy ? "Vence HOY" : "Vence mañana"}</td></tr>`
    )
    .join("");
  const html =
    `<h2>Buenos días. Hay ${lotes.length} lotes por vencer</h2>` +
    `<table cellpadding="6">${filas}</table>` +
    `<p>Sugerencia: pásalos adelante y manda la oferta del día por WhatsApp.</p>`;

  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${Deno.env.get("RESEND_API_KEY")}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      from: "Fruver del Centro <onboarding@resend.dev>",
      to: [Deno.env.get("ALERTA_EMAIL")],
      subject: `${lotes.length} lotes por vencer hoy y mañana`,
      html,
    }),
  });
  if (!r.ok) return json({ error: await r.text() }, 502);

  await sb.from("lotes").update({ avisado: true }).in("id", lotes.map((l) => l.id));
  return json({ enviados: lotes.length, para: Deno.env.get("ALERTA_EMAIL") });
});

function json(body: unknown, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...cors, "Content-Type": "application/json" },
  });
}
