"""Testy gry w prawdziwej przeglądarce (ekran telefonu, dotyk).

  pip install playwright && playwright install chromium
  python testy/test.py            # wszystko
  python testy/test.py zapis      # tylko testy z "zapis" w nazwie
"""
import http.server, json, os, pathlib, sys, threading, traceback
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parent.parent
BLEDY = []
ARGI = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required']


class Cichy(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(REPO), **k)

    def log_message(self, *a):
        pass


def otworz(b, adres, zapis=None, w=390, h=760, rk=None):
    ctx = b.new_context(viewport={'width': w, 'height': h}, has_touch=True, is_mobile=True)
    if zapis:
        ctx.add_init_script(f"if(!localStorage.getItem('janusz-lewy-pas'))localStorage.setItem('janusz-lewy-pas',{zapis!r})")
    ctx.add_init_script(f'window.__RK={json.dumps(rk or dict(url="", key=""))}')
    pg = ctx.new_page()
    pg.set_default_timeout(90000)
    pg.on('pageerror', lambda e: BLEDY.append('wyjątek: ' + str(e)[:300]))
    pg.on('console', lambda m: BLEDY.append('konsola: ' + m.text[:300]) if m.type == 'error' else None)
    pg.on('request', lambda r: None if r.url.startswith((adres, 'data:', 'blob:')) else BLEDY.append('zewnętrzny adres: ' + r.url[:200]))
    pg.goto(adres)
    pg.wait_for_function('window.__J', timeout=180000)
    return pg


def t_menu(b, a):
    """Menu ma dwa tryby i nic nie wystaje poza ekran."""
    for w, h in ((390, 760), (360, 640), (430, 930)):
        pg = otworz(b, a, w=w, h=h)
        assert 'Jazda' in pg.inner_text('#start') and 'Napierdalanka' in pg.inner_text('#startB')
        for i in ('start', 'startB', 'startK', 'trud', 'zW', 'zT', 'zA', 'zB', 'garaz'):
            q = pg.locator('#' + i).bounding_box()
            assert q['x'] >= 0 and q['x'] + q['width'] <= w + 1 and q['y'] + q['height'] <= h + 1, f'#{i} wystaje na {w}x{h}: {q}'
        pg.context.close()


def t_jazda(b, a):
    """Jazda startuje z przycisku, kończy się wynikiem i dopisuje kasę."""
    pg = otworz(b, a)
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'")
    r = pg.evaluate("()=>{window.__stop=1;const J=__J;J.G.tx=0;let i=0;for(;i<60*600&&J.G.st==='gra';i++)J.tick(1/60);return [J.G.st,J.save.kasa,i/60|0]}")
    assert r[0] != 'gra' and r[1] > 0, r


def t_stary_zapis(b, a):
    """Zapis z wersji 1 wczytuje się w całości."""
    pg = otworz(b, a, '{"kasa":777,"rek":42,"lvl":6,"maxl":6,"runs":9,"up":{"zar":3,"palec":2,"blacha":1,"kur":1},"tn":{"tuba":2},"ar":{"was":2},"ak":["was"],"nr":6,"m":1,"g":1,"f":1}')
    r = pg.evaluate("()=>{const s=__J.save;return [s.kasa,s.lvl,s.nr,s.up.zar,s.tn.tuba,s.ar.was,s.ak[0],s.kraj,s.nrE,s.bij.pok]}")
    assert r == [777, 6, 6, 3, 2, 2, 'was', 'pl', 1, 0], r


def t_zapis_kod(b, a):
    """Kod zapisu przenosi postęp, zepsuty kod niczego nie psuje."""
    pg = otworz(b, a)
    pg.evaluate("()=>{const s=__J.save;s.kasa=4321;s.tn.plug=2;s.bil.eg=1;s.bij.pok=3}")
    kod = pg.evaluate('__J.kod()')
    for zly in ('', 'abc', kod[:-2], kod.replace('J', 'K', 2), kod + 'x'):
        assert pg.evaluate('k=>__J.odkoduj(k)', zly) is None, zly[:40]
    hak = pg.evaluate("""()=>{const t=btoa(JSON.stringify({kasa:1e99,lvl:'<b>',up:{zar:9999},tn:{nie:2},kraj:'eg',ak:['zle']})).replace(/=+$/,'');let h=7;for(const c of t)h=(h*31+c.charCodeAt(0))>>>0;return __J.odkoduj('JANUSZ-'+t+'-'+h.toString(36))}""")
    assert hak['kasa'] <= 9999999 and hak['lvl'] == 1 and hak['up']['zar'] < 100 and hak['tn'] == {} and hak['kraj'] == 'pl' and hak['ak'] == [], hak
    pg.evaluate('__J.save.kasa=1;__J.zakladka(3)')
    pg.tap('[data-k=z]')
    pg.fill('#zpT', kod[:50] + '\n ' + kod[50:])
    pg.tap('#zpW')
    assert pg.evaluate('__J.save.kasa') == 1, 'wczytało bez pytania'
    pg.tap('#zpW')
    assert pg.evaluate('[__J.save.kasa,__J.save.tn.plug,__J.save.bij.pok]') == [4321, 2, 3]
    pg.reload()
    pg.wait_for_function('window.__J')
    assert pg.evaluate('__J.save.kasa') == 4321, 'nie zostało po odświeżeniu'


def t_kody_na_kase(b, a):
    """Kod na kasę działa raz, kod na wszystko odblokowuje komplet, a zły kod niczego nie daje."""
    pg = otworz(b, a)
    pg.evaluate("()=>{__J.KODY[__J.skrot('PROBNYLOS')]=1500;__J.KODY[__J.skrot('PROBNYKOMPLET')]='all';__J.zakladka(3)}")
    pg.tap('[data-k=z]')

    def wpisz(t):
        pg.fill('#zpT', t)
        pg.tap('#zpW')
        return pg.inner_text('#zpI'), pg.evaluate('__J.save.kasa')
    assert wpisz('NIEMATAKIEGO')[1] == 0 and wpisz('constructor')[1] == 0
    assert wpisz(' próbny łoś ')[1] == 1500
    assert wpisz('PROBNYLOS')[1] == 1500, 'kod zadziałał dwa razy'
    assert wpisz('probny komplet')[1] == 99999
    r = pg.evaluate("()=>{const s=__J.save,o=__J.odkoduj(__J.kod());return [s.up,Object.values(s.tn).every(v=>v===2),Object.values(s.ar).every(v=>v===5),s.ak.length,s.bil.eg,s.bij.pok,o&&o.kasa]}")
    assert r[0] == {'zar': 10, 'palec': 8, 'blacha': 2, 'kur': 6} and r[1:] == [True, True, 3, 1, 7, 99999], r
    pg.tap('#zpZ')
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'")
    r = pg.evaluate("()=>{window.__stop=1;for(let i=0;i<900;i++)__J.tick(1/60);__J.rysuj(.016);return __J.G.t}")
    assert r > 10


