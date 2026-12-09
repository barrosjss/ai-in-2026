# Conectar la app de lotes a Supabase

Sin esto la presentación funciona igual: los lotes se guardan en el navegador. Con esto, la app de la diapositiva lee y escribe en una base de datos real, y el correo de alerta llega de verdad.

## 1. Crear el proyecto (5 min)
1. Entra a supabase.com, crea un proyecto nuevo llamado `fruver-del-centro`. Región: la más cercana (São Paulo o us-east).
2. Ve a **SQL Editor**, pega todo `schema.sql` y dale **Run**. Crea la tabla `lotes`, los permisos de la demo y 9 lotes de ejemplo.
3. Ve a **Project Settings > API** y copia el **Project URL** y la llave pública (**anon** o **publishable**).

## 2. Conectar la presentación
1. En la carpeta `charla-econova/`, copia `config.example.js` como `config.js`.
2. Pega el URL y la llave. En `alertaEmail` pon el correo donde quieres recibir la alerta.
3. Abre `index.html`. En la diapositiva de la app debe decir **Conectado a Supabase**.

`config.js` no se sube al repo (está en `.gitignore`).

## 3. El correo de alerta (10 min)
1. Crea una cuenta en resend.com y copia una API key. Sin dominio propio, Resend solo deja enviar al correo con el que te registraste: usa ese como `ALERTA_EMAIL`.
2. Instala la CLI de Supabase y, desde `charla-econova/`:
   ```
   supabase login
   supabase link --project-ref TU_PROJECT_REF
   supabase secrets set RESEND_API_KEY=re_xxx ALERTA_EMAIL=tu@correo.com
   supabase functions deploy alerta-lotes --no-verify-jwt
   ```
   `--no-verify-jwt` deja que el botón de la presentación la llame con la llave pública. Para la demo está bien; en un negocio real se protege.
3. Prueba: en la diapositiva de automatización, botón **Enviar la alerta ahora**.

## 4. Que llegue sola cada mañana
En **Database > Extensions** activa `pg_cron` y `pg_net`. Luego, en SQL Editor (cambia TU_PROJECT_REF):

```sql
select cron.schedule(
  'alerta-lotes-diaria',
  '0 11 * * *',  -- 11:00 UTC = 6:00 a. m. en Colombia
  $$ select net.http_post(
       url := 'https://TU_PROJECT_REF.supabase.co/functions/v1/alerta-lotes',
       headers := '{"Content-Type": "application/json"}'::jsonb
     ) $$
);
```

## Antes de la charla
- En la presentación, botón **Reiniciar demo** (barra de abajo): deja los 9 lotes de ejemplo con fechas de hoy.
- Revisa que el wifi del auditorio deje entrar a `supabase.co`. Si no, la app sigue funcionando en modo navegador.
