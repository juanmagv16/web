-- ============================================================
-- SUBE · Mi pase — Socios sincronizados desde la planilla
-- ------------------------------------------------------------
-- La planilla de suscriptores que mantiene finanzas (Google Sheets)
-- manda la lista completa a Supabase cada hora, con un script que
-- vive dentro de la misma planilla (supabase/sincronizar-planilla.gs).
-- La planilla sigue siendo privada: nadie de afuera la puede abrir.
--
-- Qué agrega:
--   - sincronizar_socios(clave, filas): la recibe el script. Solo
--     funciona con la clave secreta que se genera en la planilla.
--   - un registro de cada sincronización, que el equipo ve en la
--     administración de Mi pase («Comunidad»).
--   - un freno: si la planilla llega casi vacía (por ejemplo, alguien
--     borró filas sin querer), no da de baja a nadie y avisa.
--
-- La carga a mano del Excel sigue funcionando igual que antes.
-- Cómo usarlo: Supabase → SQL Editor → pegar todo → Run.
-- Se puede correr más de una vez sin problema.
-- ============================================================

create extension if not exists pgcrypto with schema extensions;

-- Clave del script de la planilla (se guarda solo su huella, nunca la clave).
create table if not exists public.ajustes_privados (
  nombre  text primary key,
  valor   text not null,
  cambiado_at timestamptz not null default now()
);
alter table public.ajustes_privados enable row level security;
-- Sin políticas: nadie la puede leer ni escribir desde la web.

-- Registro de sincronizaciones (solo números, sin datos de personas).
create table if not exists public.sincronizaciones (
  id        bigint generated always as identity primary key,
  fecha     timestamptz not null default now(),
  origen    text not null,
  ok        boolean not null,
  resumen   jsonb not null default '{}'::jsonb
);
alter table public.sincronizaciones enable row level security;
drop policy if exists "sincronizaciones: equipo lee" on public.sincronizaciones;
create policy "sincronizaciones: equipo lee" on public.sincronizaciones
  for select to authenticated using (public.es_equipo());

-- ---------- El corazón de la carga (compartido) ----------
-- Misma lógica que la carga del Excel: quien no figura pasa a 'inactivo'.
create or replace function public.aplicar_socios(filas jsonb, aplicar boolean)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  f jsonb;
  correo text;
  previo public.socios;
  nuevo_estado text;
  vistos text[] := '{}';
  nuevos int := 0; siguen int := 0; reactivados int := 0; bajas int := 0; ausentes int := 0;
begin
  for f in select * from jsonb_array_elements(filas) loop
    correo := lower(trim(f ->> 'mail'));
    if correo is null or correo !~ '^[^\s@]+@[^\s@]+\.[^\s@]+$' or correo = any (vistos) then continue; end if;
    vistos := vistos || correo;
    nuevo_estado := case when f ->> 'estado' = 'inactivo' then 'inactivo' else 'activo' end;

    select * into previo from public.socios where mail = correo;
    if not found then nuevos := nuevos + 1;
    elsif nuevo_estado = 'activo' and previo.estado = 'activo' then siguen := siguen + 1;
    elsif nuevo_estado = 'activo' then reactivados := reactivados + 1;
    elsif previo.estado = 'activo' then bajas := bajas + 1;
    end if;

    if aplicar then
      insert into public.socios (nombre, apellido, mail, estado, vigente_hasta)
      values (coalesce(nullif(trim(f ->> 'nombre'), ''), correo), coalesce(trim(f ->> 'apellido'), ''), correo,
              nuevo_estado, nullif(f ->> 'vigente_hasta', '')::date)
      on conflict (mail) do update set
        nombre = excluded.nombre, apellido = excluded.apellido, estado = excluded.estado,
        vigente_hasta = excluded.vigente_hasta, actualizado_at = now();
    end if;
  end loop;

  select count(*) into ausentes from public.socios where estado = 'activo' and not (mail = any (vistos));
  if aplicar then
    update public.socios set estado = 'inactivo', actualizado_at = now()
    where estado = 'activo' and not (mail = any (vistos));
  end if;

  return jsonb_build_object('filas', coalesce(array_length(vistos, 1), 0), 'nuevos', nuevos,
    'siguen_activos', siguen, 'reactivados', reactivados, 'pasan_a_inactivos', bajas, 'no_figuran', ausentes);