def t_karty_sie_nie_nakladaja(b, a):
    """Na żadnej karcie w menu tekst nie wchodzi na tekst ani nie wystaje."""
    for w, h in ((360, 640), (390, 664), (430, 930)):
        pg = otworz(b, a, w=w, h=h)
        for stan in (0, 2):
            pg.evaluate('v=>{for(const t of __J.TN)__J.save.tn[t.id]=v;for(const x of __J.AR)__J.save.ar[x.id]=5}', stan)
            for z in range(4):
                zle = pg.evaluate("""z=>{__J.zakladka(z);const o=[];for(const k of document.querySelectorAll(z?'#tuning button':'#garaz button')){const q=[...k.querySelectorAll('b,.c,small')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return[e.textContent,r.getBoundingClientRect()]}),B=k.getBoundingClientRect();
                  for(let i=0;i<q.length;i++){const[t,A]=q[i];if(A.right>B.right+1||A.bottom>B.bottom+2)o.push('wystaje: '+t);for(let j=i+1;j<q.length;j++){const C=q[j][1];if(Math.min(A.right,C.right)-Math.max(A.left,C.left)>1&&Math.min(A.bottom,C.bottom)-Math.max(A.top,C.top)>5)o.push(t+' / '+q[j][0])}}}return o}""", z)
                assert not zle, (w, z, zle[:4])
        pg.context.close()


WSZYSTKO = "()=>{const J=__J,s=J.save;Object.assign(s.up,{zar:10,palec:8,blacha:2,kur:6});for(const t of J.TN)s.tn[t.id]=2}"


def t_poziomy_trudnosci(b, a):
    """Hard otwiera się po kupieniu wszystkiego, Pokurwiony po trzech wygranych na Hardzie."""
    pg = otworz(b, a)
    pg.tap('#trud button:nth-child(2)')
    assert pg.evaluate('__J.save.tr') == 0 and 'Warsztat' in pg.inner_text('#trI')
    pg.evaluate(WSZYSTKO)
    pg.evaluate('__J.zakladka(0)')
    pg.tap('#trud button:nth-child(3)')
    assert pg.evaluate('__J.save.tr') == 0 and '3 razy' in pg.inner_text('#trI')
    pg.tap('#trud button:nth-child(2)')
    assert pg.evaluate('[__J.save.tr,__J.pasy().length]') == [1, 5]
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,o=[],l=J.save.lvl;for(let g=0;g<3;g++){J.nowa();let m=0;for(let i=0;i<60*300&&G.st==='gra';i++){G.zycie=7;G.moc=900;J.tick(1/60);m=Math.max(m,new Set(G.ents.filter(e=>e.k==='auto').map(e=>e.lane)).size)}o.push([G.wygr,m])}return [o,J.save.hL,J.save.tro,J.save.lvl===l]}""")
    assert all(x == [True, 5] for x in r[0]) and r[1:] == [3, 2, True], r
    pg.evaluate('__J.domenu()')
    pg.tap('#trud button:nth-child(3)')
    r = pg.evaluate("""()=>{const J=__J,G=J.G;J.nowa();let pp=0,duo=0;for(let i=0;i<60*300&&G.st==='gra';i++){G.zycie=7;G.moc=900;J.tick(1/60);pp+=G.ents.some(e=>e.pp)?1:0;duo=Math.max(duo,G.ents.filter(e=>e.k==='boss').length)}J.rysuj(.016);return [J.save.tr,pp>0,duo,J.save.hP]}""")
    assert r == [2, True, 2, 1], r


def t_anglia(b, a):
    """W Anglii auta zjeżdżają w lewo i są taryfy, piętrusy oraz nowi bossowie."""
    pg = otworz(b, a)
    pg.evaluate('()=>{__J.save.kasa=20000;__J.zakladka(3)}')
    pg.tap('[data-k=an]')
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,m=new Set,bo=new Set;let lewo=0,prawo=0;J.nowa();for(let i=0;i<60*220&&G.st==='gra';i++){G.zycie=5;G.moc=12;J.tick(1/60);for(const e of G.ents){if(e.k==='auto')m.add(e.m);if(e.k==='boss')bo.add(e.b);if(e.st==='ucieka'&&e.t>1&&e.k==='auto')e.x<-4?lewo++:prawo++}}J.rysuj(.016);return [J.save.kraj,J.save.kasa>=0,[...m],[...bo],lewo>50,prawo,J.save.nr]}""")
    assert r[0] == 'an' and 'taxi' in r[2] and 'pietrus' in r[2] and {'nigel', 'gwardia'} <= set(r[3]) and r[4] and r[5] == 0 and r[6] == 1, r


def t_szperacz_i_jupitery(b, a):
    """Przyciski pojawiają się po założeniu i naprawdę grzeją auta."""
    pg = otworz(b, a)
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'")
    assert not pg.is_visible('#bSz') and not pg.is_visible('#bJu')
    pg.evaluate("()=>{window.__stop=1;__J.domenu();__J.save.tn.szperacz=__J.save.tn.jupitery=2;__J.nowa()}")
    for i, k in (('#bSz', 'szp'), ('#bJu', 'jup')):
        q = pg.locator(i).bounding_box()
        assert q['x'] >= 0 and q['x'] + q['width'] <= 390, q
        pg.evaluate("()=>{const G=__J.G;G.nSz=G.nJu=0;G.ents.length=0;G.shots.length=0;G.rate=0;G.ents.push({k:'auto',m:'auto_czerwone',x:2.7,lane:2,z:-30,hp:500,hp0:500,v:0,hw:1.1,hl:2.2,st:'jedzie',t:0,fl:0,sc:1,yaw:0,roll:0,y:0,wt:0})}")
        pg.tap(i, force=True)
        r = pg.evaluate("k=>{const G=__J.G,w=G[k]>0;G.rate=6;for(let i=0;i<90;i++){G.shots.length=0;G.sh=0;__J.tick(1/60)}__J.rysuj(.016);return [w,G.ents[0]?.hp??0]}", k)
        assert r[0] and r[1] < 490, (i, r)


