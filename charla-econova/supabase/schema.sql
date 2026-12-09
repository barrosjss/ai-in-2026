-- Fruver del Centro · lotes en bodega
-- Pega este archivo completo en Supabase > SQL Editor y dale Run.

create table if not exists public.lotes (
  id          bigint generated always as identity primary key,
  codigo      text not null,
  producto    text not null,
  cantidad    numeric not null check (cantidad > 0),
  unidad      text not null default 'unidades',
  llegada     date not null default current_date,
  vida_dias   int  not null check (vida_dias > 0),
  vence       date generated always as (llegada + vida_dias) stored,
  ubicacion   text not null,
  estado      text not null default 'en bodega'
              check (estado in ('en bodega', 'rematado', 'vendido', 'botado')),
  avisado     boolean not null default false,
  creado      timestamptz not null default now()
);

create index if not exists lotes_vence_idx on public.lotes (estado, vence);

-- Seguridad: la app de la charla usa la llave pública (anon o publishable).
-- Estas políticas son para la DEMO: cualquiera con la llave puede leer y escribir lotes.
-- En un negocio real se cambian por políticas con usuarios que inician sesión.
alter table public.lotes enable row level security;

drop policy if exists "demo lee" on public.lotes;
drop policy if exists "demo crea" on public.lotes;
drop policy if exists "demo actualiza" on public.lotes;
create policy "demo lee"       on public.lotes for select to anon using (true);
create policy "demo crea"      on public.lotes for insert to anon with check (true);
create policy "demo actualiza" on public.lotes for update to anon using (true) with check (true);

-- Deja otra vez los lotes de ejemplo, con fechas relativas a hoy.
-- La presentación la llama con el botón "Reiniciar demo".
create or replace function public.reiniciar_demo()
returns void
language sql
security definer
set search_path = public
as $$
  delete from public.lotes;
  insert into public.lotes (codigo, producto, cantidad, unidad, llegada, vida_dias, ubicacion) values
    ('L-101', 'Mango de azúcar',  60, 'unidades',    current_date - 4, 5,  'A1'),
    ('L-102', 'Fresa',             8, 'canastillas', current_date - 2, 3,  'Nevera'),
    ('L-103', 'Aguacate',         40, 'unidades',    current_date - 2, 4,  'A2'),
    ('L-104', 'Papaya',           12, 'unidades',    current_date - 1, 4,  'B1'),
    ('L-105', 'Tomate',           30, 'libras',      current_date - 1, 7,  'B2'),
    ('L-106', 'Mango de azúcar',  80, 'unidades',    current_date,     5,  'A3'),
    ('L-107', 'Banano',           50, 'unidades',    current_date - 3, 5,  'C1'),
    ('L-108', 'Cebolla cabezona', 60, 'libras',      current_date - 5, 21, 'C2'),
    ('L-109', 'Papaya',           10, 'unidades',    current_date - 4, 4,  'B3');
$$;

grant execute on function public.reiniciar_demo() to anon;

select public.reiniciar_demo();