end;
$$;

-- La carga del Excel desde la administración: igual que antes, ahora usa
-- el mismo corazón y queda en el registro.
create or replace function public.importar_socios(filas jsonb, aplicar boolean default false)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare r jsonb;
begin
  if not public.es_equipo() then raise exception 'Solo el equipo de Sube puede cargar socios.'; end if;
  r := public.aplicar_socios(filas, aplicar);
  if aplicar then
    insert into public.sincronizaciones (origen, ok, resumen) values ('excel', true, r);
  end if;
  return r;
end;
$$;

-- ---------- La que llama el script de la planilla ----------
create or replace function public.sincronizar_socios(clave text, filas jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  huella text;
  activos_hoy int;
  activos_planilla int;
  r jsonb;
begin
  select valor into huella from public.ajustes_privados where nombre = 'clave_planilla';
  if huella is null then
    raise exception 'Falta guardar la clave de la planilla en Supabase (ver supabase/LEEME.md).';
  end if;
  if clave is null or length(clave) < 32
     or encode(extensions.digest(clave, 'sha256'), 'hex') <> huella then
    raise exception 'Clave incorrecta.';
  end if;
  if jsonb_typeof(filas) <> 'array' then raise exception 'Formato inválido.'; end if;

  -- Freno: si la planilla trae menos de la mitad de los activos de hoy,
  -- algo pasó (filas borradas, hoja vacía). No se toca nada.
  select count(*) into activos_hoy from public.socios where estado = 'activo';
  select count(*) into activos_planilla from jsonb_array_elements(filas) e
    where coalesce(e ->> 'estado', 'activo') <> 'inactivo';
  if activos_hoy >= 10 and activos_planilla < activos_hoy / 2 then
    r := jsonb_build_object('frenado', true, 'activos_hoy', activos_hoy, 'activos_en_planilla', activos_planilla,
      'motivo', 'La planilla trae menos de la mitad de los socios activos. No se cambió nada.');
    insert into public.sincronizaciones (origen, ok, resumen) values ('planilla', false, r);
    return r;
  end if;

  r := public.aplicar_socios(filas, true);
  insert into public.sincronizaciones (origen, ok, resumen) values ('planilla', true, r);
  -- El registro guarda las últimas 2.000 (más que suficiente: una por hora son 83 días).
  delete from public.sincronizaciones where id < (select max(id) - 2000 from public.sincronizaciones);
  return r;
end;
$$;

-- Guarda la clave que genera la planilla (se corre UNA vez, desde el SQL Editor).
create or replace function public.guardar_clave_planilla(clave text)
returns text
language plpgsql
security definer
set search_path = ''
as $$
begin
  if clave is null or length(clave) < 32 then raise exception 'La clave tiene que tener al menos 32 caracteres.'; end if;
  insert into public.ajustes_privados (nombre, valor) values ('clave_planilla', encode(extensions.digest(clave, 'sha256'), 'hex'))
  on conflict (nombre) do update set valor = excluded.valor, cambiado_at = now();
  return 'Clave guardada.';
end;
$$;

-- Última sincronización, para la administración (solo equipo).
create or replace function public.ultima_sincronizacion()
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select case when public.es_equipo() then (
    select jsonb_build_object('fecha', s.fecha, 'origen', s.origen, 'ok', s.ok, 'resumen', s.resumen)
    from public.sincronizaciones s order by s.id desc limit 1) end;
$$;

-- Quién puede ejecutar cada una
revoke execute on function public.aplicar_socios(jsonb, boolean), public.guardar_clave_planilla(text),
  public.sincronizar_socios(text, jsonb), public.ultima_sincronizacion(), public.importar_socios(jsonb, boolean)
  from public, anon, authenticated;
grant execute on function public.sincronizar_socios(text, jsonb) to anon, authenticated;
grant execute on function public.importar_socios(jsonb, boolean), public.ultima_sincronizacion() to authenticated;