def t_zapas_po_wszystkim(b, a):
    """Gaśnica dobijająca bossa w trakcie gradu kotletów nie wywala gry."""
    pg = otworz(b, a)
    pg.evaluate(WSZYSTKO)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G;for(const x of J.AR)J.save.ar[x.id]=5;J.save.tro=2;for(let g=0;g<8;g++){J.save.tr=g%3;J.save.ak=[['gasnica','magnes','lupa'],['gasnica','termos','zdrapka'],['gasnica','antyradar','tasma']][g%3];J.nowa();for(let i=0;i<60*240&&G.st==='gra';i++){if(i%40===0){G.tx=(Math.random()-.5)*10;J.salto();J.slimak();J.szperacz();J.jupitery()}J.tick(1/60)}if(G.st==='gra')return 'nie kończy się: '+g}return 'ok'}""")
    assert r == 'ok', r


def t_bez_konca(b, a):
    """Bez końca jedzie, aż padniesz, a bossowie się zmieniają."""
    pg = otworz(b, a)
    pg.tap('#startK', force=True)
    pg.wait_for_function("__J.G.st==='gra'&&__J.G.bk")
    assert pg.is_visible('#kmt') and not pg.is_visible('#trasa')
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,bo=new Set;for(let i=0;i<60*240;i++){G.zycie=5;G.moc=3000;J.tick(1/60);for(const e of G.ents)if(e.k!=='auto'&&e.k!=='beczka')bo.add(e.b||e.k)}const km=G.dys;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=Math.min(G.zycie,1);G.moc=1;J.tick(1/60)}return [bo.size,G.etap,km>10,G.st,J.save.bkr[0]>10,J.save.lvl]}""")
    assert r[0] >= 3 and r[1] >= 3 and r[2:] == [True, 'koniec', True, 1], r
    assert 'km' in pg.inner_text('#wH')
    pg.tap('#wD', force=True)
    assert pg.evaluate('__J.G.bk&&__J.G.dys<1')


def t_sciana_chwaly(b, a):
    """Nick przy wejściu, wynik leci na Ścianę chwały, cudzy nick nie jest groźny, a bez neta gra działa."""
    zap, stan = [], {'pada': False}

    def baza(route):
        f, d = route.request.url.split('/')[-1], json.loads(route.request.post_data or '{}')
        zap.append((f, d))
        if stan['pada']:
            return route.abort()
        o = {'rk_nick': {'ok': d.get('p_nick') != 'Zajęty', 'nick': d.get('p_nick'), 'blad': 'zajety'}, 'rk_start': '11111111-1111-1111-1111-111111111111', 'rk_ludzie': [{'n': 'Kowal', 'km': 0.9}, {'n': '<b>Zły</b>', 'km': 2.1}], 'rk_zepchnij': 1, 'rk_wiesci': {'ile': 0, 'top': []}, 'rk_koniec': {'ok': True, 'miejsce': 2, 'rekord': True},
             'rk_top': {'top': [{'m': 1, 'n': '<img src=x onerror=alert(1)>', 'km': 44.4, 'p': 300, 'ja': False}, {'m': 2, 'n': 'Wąsaty', 'km': 12.34, 'p': 90, 'ja': True}], 'ja': {'m': 2, 'n': 'Wąsaty', 'km': 12.34, 'p': 90}, 'ilu': 2}}[f]
        route.fulfill(json=o)
    ctx0 = b.new_context
    def nowy(**k):
        c = ctx0(**k)
        c.route('**/rest/v1/rpc/*', baza)
        return c
    b.new_context = nowy
    pg = otworz(b, a, rk={'url': a.rstrip('/'), 'key': 'x'})
    assert pg.is_visible('#nik'), 'nie pyta o nick'
    for zly, tekst in (('ab', '3 do 14'), ('Zajęty', 'ktoś ma')):
        pg.fill('#nikT', zly)
        pg.tap('#nikD', force=True)
        pg.wait_for_function('t=>document.getElementById("nikI").textContent.includes(t)', arg=tekst)
    pg.fill('#nikT', ' Wąsaty ')
    pg.tap('#nikD', force=True)
    pg.wait_for_function('document.getElementById("nik").hidden')
    assert len(zap[-1][1]['p_klucz']) == 32 and pg.evaluate('__J.save.nick') == 'Wąsaty'
    pg.evaluate("()=>{window.__stop=1;const J=__J,G=J.G;J.nowa();for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=Math.min(G.zycie,1);J.tick(1/60)}}")
    assert 'Bez końca' in pg.inner_text('#wA') and not any(x[0] == 'rk_start' for x in zap), 'zwykła jazda nie mówi, co się liczy na ścianę'
    pg.screenshot(path='/tmp/w1.png')
    pg.tap('#wA', force=True)
    pg.wait_for_function("__J.G.st==='gra'&&__J.G.bk")
    pg.evaluate("()=>{window.__stop=1;const J=__J,G=J.G;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=Math.min(G.zycie,1);J.tick(1/60)}}")
    pg.wait_for_function('document.getElementById("wA").textContent.includes("Miejsce 2")')
    assert {'rk_start', 'rk_koniec'} <= {x[0] for x in zap} and [x for x in zap if x[0] == 'rk_koniec'][-1][1]['p_km'] > 0
    pg.tap('#wA')
    pg.wait_for_function('document.querySelectorAll("#scL li").length===2')
    assert pg.locator('#scL img').count() == 0 and 'miejsce 2 z 2' in pg.inner_text('#scJ')
    q = pg.locator('#scZ').bounding_box()
    assert q['y'] + q['height'] <= 760
    pg.evaluate("()=>{const J=__J,G=J.G;document.getElementById('scn').hidden=true;J.nowa(true);for(let i=0;i<60*12;i++){G.zycie=3;J.tick(1/60)}}")
    ile, kasa = len(zap), pg.evaluate('__J.save.kasa')
    pg.tap('#pauza', force=True)
    pg.tap('#pzM', force=True)
    pg.wait_for_function('!document.getElementById("wynik").hidden&&document.getElementById("wA").textContent.includes("Miejsce 2")')
    assert [x for x in zap[ile:] if x[0] == 'rk_koniec'][-1][1]['p_km'] > 0 and pg.evaluate('__J.save.kasa+__J.G.kasa*0') >= kasa, 'zjazd z pauzy gubi wynik'
    pg.evaluate('__J.RK.otworz(0)')
    stan['pada'] = True
    pg.tap('#scP button:nth-child(2)')
    pg.wait_for_function('document.getElementById("scL").textContent.includes("połączenia")')
    pg.tap('#scZ')
    pg.tap('#wD', force=True)
    pg.evaluate("()=>{const J=__J,G=J.G;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=Math.min(G.zycie,1);J.tick(1/60)}}")
    pg.wait_for_function('document.getElementById("wA").textContent.includes("Nie udało")')
    BLEDY[:] = [x for x in BLEDY if 'ERR_FAILED' not in x]


