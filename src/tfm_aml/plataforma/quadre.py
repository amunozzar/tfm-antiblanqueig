"""Bloc 10b (D27): quadre de comandament de l'analista."""

import base64
import gzip
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from tfm_aml import missatges
from tfm_aml.plataforma import bd, revisions
from tfm_aml.plataforma import consultes as q
from tfm_aml.plataforma.consultes import alertes, estat

registre = missatges.obte(__name__)


class Control:
    """Velocitat i pausa de la simulació, compartides entre el servidor i el simulador."""

    def __init__(self, velocitat: float):
        self.bloqueig = threading.Lock()
        self.velocitat = float(velocitat)
        self.pausa = False
        # «Màxim»: el simulador no espera el rellotge, sinó que el servei acabi els lots pendents.
        self.maxim = False
        self.atura = False

    def aplica(self, accio: str, valor=None) -> None:
        with self.bloqueig:
            if accio == "pausa":
                self.pausa = True
            elif accio == "continua":
                self.pausa = False
            elif accio == "velocitat" and valor is not None:
                self.velocitat = max(0.1, min(float(valor), 3600.0))
                self.maxim = False
            elif accio == "maxim":
                self.maxim = True

    def estat(self) -> dict:
        with self.bloqueig:
            return {"velocitat": self.velocitat, "pausa": self.pausa, "maxim": self.maxim}


# Servidor


def a_json(dades, xifres=None) -> bytes:
    return json.dumps(q.neteja(dades, xifres), ensure_ascii=False, separators=(",", ":")).encode(
        "utf-8"
    )


def respon_api(con, cami: str, parametres: dict, control=None):
    """Resposta d'una ruta de l'API (None si la ruta no existeix)."""

    def p(nom, defecte=None):
        return parametres.get(nom, [defecte])[0]

    if cami == "estat":
        return estat(con, control)
    if cami == "alertes":
        return alertes(con, int(p("des_de", 0)))
    if cami == "transaccio":
        return q.transaccio(con, int(p("id")))
    if cami == "compte":
        return q.compte(con, str(p("id")))
    if cami == "veinat":
        return q.veinat(con, str(p("compte")), int(float(p("ini"))), int(float(p("fi"))))
    if cami == "cerca":
        return q.cerca(con, str(p("q", "")))
    if cami == "patro":
        return q.patro(con, str(p("id")))
    return None


