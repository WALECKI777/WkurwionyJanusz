-- Ranking "Wkurwiony Janusz". Wklej całość w Supabase: SQL Editor, New query, Run. Można puszczać wiele razy.
-- Gra nie ma dostępu do tabel, tylko do czterech funkcji rk_*. Klucz gracza to losowy ciąg z jego telefonu, w bazie leży sam skrót.
create table if not exists public.gracze(
  id uuid primary key default gen_random_uuid(),
  nick text not null,
  nick_k text not null unique,
  klucz text not null unique,
  ban boolean not null default false,
  utworzony timestamptz not null default now());
create table if not exists public.przejazdy(
  id uuid primary key default gen_random_uuid(),
  gracz uuid not null references public.gracze(id) on delete cascade,
  tr smallint not null,
  start timestamptz not null default now());
create index if not exists przejazdy_gracz on public.przejazdy(gracz);
-- tydzien = poniedziałek danego tygodnia, a 1900-01-01 to rekord wszech czasów
create table if not exists public.wyniki(
  gracz uuid not null references public.gracze(id) on delete cascade,
  tr smallint not null,
  tydzien date not null,
  km numeric(8,2) not null,
  pog integer not null,
  kiedy timestamptz not null default now(),
  primary key(gracz,tr,tydzien));
create index if not exists wyniki_top on public.wyniki(tr,tydzien,km desc);
create table if not exists public.zakazane(slowo text primary key);
insert into public.zakazane values('admin'),('hitler'),('nazi') on conflict do nothing;

alter table public.gracze enable row level security;
alter table public.przejazdy enable row level security;
alter table public.wyniki enable row level security;
alter table public.zakazane enable row level security;
revoke all on public.gracze,public.przejazdy,public.wyniki,public.zakazane from anon,authenticated;

create or replace function public.rk_skrot(p text) returns text language sql immutable set search_path='' as
$$select encode(sha256(convert_to('wasy:'||p,'UTF8')),'hex')$$;
create or replace function public.rk_tydzien() returns date language sql stable set search_path='' as
$$select date_trunc('week',now() at time zone 'Europe/Warsaw')::date$$;

-- zakłada gracza albo zmienia mu nick
create or replace function public.rk_nick(p_nick text,p_klucz text) returns jsonb language plpgsql security definer set search_path='' as $$
declare n text:=regexp_replace(btrim(coalesce(p_nick,'')),'\s+',' ','g');k text:=lower(n);h text;
begin
  if p_klucz is null or p_klucz !~ '^[0-9a-f]{32}$' then return jsonb_build_object('ok',false,'blad','klucz');end if;
  if char_length(n) not between 3 and 14 or n !~ '^[0-9A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż _.-]+$' then return jsonb_build_object('ok',false,'blad','znaki');end if;
  if exists(select 1 from public.zakazane z where position(z.slowo in k)>0) then return jsonb_build_object('ok',false,'blad','zakazany');end if;
  h:=public.rk_skrot(p_klucz);
  if exists(select 1 from public.gracze where nick_k=k and klucz<>h) then return jsonb_build_object('ok',false,'blad','zajety');end if;
  insert into public.gracze(nick,nick_k,klucz) values(n,k,h) on conflict(klucz) do update set nick=excluded.nick,nick_k=excluded.nick_k;
  return jsonb_build_object('ok',true,'nick',n);
exception when unique_violation then return jsonb_build_object('ok',false,'blad','zajety');
end$$;

-- początek przejazdu: od tej chwili baza sama liczy czas
create or replace function public.rk_start(p_klucz text,p_tr integer) returns uuid language plpgsql security definer set search_path='' as $$
declare g uuid;r uuid;
begin
  select id into g from public.gracze where klucz=public.rk_skrot(p_klucz) and not ban;
  if g is null or p_tr not between 0 and 2 then return null;end if;
  delete from public.przejazdy where gracz=g;
  insert into public.przejazdy(gracz,tr) values(g,p_tr) returning id into r;
  return r;
end$$;

-- koniec przejazdu: nie da się dojechać dalej, niż pozwala czas od startu
create or replace function public.rk_koniec(p_klucz text,p_bieg uuid,p_km numeric,p_pog integer) returns jsonb language plpgsql security definer set search_path='' as $$
declare g uuid;t smallint;s double precision;d date;stary numeric;m bigint;
begin
  delete from public.przejazdy b using public.gracze q where b.id=p_bieg and b.gracz=q.id and q.klucz=public.rk_skrot(p_klucz) and not q.ban
    returning b.gracz,b.tr,extract(epoch from now()-b.start) into g,t,s;
  if g is null then return jsonb_build_object('ok',false,'blad','przejazd');end if;
  if p_km is null or p_pog is null or p_km<=0 or p_km>s*0.11+1 or p_pog<0 or p_pog>s*8+20 or s>7200 then return jsonb_build_object('ok',false,'blad','czas');end if;
  select km into stary from public.wyniki where gracz=g and tr=t and tydzien='1900-01-01';
  foreach d in array array['1900-01-01'::date,public.rk_tydzien()] loop
    insert into public.wyniki as w(gracz,tr,tydzien,km,pog) values(g,t,d,round(p_km,2),p_pog)
      on conflict(gracz,tr,tydzien) do update set km=excluded.km,pog=excluded.pog,kiedy=now() where excluded.km>w.km;
  end loop;
  select count(*)+1 into m from public.wyniki w join public.gracze q on q.id=w.gracz where not q.ban and w.tr=t and w.tydzien=public.rk_tydzien()
    and w.km>(select km from public.wyniki where gracz=g and tr=t and tydzien=public.rk_tydzien());
  return jsonb_build_object('ok',true,'miejsce',m,'rekord',stary is null or p_km>stary);
end$$;

-- pierwsza pięćdziesiątka i moje miejsce
create or replace function public.rk_top(p_tr integer,p_zawsze boolean,p_klucz text default null) returns jsonb language plpgsql stable security definer set search_path='' as $$
declare d date:=case when p_zawsze then '1900-01-01'::date else public.rk_tydzien() end;h text:=public.rk_skrot(coalesce(p_klucz,''));
begin
  return (with r as(select rank() over(order by w.km desc) m,q.nick n,w.km,w.pog p,q.klucz=h ja,w.kiedy from public.wyniki w join public.gracze q on q.id=w.gracz where w.tr=p_tr and w.tydzien=d and not q.ban)
    select jsonb_build_object('top',coalesce((select jsonb_agg(jsonb_build_object('m',m,'n',n,'km',km,'p',p,'ja',ja) order by m,kiedy) from(select * from r order by m,kiedy limit 50)x),'[]'::jsonb),
      'ja',(select jsonb_build_object('m',m,'n',n,'km',km,'p',p) from r where ja),'ilu',(select count(*) from r)));
end$$;

revoke all on function public.rk_skrot(text),public.rk_tydzien(),public.rk_nick(text,text),public.rk_start(text,integer),public.rk_koniec(text,uuid,numeric,integer),public.rk_top(integer,boolean,text) from public,anon,authenticated;
grant execute on function public.rk_nick(text,text),public.rk_start(text,integer),public.rk_koniec(text,uuid,numeric,integer),public.rk_top(integer,boolean,text) to anon;