def t_ludzie_na_pasie(b, a):
    """W Bez końca jadą gracze ze ściany i własny rekord, zepchnięci lecą do bazy, a wieść o zepchnięciu czeka w menu."""
    zap = []

    def baza(route):
        f, d = route.request.url.split('/')[-1], json.loads(route.request.post_data or '{}')
        zap.append((f, d))
        route.fulfill(json={'rk_start': '11111111-1111-1111-1111-111111111111', 'rk_koniec': {'ok': True, 'miejsce': 1, 'rekord': True}, 'rk_zepchnij': 2,
                            'rk_ludzie': [{'n': 'Kowal', 'km': 1.1}, {'n': 'Obok', 'km': 1.2}, {'n': 'Wójt', 'km': 2.4}],
                            'rk_wiesci': {'ile': 7, 'top': [{'n': '<img src=x>', 'km': 21.37, 'tr': 0}, {'n': 'Kowal', 'km': 21.37, 'tr': 1}]}}[f])
    ctx0 = b.new_context

    def nowy(**k):
        c = ctx0(**k)
        c.route('**/rest/v1/rpc/*', baza)
        return c
    b.new_context = nowy
    zapis = json.dumps({'kasa': 0, 'nick': 'Wąsaty', 'klucz': 'a' * 32, 'bkr': [1.8, 0, 0], 'up': {}, 'tn': {}, 'ar': {}, 'ak': []})
    pg = otworz(b, a, zapis, rk={'url': a.rstrip('/'), 'key': 'x'})
    b.new_context = ctx0
    pg.wait_for_function('!document.getElementById("wie").hidden')
    t = pg.inner_text('#wie')
    assert '21,37' in t and 'jeszcze 5' in t and pg.locator('#wiL img').count() == 0, t
    pg.tap('#wiR')
    pg.wait_for_function("__J.G.st==='gra'&&__J.G.bk&&__J.G.lud.length===3")
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,w=[];for(let i=0;i<60*70&&G.st==='gra';i++){G.zycie=3;const e=G.ents.find(e=>e.lud&&e.st==='jedzie');if(e){if(!w.includes(e.lud.n)){w.push(e.lud.n);J.rysuj(.016)}G.tx=e.x;if(e.z>-60)e.hp=Math.min(e.hp,3)}J.tick(1/60)}G.zycie=1;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=Math.min(G.zycie,1);J.tick(1/60)}return [w,G.zep]}""")
    assert r[0] == ['Kowal', 'Twój rekord', 'Wójt'] and r[1] == ['Kowal', 'Wójt'], r
    pg.wait_for_function('document.getElementById("wA").textContent.includes("Miejsce 1")')
    pg.wait_for_timeout(300)
    assert zap[-1][0] == 'rk_zepchnij' and zap[-1][1]['p_nicki'] == ['Kowal', 'Wójt'], zap[-1]


def t_darcie_ryja(b, a):
    """Próba mikrofonu rozróżnia ciszę od ryku, ryk spycha auta, gardło się zdziera, a sama muzyka z głośnika nic nie robi."""
    import math, random, struct, tempfile, wave
    f = tempfile.NamedTemporaryFile(suffix='.wav', delete=False).name
    los = random.Random(3)
    with wave.open(f, 'wb') as w:
        w.setparams((1, 2, 48000, 0, 'NONE', ''))
        kawal = lambda sila: b''.join(struct.pack('<h', int(max(-1, min(1, sila * (los.gauss(0, .5) + math.sin(i * .1)))) * 32000)) for i in range(48000))
        # ryk trwa minutę, żeby wolna maszyna zdążyła przejść całą próbę
        w.writeframes(kawal(.002) * 5 + kawal(.45) * 60)
    br = b.browser_type.launch(executable_path=os.environ.get('CHROME') or None, args=ARGI + ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', f'--use-file-for-fake-audio-capture={f}%noloop'])
    pg = otworz(br, a)
    pg.tap('#bMi')
    pg.tap('#miD')
    pg.wait_for_function("document.getElementById('miS').textContent==='DRZYJ RYJA!'")
    assert not pg.evaluate('__J.MIC.on')
    pg.wait_for_function('__J.MIC.on')
    assert pg.inner_text('#miZ') == 'Jadę!' and pg.evaluate('__J.MIC.nad') > 9
    pg.tap('#miZ')
    assert 'włączone' in pg.inner_text('#bMi')
    br.close()
    os.unlink(f)
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,M=J.MIC,sum=(...v)=>10*Math.log10(v.reduce((s,d)=>s+10**(d/10),0));let t=0,krzyk=-200,gl=0;
      M.an='m';M.ao='o';M.on=true;M.tlo=-62;M.L=-18;M.zak=14;const out=()=>-16+6*Math.sin(t*15.7)+gl;M.db=a=>a==='o'?out():sum(-62,out()-20+2*Math.sin(t*3),krzyk);
      const leci=(s,f)=>{let mx=0;for(let i=0;i<s*60;i++){t+=1/60;M.krok(1/60);mx=Math.max(mx,M.r);f&&f()}return mx};
      const cisza=leci(20);krzyk=-14;const ryk=leci(.5);krzyk=-200;leci(1);gl=10;const glosniej=leci(3);gl=0;leci(6);krzyk=-14;const znow=leci(.5);leci(8);const halas=M.r;
      krzyk=-200;M.krok=()=>{};const bieg=r=>{J.nowa();G.nw=G.nb=G.ng=99;M.r=r;G.tx=G.x=0;G.ents=[{k:'auto',m:'auto_czerwone',x:0,lx:0,lane:1,z:-30,hp:900,hp0:900,v:5,hw:1.12,hl:2.2,st:'jedzie',t:0,fl:0,sc:1,yaw:0,roll:0,y:0,wt:0}];for(let i=0;i<60;i++){G.sh=0;J.tick(1/60)}return [900-(G.ents[0]?.hp??0),G.gaZ]};const a=bieg(0),b=bieg(1);J.nowa();M.r=1;let g=0;for(;g<600&&!G.gaZ;g++)J.tick(1/60);J.rysuj(.016);return {cisza,ryk,glosniej,znow,halas,a,b,g:g/60,hud:!document.getElementById('gar').hidden}}""")
    assert r['cisza'] == 0 and r['ryk'] > .5 and r['glosniej'] < .2 and r['znow'] > .5 and r['halas'] < .1, r
    assert r['a'][0] == 0 and r['b'][0] > 3 and 2 < r['g'] < 4 and r['hud'], r