def servidor(ruta_bd: Path, port: int, control=None) -> ThreadingHTTPServer:
    """Servidor local del quadre (en un fil a part)."""

    class Gestor(BaseHTTPRequestHandler):
        def log_message(self, *args):
            return

        def respon(self, cos: bytes, tipus: str) -> None:
            self.send_response(200)
            self.send_header("Content-Type", tipus)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                self.wfile.write(cos)
            except (BrokenPipeError, ConnectionAbortedError, ConnectionResetError):
                # El navegador ha tancat la connexió (pàgina recarregada o tancada): no passa res.
                return

        def do_GET(self):
            url = urlparse(self.path)
            if url.path == "/":
                return self.respon(pagina().encode("utf-8"), "text/html; charset=utf-8")
            if url.path == "/api/revisions":
                return self.respon(
                    a_json(revisions.llegeix(ruta_bd)), "application/json; charset=utf-8"
                )
            if url.path == "/api/historial":
                id_tx = parse_qs(url.query).get("id", [None])[0]
                try:
                    llista = revisions.historial(ruta_bd, id_tx)
                except ValueError:
                    return self.send_error(400)
                return self.respon(a_json(llista), "application/json; charset=utf-8")
            if not url.path.startswith("/api/"):
                return self.send_error(404)
            con = bd.lectura(ruta_bd)
            try:
                dades = respon_api(con, url.path[5:], parse_qs(url.query), control)
            except (KeyError, ValueError, TypeError):
                return self.send_error(400)
            finally:
                con.close()
            if dades is None:
                return self.send_error(404)
            self.respon(a_json(dades), "application/json; charset=utf-8")

        def do_POST(self):
            cami = urlparse(self.path).path
            mida = int(self.headers.get("Content-Length", 0))
            try:
                ordre = json.loads(self.rfile.read(mida) or b"{}")
            except ValueError:
                return self.send_error(400)
            if cami == "/api/revisions/esborra":
                # Doble confirmació a la pàgina; aquí es torna a exigir la paraula escrita.
                if str(ordre.get("confirmacio", "")).strip().lower() != "esborra":
                    return self.send_error(400)
                r = revisions.arxiva(ruta_bd)
                return self.respon(
                    a_json(r if r else {"arxiu": None, "revisions": 0}),
                    "application/json; charset=utf-8",
                )
            if cami == "/api/revisio":
                try:
                    r = revisions.desa(
                        ruta_bd,
                        ordre["id"],
                        ordre.get("investigada", False),
                        ordre.get("resultat", ""),
                        ordre.get("nota", ""),
                        ordre.get("segons"),
                    )
                except (KeyError, ValueError, TypeError):
                    return self.send_error(400)
                return self.respon(a_json(r), "application/json; charset=utf-8")
            if cami != "/api/control" or control is None:
                return self.send_error(404)
            control.aplica(ordre.get("accio", ""), ordre.get("valor"))
            self.respon(a_json(control.estat()), "application/json; charset=utf-8")

    s = ThreadingHTTPServer(("127.0.0.1", port), Gestor)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def desa_estatic(ruta_bd: Path, ruta_html: Path) -> None:
    """Còpia del quadre en un sol fitxer HTML. Hi van l'estat, totes les alertes i les fitxes ja
    calculades de cada transacció amb alerta, de cada compte que hi intervé i de cada patró
    injectat, en una versió més lleugera (consultes.ESTATIC). Sense servidor, l'ampliació dels
    gràfics, les transaccions sense alerta i les darreres transaccions dels comptes no hi són."""
    e_ = q.ESTATIC
    bd.assegura_indexos(ruta_bd)
    con = bd.lectura(ruta_bd)
    try:
        e = estat(con)
        llista = alertes(con)
        respostes = {}
        for i in sorted({a["id"] for a in llista}):
            respostes[f"transaccio/{i}"] = q.transaccio(con, i, e_["maxim"], e_["ids_max"])
        for c in sorted({a["origen"] for a in llista}.union(a["desti"] for a in llista)):
            respostes[f"compte/{c}"] = q.compte(
                con, c, e_["maxim"], e_["ids_max"], e_["llista_max"], recents=False
            )
        for p in e.get("patrons", []):
            respostes[f"patro/{p['patro']}"] = q.patro(con, p["patro"])
    finally:
        con.close()
    # Les dades van comprimides (gzip i base64) i la pàgina les descomprimeix amb
    # DecompressionStream; sense comprimir, el fitxer seria unes deu vegades més gran.
    dades = {"estat": e, "alertes": llista, "respostes": respostes}
    dades["revisions"] = revisions.llegeix(ruta_bd)
    dades["historial"] = revisions.historial(ruta_bd)
    cru = a_json(dades, e_["xifres"])
    comprimit = base64.b64encode(gzip.compress(cru, compresslevel=9, mtime=0)).decode("ascii")
    html = pagina().replace("/*DADES*/null", json.dumps({"comprimit": comprimit}))
    ruta_html.parent.mkdir(parents=True, exist_ok=True)
    ruta_html.write_text(html, encoding="utf-8")


def quadre(arguments: list[str]) -> int:
    """Tasca «bloc10 quadre»: serveix el quadre d'una execució ja feta."""
    import argparse
    import webbrowser

    from tfm_aml.plataforma.especificacio import RUTA_PAQUET

    lector = argparse.ArgumentParser(prog="bloc10 quadre")
    lector.add_argument("--execucio", default="sistema", choices=["sistema", "directe"])
    lector.add_argument("--port", type=int, default=8050)
    lector.add_argument(
        "--estatic",
        action="store_true",
        help="només torna a escriure la còpia estàtica (reports/plataforma) i acaba",
    )
    opcions = lector.parse_args(arguments)
    ruta = RUTA_PAQUET / f"{opcions.execucio}.sqlite"
    if not ruta.exists():
        raise SystemExit(f"Falta {ruta}: executa abans «bloc10 {opcions.execucio}».")
    bd.assegura_indexos(ruta)
    if opcions.estatic:
        from tfm_aml.plataforma.especificacio import RUTA_INFORMES_PLATAFORMA

        desti = RUTA_INFORMES_PLATAFORMA / f"quadre_{opcions.execucio}.html"
        inici = time.perf_counter()
        desa_estatic(ruta, desti)
        registre.info(
            f"Còpia estàtica a {desti} ({desti.stat().st_size / 1e6:.1f} MB, "
            f"{time.perf_counter() - inici:.0f} s)"
        )
        return 0
    s = servidor(ruta, opcions.port)
    adreca = f"http://localhost:{opcions.port}"
    print(f"Quadre a {adreca} (Ctrl+C per aturar)")
    webbrowser.open(adreca)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        s.shutdown()
    return 0


def pagina() -> str:
    from tfm_aml.plataforma.pagina import HTML

    return HTML
