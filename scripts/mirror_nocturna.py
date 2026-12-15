#!/usr/bin/env python3
"""Cotejar los 20 premios de Ciudad Nocturna y publicar JSON de respaldo.

Se exigen DOS pizarras independientes con los 20 premios idénticos y en orden.
No publica resultados parciales, de otro día, ni extrae números de otros turnos.
"""
import datetime as dt
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[1]
TZ = ZoneInfo("America/Argentina/Buenos_Aires")
TN = "https://tn.com.ar/quinielas-loterias/quiniela-nacional/"
CABEZA = "https://www.alacabeza.com/quiniela/ciudad/{date}/nocturna"
SOURCES = (TN, CABEZA)
NUMBER = re.compile(r"(?<!\d)(0?[1-9]|1\d|20)\s+(\d{4})(?!\d)")
SECTION = re.compile(r"\bNocturna\b", re.I)


def html_to_text(html):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")
    for node in soup(["script", "style", "noscript", "header", "footer"]):
        node.decompose()
    return soup.get_text(" ", strip=True)


def find_twenty(page_text, date):
    formatted = date.strftime("%d/%m/%Y")
    simplified = f"{date.day}/{date.month}/{date.year}"
    for head in SECTION.finditer(page_text):
        chunk = page_text[head.start():head.start() + 5500]
        first = chunk[:180]
        if formatted not in first and simplified not in first and date.isoformat() not in first:
            continue
        # No aceptar posiciones pertenecientes a Vespertina u otro turno.
        following = re.search(r"\b(Vespertina|Matutina|Primera|Previa)\b", chunk, re.I)
        if following and following.start() > 80:
            chunk = chunk[:following.start()]
        pairs = list(NUMBER.finditer(chunk))
        for start, m in enumerate(pairs):
            if int(m.group(1)) != 1:
                continue
            seq = [m.group(2)]
            last_pos = m.end()
            for subsequent in pairs[start + 1:]:
                if int(subsequent.group(1)) != len(seq) + 1:
                    break
                if subsequent.start() - last_pos > 95:
                    break
                seq.append(subsequent.group(2))
                last_pos = subsequent.end()
                if len(seq) == 20:
                    return seq
    return None


def download(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; MiPollaResults/1.0; github-actions)",
            "Accept": "text/html",
        },
    )
    with urllib.request.urlopen(request, timeout=18) as resp:
        return resp.read().decode("utf-8", "replace")


def fetch_date(date):
    sources = {}
    for url in SOURCES:
        target = url.format(date=date.isoformat())
        try:
            text = html_to_text(download(target))
            numbers = find_twenty(text, date)
            if numbers:
                sources[target] = numbers
                print(f"OK {date} {target} first={numbers[0]}")
            else:
                print(f"NO_20 {date} {target}")
        except Exception as e:
            print(f"ERROR {date} {target}: {type(e).__name__}: {e}")
    if len(sources) != 2:
        print(f"Pendiente: {date} sin dos fuentes completas.")
        return None
    first, second = list(sources.values())
    if first != second:
        print(f"DISCREPANCIA {date}: no se publicará ningún resultado.")
        return None
    return {
        "schema": "mi-polla-nocturna-v1",
        "fecha": date.isoformat(),
        "turno": "nocturna",
        "numeros": first,
        "estado": "cotejado",
        "fuentes": list(sources),
        "nota": "Los 20 premios coinciden en dos pizarras independientes. No sustituye el extracto oficial."
    }


def main():
    now = dt.datetime.now(TZ)
    candidates = [now.date() - dt.timedelta(days=n) for n in (0, 1)]
    # El lunes 14 forma parte de la verificación inicial de puesta en marcha.
    if "--check-14" in sys.argv:
        candidates = [dt.date(2026, 12, 14)]
    changes = []
    for date in candidates:
        if date.weekday() == 6:
            continue
        data = fetch_date(date)
        if not data:
            continue
        dest = ROOT / "results" / "ciudad" / (date.isoformat() + ".json")
        content = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        if dest.exists():
            try:
                existing = json.loads(dest.read_text(encoding="utf-8"))
            except Exception:
                existing = None
            if existing and existing.get("numeros") == data["numeros"]:
                print(f"Sin cambios {date}.")
                continue
            # No sobrescribir silenciosamente un extracto previamente cotejado.
            print(f"ALERTA: cambió un extracto cotejado de {date}; revisar manualmente.")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        changes.append(str(dest.relative_to(ROOT)))
        print(f"CREADO {dest.relative_to(ROOT)}.")
    print("ARCHIVOS_NUEVOS=" + ",".join(changes))


if __name__ == "__main__":
    main()