def t_wyprawa(b, a):
    """Mapa otwiera kraje po kolei, gwiazdki i magnesy się zapisują, a przycisk po wygranej prowadzi dalej."""
    for w, h in ((390, 760), (360, 640)):
        pg = otworz(b, a, w=w, h=h)
        pg.tap('#zB')
        pg.tap('[data-k=mapa]')
        q = pg.locator('#mpZ').bounding_box()
        assert q['y'] + q['height'] <= h, q
        pg.tap('#mpS [data-m=cz]')
        assert pg.is_disabled('#mpJ') and 'Polska' in pg.inner_text('#mpJ')
    pg.tap('#mpZ')
    wygraj = """()=>{window.__stop=1;const J=__J,G=J.G;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=G.maxz;G.dzwT=0;G.maxc=99;G.winN=99;for(const e of G.ents)if(e.k==='boss'||e.k==='tir')e.hp=Math.min(e.hp,1);J.tick(1/60)}return [G.wygr,J.save.gw]}"""
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'")
    r = pg.evaluate(wygraj)
    assert r[0] and r[1]['pl'] == 7 and 'magnes' in pg.inner_text('#wL'), r
    assert pg.inner_text('#wE') == 'Dalej: Czechy'
    pg.tap('#wE')
    pg.wait_for_selector('#mpJ:not([disabled])')
    pg.tap('#mpJ')
    pg.wait_for_function("__J.G.kr==='cz'")
    r = pg.evaluate(wygraj)
    assert r[0] and r[1]['cz'] == 7 and not r[1].get('de') and pg.evaluate("[__J.otw('de'),__J.otw('at')]") == [True, False], r
    pg.reload()
    pg.wait_for_function('window.__J')
    assert pg.evaluate("[__J.save.kraj,__J.save.gw.cz]") == ['cz', 7]
    kod = pg.evaluate('__J.kod()')
    assert pg.evaluate('k=>__J.odkoduj(k).gw', kod)['cz'] == 7
    # bez końca zawsze jedzie po Polsce
    assert pg.evaluate("()=>{const J=__J;J.nowa(true);const r=[J.G.kr,J.G.szyb];J.domenu();return r}") == ['', 1]


def t_zasady_krajow(b, a):
    """Czechy: brak winiety ściąga policję. Niemcy: auto od tyłu boli tylko na czerwonym pasie. Austria: tunel gasi światło i się kończy. Bossowie krajów atakują i dają się pogonić."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,S=J.save,o={};S.gw={pl:7,cz:7,de:7};const jedz=(k,s,f)=>{S.kraj=k;J.nowa();G.nw=G.nb=G.nzd=999;for(let i=0;i<s*60;i++){G.nw=G.nb=G.ng=G.nzd=999;G.ents=G.ents.filter(e=>e.k!=='auto');G.gates=[];f(i);J.tick(1/60);if(i%40===0)J.rysuj(.016)}};
      let z=0;jedz('cz',45,()=>{if(G.win>0)G.proj=[];if(!G.win&&!z)z=G.t;G.zycie=3;G.tx=0});o.cz=[z>10&&z<25,G.dzwT>0];
      jedz('cz',30,()=>{G.zycie=3;const p=G.proj.find(p=>p.k==='winieta');if(p)G.tx=p.x});o.win=[G.winN>=3,G.dzwT];
      jedz('de',40,()=>{G.zycie=3;G.tx=0});o.de=G.dzwT>0;
      jedz('de',40,()=>{G.zycie=3;const q=G.tyl.map(q=>q.x);G.tx=J.pasy().find(l=>!q.some(x=>Math.abs(x-l)<1))});o.ucieczka=G.dzwT;
      let c=0,k=0;jedz('at',45,()=>{G.zycie=3;c=Math.max(c,G.ciem);if(c>=1&&G.ciem===0)k=1});o.at=[c,k];
      for(const q of ['policie','knedel','blitzer','krowa','jodler']){S.kraj='pl';J.nowa();G.plan=[q,q];G.t=49.9;G.ents=[];const r=new Set;for(let i=0;i<60*18;i++){G.zycie=5;for(const e of G.ents)if(e.b===q){e.hp=e.hp0;r.add(e.akt)}J.tick(1/60);for(const p of G.proj)r.add(p.k);if(i%97===0)J.rysuj(.016)}for(const e of G.ents)if(e.b===q)e.hp=1;for(let i=0;i<900&&G.ents.some(e=>e.b===q&&e.st==='jedzie');i++){G.zycie=5;G.tx=G.ents.find(e=>e.b===q).x;J.tick(1/60)}o[q]=[r.size,G.ents.some(e=>e.b===q&&e.st==='jedzie')]}return o}""")
    assert r['cz'] == [True, True] and r['win'] == [True, 0], r
    assert r['de'] and r['ucieczka'] == 0 and r['at'] == [1, 1], r
    for k in ('policie', 'knedel', 'blitzer', 'krowa', 'jodler'):
        assert r[k][0] >= 3 and not r[k][1], (k, r[k])


def t_zachod(b, a):
    """Włochy: skutery i uparci kierowcy. Francja: rondo puszcza dopiero przez SORTIE, a po szóstym kółku wyrzuca żandarm. Hiszpania: bez kawy Janusz zasypia. Portugalia: fala boli tylko na mokrych pasach."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,S=J.save,o={};for(const t of J.TRASA)S.gw[t.k]=7;const jedz=(k,s,f)=>{S.kraj=k;J.nowa();for(let i=0;i<s*60&&G.st==='gra';i++){G.zycie=3;G.kur=G.cis=0;G.nb=G.ng=G.nzd=999;f(i);J.tick(1/60);if(i%40===0)J.rysuj(.016)}};const puste=()=>{G.nw=999;G.ents=G.ents.filter(e=>e.k!=='auto')};
      let up=0;const sk=new Set;jedz('it',40,()=>{for(const e of G.ents){if(e.zt>50)up=1;if(e.sk)sk.add(e)}G.moc=6});o.it=[sk.size>3,up];
      let c=0;jedz('fr',75,()=>{puste();G.barT=99;if(G.ron)c=Math.max(c,G.ron.o);G.tx=G.zj?J.pasy().find(l=>Math.abs(l-G.zj.x)>1.6):0});o.zandarm=[c,G.ron===null,G.okr];
      jedz('fr',40,()=>{puste();G.barT=99;if(G.zj)G.tx=G.zj.x});o.zjazd=[G.ronN,G.ron===null,G.okr,G.t>20];
      let w=9;jedz('fr',40,()=>{G.nw=999;G.ronN=9;const q=G.ents.filter(e=>e.m==='barykada');if(q.length)w=Math.min(w,J.pasy().length-new Set(q.map(e=>e.lx)).size)});o.wolny=w;
      jedz('es',45,()=>{puste();G.proj=[];G.tx=0});o.sen=[G.zasn>0,G.dzwT>0];
      jedz('es',45,()=>{puste();G.tyl=[];const p=G.proj.find(p=>p.k==='kawa');if(p)G.tx=p.tx});o.kawa=G.zasn;jedz('es',30,()=>{puste();G.proj=[];G.sen=0;const q=G.tyl.map(q=>q.x);G.tx=J.pasy().find(l=>!q.some(x=>Math.abs(x-l)<1))});o.byki=G.dzwT;
      jedz('pt',45,()=>{puste();G.tx=0});o.fala=G.zmok>0;
      jedz('pt',45,()=>{puste();G.tx=G.fal?J.pasy().find(l=>!J.mokro(l)):0});o.sucho=G.zmok;
      for(const q of ['nonna','pizza','mim','traktor','byk','toro','gallo','falowa']){S.kraj='pl';J.nowa();G.plan=[q,q];G.t=49.9;G.ents=[];const r=new Set;for(let i=0;i<60*18;i++){G.zycie=5;G.nw=999;for(const e of G.ents)if(e.b===q){e.hp=e.hp0;r.add(e.akt)}J.tick(1/60);for(const p of G.proj)r.add(p.k);if(i%97===0)J.rysuj(.016)}for(const e of G.ents)if(e.b===q)e.hp=1;for(let i=0;i<900&&G.ents.some(e=>e.b===q&&e.st==='jedzie');i++){G.zycie=5;G.tx=G.ents.find(e=>e.b===q).x;J.tick(1/60)}o[q]=[r.size,G.ents.some(e=>e.b===q&&e.st==='jedzie')]}return o}""")
    assert r['it'] == [True, 1], r
    assert r['zandarm'][0] == 6 and r['zandarm'][1] and r['zandarm'][2] >= 6, r
    assert r['zjazd'] == [1, True, 0, True] and r['wolny'] == 1, r
    assert r['sen'] == [True, True] and r['kawa'] == 0 and r['byki'] == 0 and r['fala'] and r['sucho'] == 0, r
    for k in ('nonna', 'pizza', 'mim', 'traktor', 'byk', 'toro', 'gallo', 'falowa'):
        assert r[k][0] >= 2 and not r[k][1], (k, r[k])


def t_zakonczenie(b, a):
    """Wygrana w Portugalii pokazuje zakończenie i daje złoty lakier, a na każdym poziomie trudności wszystkie kraje się uruchamiają."""
    pg = otworz(b, a, json.dumps({'kasa': 0, 'lvl': 5, 'kraj': 'pt', 'gw': {k: 1 for k in ('pl', 'cz', 'de', 'at', 'it', 'fr', 'es')}, 'up': {}, 'tn': {}, 'ar': {}, 'ak': []}), w=360, h=640)
    pg.tap('#zT')
    pg.evaluate("document.querySelector('[data-g]').click()")
    assert pg.evaluate('__J.save.zl') == 0
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.kr==='pt'")
    w = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G;for(let i=0;i<60*400&&G.st==='gra';i++){G.zycie=G.maxz;for(const e of G.ents)if(e.k==='boss'||e.k==='tir')e.hp=Math.min(e.hp,1);J.tick(1/60)}return G.wygr}""")
    assert w and pg.is_visible('#fin') and '/ 24' not in pg.inner_text('#fiL') and '8 z 24' in pg.inner_text('#fiL'), pg.inner_text('#fiL')
    q = pg.locator('#fiZ').bounding_box()
    assert q['y'] + q['height'] <= 640, q
    pg.tap('#fiZ')
    pg.evaluate("document.querySelector('[data-g]').click();__J.rysuj(.016)")
    assert pg.evaluate('__J.save.zl') == 1
    kod = pg.evaluate('__J.kod()')
    assert pg.evaluate('k=>{const o=__J.odkoduj(k);return [o.zl,o.kraj,o.gw.pt&1]}', kod) == [1, 'pt', 1]
    for tr in (1, 2):
        r = pg.evaluate("""tr=>{const J=__J,G=J.G,S=J.save,o=[];S.tro=2;S.tr=tr;for(const k of ['cz','de','at','it','fr','es','pt']){S.kraj=k;J.nowa();for(let i=0;i<60*60&&G.st==='gra';i++){G.zycie=9;J.tick(1/60);if(i%90===0)J.rysuj(.016)}o.push(G.st==='gra'&&G.kr===k&&isFinite(G.x))}return o}""", tr)
        assert all(r), (tr, r)


def t_przyczepy_i_golfetti(b, a):
    """Golfetti i przyczepy kupuje się w tuningu, większe wymagają gwiazdek, a każda robi swoje."""
    pg = otworz(b, a, json.dumps({'kasa': 200000, 'lvl': 3, 'gw': {'pl': 1}, 'up': {}, 'tn': {}, 'ar': {}, 'ak': []}))
    pg.tap('#zT')
    pg.tap('[data-w]')
    assert pg.evaluate("[__J.save.woz,__J.save.kasa]") == ['golf', 175000]
    pg.tap('[data-p=kurnik]')
    assert pg.evaluate("__J.save.prz") == '' and 'na mapie' in pg.inner_text('[data-p=kurnik]')
    pg.tap('[data-p=kiosk]')
    assert pg.evaluate("[__J.save.prz,__J.save.kasa]") == ['kiosk', 163000]
    pg.tap('[data-w]')
    assert pg.evaluate("__J.save.woz") == ''
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,S=J.save,o={};for(const k of ['','kiosk','kurnik','basen','dom']){S.prz=k;J.nowa();let b=0,ku=0;for(let i=0;i<60*30;i++){G.zycie=Math.max(G.zycie,2);if(G.bon.bigos)b=1;ku=Math.max(ku,G.kury.length);if(k==='basen'&&i===1200){G.proj=[{k:'kotlet',x:G.x,z:-10,tx:G.x,y:1,vy:0,v:1,t:0}];G.przT=0}J.tick(1/60);if(k==='basen'&&i===1200)o.fala=G.przT;if(i%50===0)J.rysuj(.016)}o[k||'bez']=[G.ster,G.maxz,b,ku]}S.woz='golf';S.prz='';J.nowa();o.golf=[G.ster,G.maxz,G.szw];J.rysuj(.016);return o}""")
    assert r['bez'][0] == 20 and r['dom'][0] < r['basen'][0] < r['kurnik'][0] < r['kiosk'][0] < 20, r
    assert r['dom'][1] == r['bez'][1] + 2 and r['kiosk'][2] and r['kurnik'][3] and r['fala'] > 10, r
    assert r['golf'][0] > 20 and r['golf'][1] == r['bez'][1] - 1, r


def t_obsada(b, a):
    """Każdy boss z odcinków wjeżdża, atakuje i da się go pogonić."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,o={};for(const k of ['f16','elektryk','busiarz','sum','dentysta','szef','okienko','kapitan']){J.nowa();G.plan=[k,k];G.t=49.9;G.ents=[];const r=new Set;let n=0;for(let i=0;i<60*60&&!G.ents.some(e=>e.b===k);i++)J.tick(1/60);for(let i=0;i<60*14;i++){G.zycie=5;for(const e of G.ents)if(e.b===k){e.hp=e.hp0;r.add(e.akt)}J.tick(1/60);for(const p of G.proj)r.add(p.k);if(i%97===0)J.rysuj(.016)}for(const e of G.ents)if(e.b===k){e.hp=1}for(let i=0;i<900&&G.ents.some(e=>e.b===k&&e.st==='jedzie');i++){G.zycie=5;G.tx=G.ents.find(e=>e.b===k).x;J.tick(1/60)}o[k]=[[...r].length,G.ents.some(e=>e.b===k&&e.st==='jedzie')]}return o}""")
    assert all(x[0] >= 3 and not x[1] for x in r.values()), r


def t_f16_i_samolot(b, a):
    """Nalot boli tylko na czerwonym pasie, a samolot zostawia walizki z kasą."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,o=[];for(const stoi of[1,0]){J.nowa();G.t=12;G.ents=[];G.nw=G.nb=G.ng=G.nzd=99;J.zdarzenie('f16');const p=G.zd.pasy[0],z=G.zycie;G.tx=G.x=stoi?p:J.pasy().find(l=>!G.zd.pasy.includes(l));for(let i=0;i<150;i++){J.tick(1/60);if(i%30===0)J.rysuj(.016)}o.push(z-G.zycie)}
      J.nowa();G.ents=[];G.nw=G.nb=G.ng=G.nzd=99;const k=G.kasa;J.zdarzenie('samolot');for(let i=0;i<500;i++){const q=G.proj.find(p=>p.k==='walizka');if(q)G.tx=q.tx;J.tick(1/60);if(i%30===0)J.rysuj(.016)}o.push(G.kasa-k);return o}""")
    assert r[0] == 1 and r[1] == 0 and r[2] >= 60, r


def t_bilet_egipt(b, a):
    """Bilet kosztuje 5000 zł, bez kasy się nie kupi, a z mapy wraca się do Polski."""
    pg = otworz(b, a)
    pg.evaluate('__J.save.kasa=4999;__J.zakladka(3)')
    pg.tap('[data-k=eg]')
    assert pg.evaluate('[__J.save.kasa,__J.save.kraj]') == [4999, 'pl']
    pg.evaluate('__J.save.kasa=30000;__J.zakladka(3)')
    pg.tap('[data-k=eg]')
    assert pg.evaluate('[__J.save.kasa,__J.save.kraj]') == [25000, 'eg']
    r = pg.evaluate("""()=>{window.__stop=1;const J=__J,G=J.G,a=new Set,bo=new Set;J.nowa();for(let i=0;i<60*220&&G.st==='gra';i++){G.zycie=5;G.moc=8;J.tick(1/60);for(const e of G.ents){if(e.k==='auto')a.add(e.m);if(e.k==='boss')bo.add(e.b)}}J.rysuj(.016);return [[...a],[...bo],G.st,J.save.nr,J.save.nrE]}""")
    assert 'wielblad' in r[0] and 'tuktuk' in r[0], r
    assert 'mirek' in r[1] and 'mumia' in r[1], r
    assert r[3] == 1, 'Egipt ruszył licznik poziomów Polski'
    pg.evaluate('__J.domenu();__J.zakladka(3)')
    pg.tap('[data-k=mapa]')
    pg.tap('#mpS [data-m=pl]')
    pg.tap('#mpJ')
    assert pg.evaluate('__J.save.kraj') == 'pl'


def t_bijatyka_dotyk(b, a):
    """Cała droga palcem: menu, wybór rywala, ciosy, pauza, powrót."""
    pg = otworz(b, a)
    pg.tap('#startB', force=True)
    assert pg.is_visible('#wWyb') and pg.locator('#wLis button:disabled').count() == 7
    pg.tap('#wGo', force=True)
    pg.evaluate("()=>{window.__stop=1;const B=__J.BIJ;while(B.S.faza!=='walka')B.tick(1/60);B.stan().X.my=99}")
    for guzik, stan in (('#wB1', 'j1'), ('#wB2', 'kop')):
        pg.evaluate("()=>{const B=__J.BIJ,{J,X}=B.stan();J.x=-3;X.x=.5;for(let i=0;i<90;i++){X.my=99;B.tick(1/60)}}")
        pg.tap(guzik, force=True)
        r = pg.evaluate("()=>{const B=__J.BIJ;B.tick(1/60);B.tick(1/60);return B.stan().J.mv}")
        assert r == stan, (guzik, r)
    q = pg.locator('#wPad').bounding_box()
    pg.evaluate("()=>{const B=__J.BIJ;for(let i=0;i<60;i++){B.stan().X.my=99;B.tick(1/60)}}")
    pg.mouse.move(q['x'] + q['width'] * .9, q['y'] + q['height'] / 2)
    pg.mouse.down()
    r = pg.evaluate("()=>{const B=__J.BIJ,x=B.stan().J.x;for(let i=0;i<20;i++){B.stan().X.my=99;B.tick(1/60)}return B.stan().J.x-x}")
    pg.mouse.up()
    assert r > .3, f'nie idzie: {r}'
    for i in ('wPad', 'wB1', 'wB2', 'wB3', 'wX'):
        k = pg.locator('#' + i).bounding_box()
        assert k['x'] >= 0 and k['x'] + k['width'] <= 390 and k['y'] + k['height'] <= 760, i
    pg.tap('#wX')
    assert pg.evaluate('__J.BIJ.S.pauza') and pg.is_visible('#wKon')
    pg.tap('#wKd', force=True)
    assert not pg.evaluate('__J.BIJ.S.pauza')
    pg.tap('#wX')
    pg.tap('#wKm')
    assert pg.is_visible('#menu') and pg.evaluate('__J.G.st') == 'menu'


def t_dlugie_z_oczu(b, a):
    """Długie trafiają z daleka, skok je przeskakuje, garda osłabia."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const B=__J.BIJ,w=[];for(const t of['stoi','blok','skok']){B.start('kurier');B.S.faza='walka';B.S.auto=false;B.S.manekin=true;const{J,X}=B.stan();J.en=50;J.x=-1.5;X.x=1.5;B.guzik('D');const h=X.hp;
      for(let i=0;i<75;i++){X.cel={x:0,b:t==='blok'?9:0};if(t==='skok'){X.y=1.6;X.vy=0;X.st='skok'}B.tick(1/60)}w.push(+(h-X.hp).toFixed(1))}return w}""")
    assert r[0] > 10 and 0 < r[1] < r[0] * .5 and r[2] == 0, r


def t_silowanie(b, a):
    """Gdy obaj świecą z oczu, zaczyna się siłowanie i da się je wygrać klikaniem."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const B=__J.BIJ;B.start('helmut');B.S.faza='walka';B.S.auto=false;B.S.manekin=true;const{J,X}=B.stan();J.en=X.en=50;J.x=-1.6;X.x=1.6;B.guzik('D');for(let i=0;i<12;i++)B.tick(1/60);X.st='dlugie';X.t=0;X.pal=0;X.pali=false;
      const h=X.hp;let bylo=false;for(let i=0;i<400;i++){B.tick(1/60);if(B.S.kl){bylo=true;if(i%8===0)B.guzik('D')}else if(bylo)break}return [bylo,h-X.hp,J.hp]}""")
    assert r[0] and r[1] > 10 and r[2] >= 100, r


def t_bijatyka_balans(b, a):
    """Każdą walkę da się skończyć, drabinka rośnie, klepanie jednego przycisku nie wystarcza na Zdzicha."""
    pg = otworz(b, a)
    w = pg.evaluate("""()=>{window.__stop=1;const B=__J.BIJ,o={};for(const k of B.KOL){let w=0;for(let i=0;i<30;i++){__J.save.bij={pok:7,ng:0,wyg:0};Object.assign(__J.save.up,{zar:0,blacha:0});B.start(k);B.S.auto=true;let q=0;while(B.S.faza!=='koniec'){B.tick(1/60);if(q++>30000)return 'zawieszona walka: '+k}if(B.stan().J.rece>1)w++}o[k]=w}return o}""")
    print('   wygrane bota na 30:', w)
    assert isinstance(w, dict), w
    assert w['kurier'] >= 20 and w['tesciowa'] <= 15 and w['tesciowa'] < w['straznik'], w


def t_bijatyka_nagroda(b, a):
    """Wygrana odblokowuje następnego, kasa jest wspólna z garażem."""
    pg = otworz(b, a)
    r = pg.evaluate("""()=>{window.__stop=1;const B=__J.BIJ,o=[];for(const k of B.KOL){B.start(k);let q=0;while(B.S.faza!=='koniec'&&q++<9000){B.stan().J.hp=100;const X=B.stan().X;X.hp=Math.min(X.hp,3);B.S.auto=true;B.tick(1/60)}o.push([__J.save.bij.pok,__J.save.bij.ng,__J.save.kasa])}return o}""")
    assert [x[0] for x in r] == [1, 2, 3, 4, 5, 6, 7, 0] and r[-1][1] == 1, r
    assert all(x[2] < y[2] for x, y in zip(r, r[1:])), r
    assert pg.evaluate("JSON.parse(localStorage.getItem('janusz-lewy-pas')).kasa") == r[-1][2]


GRA = """async()=>{const A=__J.A,x=A.ctx,a=x.createAnalyser(),d=new Float32Array(2048);A.mus.connect(a);const t=x.currentTime;let m=0;for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,100));a.getFloatTimeDomainData(d);for(const v of d)m=Math.max(m,Math.abs(v))}return [x.state,+(x.currentTime-t).toFixed(1),+m.toFixed(3),A.gra]}"""


def t_radio(b, a):
    """Każda stacja gra, przełącza się jednym przyciskiem i zostaje po odświeżeniu."""
    pg = otworz(b, a)
    pg.evaluate('()=>{window.__stop=1;__J.save.m=0;__J.save.st="banger"}')
    for st in ('techno', 'rap', 'banger'):
        pg.tap('#ust .radio')
        pg.wait_for_function('s=>__J.A.gra===s', arg=st)
        pg.wait_for_timeout(600)
        r = pg.evaluate(GRA)
        assert r[0] == 'running' and r[1] > .5 and r[2] > .02 and r[3] == st, (st, r)
        assert st in pg.inner_text('#ust .radio').lower()
    pg.tap('#ust .radio')
    pg.wait_for_timeout(1500)
    assert 'cisza' in pg.inner_text('#ust .radio') and pg.evaluate(GRA)[2] < .01
    pg.tap('#ust .radio')
    pg.tap('#ust .radio')
    pg.reload()
    pg.wait_for_function('window.__J')
    assert 'Rap' in pg.inner_text('#ust .radio')


def t_cisza(b, a):
    """Głośnik w menu i w pauzie wycisza wszystko i pamięta to po odświeżeniu, a pasek bossa nie leży na bossie."""
    pg = otworz(b, a)
    pg.tap('#ust .cicho')
    assert pg.evaluate('__J.A.gl.gain.value') == 0 and pg.evaluate('__J.save.c') == 1
    pg.reload()
    pg.wait_for_function('window.__J')
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'&&__J.A.gl")
    assert pg.evaluate('__J.A.gl.gain.value') == 0
    pg.tap('#pauza', force=True)
    pg.tap('#pz .cicho')
    assert pg.evaluate('__J.A.gl.gain.value') == 1 and pg.get_attribute('#pz .cicho', 'aria-pressed') == 'true'
    q = pg.evaluate("()=>{document.getElementById('boss').hidden=false;const r=document.getElementById('boss').getBoundingClientRect();return [r.top,r.bottom,r.width]}")
    assert q[1] < 125 and q[2] > 150, q


def t_powrot_iphone(b, a):
    """Wyjście z przeglądarki i powrót na iPhonie: po dotknięciu dźwięk gra dalej, kilka razy z rzędu."""
    ctx = b.new_context(viewport={'width': 390, 'height': 760}, has_touch=True, is_mobile=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Version/18.0 Mobile/15E148 Safari/604.1')
    ctx.add_init_script('window.__RK={url:"",key:""}')
    pg = ctx.new_page()
    pg.set_default_timeout(90000)
    pg.on('pageerror', lambda e: BLEDY.append('wyjątek: ' + str(e)[:300]))
    pg.goto(a)
    pg.wait_for_function('window.__J', timeout=180000)
    pg.tap('#start', force=True)
    pg.wait_for_function("__J.G.st==='gra'&&__J.A.war")
    pg.evaluate('()=>{window.__stop=1}')
    for i in range(3):
        # iPhone zostawia zamknięty albo martwy silnik
        pg.evaluate("""i=>{window.stary=__J.A.ctx;Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));if(i===1)stary.close()}""", i)
        pg.wait_for_timeout(200)
        pg.evaluate("()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}")
        assert pg.is_visible('#pzD')
        pg.tap('#pzD', force=True)
        pg.wait_for_function('__J.A.ctx!==stary&&__J.A.war')
        pg.wait_for_timeout(600)
        r = pg.evaluate(GRA)
        assert r[0] == 'running' and r[1] > .5 and r[2] > .02, (i, r)
    assert pg.evaluate('Object.keys(__J.A.buf).length') > 25, 'zginęły głosy'


def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Cichy)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_port}/'
    filtr = sys.argv[1] if len(sys.argv) > 1 else ''
    zle = 0
    with sync_playwright() as p:
        opcje = {'args': ARGI}
        if os.environ.get('CHROME'):
            opcje['executable_path'] = os.environ['CHROME']
        for n, f in [(n, f) for n, f in globals().items() if n.startswith('t_') and filtr in n]:
            b = p.chromium.launch(**opcje)
            BLEDY.clear()
            try:
                f(b, adres)
                assert not BLEDY, BLEDY[:3]
                print('OK  ', n[2:], '-', f.__doc__, flush=True)
            except Exception:
                zle += 1
                print('ŹLE ', n[2:], '-', f.__doc__, flush=True)
                traceback.print_exc()
            b.close()
    print('Wszystko przeszło.' if not zle else f'Nie przeszło: {zle}')
    sys.exit(1 if zle else 0)


if __name__ == '__main__':
    main()
