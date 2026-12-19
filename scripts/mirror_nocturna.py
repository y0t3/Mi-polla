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
QUESALIO = "https://quesalio.com.ar/quiniela/ciudad-buenos-aires/{date}"
NOTITIMBAS = "https://notitimbas.com/quiniela/nacional"
VIVI = "https://vivitusuerte.com/api/juegos/pizarras?fecha={date}&url=ciudad"
SOURCES = (VIVI, TN, CABEZA, QUESALIO, NOTITIMBAS)
NUMBER = re.compile(r"(?<!\d)(0?[1-9]|1\d|20)\s+(\d{4})(?!\d)")
SECTION = re.compile(r"\bNocturna\b", re.I)


def find_vivi(payload):
    """API pública de Viví Tu Suerte: datos['4'] = Ciudad Nocturna.

    El endpoint cabezasDiarias solo ofrece el primer premio y NO sirve
    para extraer los otros diecinueve puestos.
    """
    if not isinstance(payload, dict) or payload.get("error") != 0:
        return None
    turns = payload.get("datos")
    if not isinstance(turns, dict):
        return None
    nocturna = turns.get("4")
    if not isinstance(nocturna, dict):
        return None
    numeros = [nocturna.get(f"momento_dato_{i}") for i in range(1, 21)]
    if any(not isinstance(n, str) or not re.fullmatch(r"\d{4}", n) for n in numeros):
        return None
    return numeros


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


def find_quesalio(page_text, date):
    """Lee la tabla de dos columnas 1/11,2/12,... de Qué Salió.

    No aceptar otros turnos ni otra fecha: empieza exactamente en la sección
    'Nocturna · 15 de diciembre de 2026', nunca en los tabs de navegación.
    """
    months = ("enero", "febrero", "marzo", "abril", "mayo", "junio",
              "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")
    pat = re.compile(
        rf"\bNocturna\s*[·:–-]\s*{date.day}\s+de\s+"
        rf"{months[date.month - 1]}\s+de\s+{date.year}\b", re.I)
    match = pat.search(page_text)
    if not match:
        return None
    segment = page_text[match.end():match.end()+1700]
    # La leyenda 'Cabeza en ...' sigue a la tabla del turno.
    separator = re.search(r"\bCabeza en\b|\bOtras quinielas\b", segment, re.I)
    if separator:
        segment = segment[:separator.start()]
    found = {}
    for m in NUMBER.finditer(segment):
        position, number = int(m.group(1)), m.group(2)
        if position in found and found[position] != number:
            return None
        found[position] = number
    return [found[i] for i in range(1, 21)] if len(found) == 20 else None


def find_notitimbas(page_text, date):
    """Lee la lista ordinal del extracto 01 1º:4791 ... 20 20º:4884."""
    if date.strftime("%d/%m/%Y") not in page_text and not re.search(
        rf"\b{date.day}\s+de\s+"
        rf"{('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())[date.month - 1]}"
        rf"\s+de\s+{date.year}\b", page_text, re.I):
        return None
    # Evita la Nocturna de Provincia: exige Nacional (Ciudad).
    pat = re.compile(
        rf"\bNacional\s*\(Ciudad\)\s*Nocturna\b.{{0,80}}"
        rf"\b{date.day}/{date.month:02d}\b", re.I)
    candidate = pat.search(page_text)
    if not candidate:
        return None
    section = page_text[candidate.end():candidate.end()+1600]
    stop = re.search(r"Sorteo finalizado|Quiniela de Provincia", section, re.I)
    if stop:
        section = section[:stop.start()]
    seq = {}
    for m in re.finditer(r"(?<!\d)(0?[1-9]|1\d|20)\s+(0?[1-9]|1\d|20)[º°]:\s*(\d{4})(?!\d)", section):
        a, b, number = int(m.group(1)), int(m.group(2)), m.group(3)
        if a != b or (a in seq and seq[a] != number):
            return None
        seq[a] = number
    return [seq[i] for i in range(1, 21)] if len(seq) == 20 else None


def download(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; MiPollaResults/1.0; github-actions)",
            "Accept": "application/json" if "/api/" in url else "text/html",
        },
    )
    with urllib.request.urlopen(request, timeout=18) as resp:
        return resp.read().decode("utf-8", "replace")


def fetch_date(date):
    sources = {}
    for url in SOURCES:
        target = url.format(date=date.isoformat())
        try:
            body = download(target)
            if url == VIVI:
                numbers = find_vivi(json.loads(body))
            else:
                text = html_to_text(body)
                parser = (find_quesalio if url == QUESALIO else
                          find_notitimbas if url == NOTITIMBAS else find_twenty)
                numbers = parser(text, date)
            if numbers:
                sources[target] = numbers
                print(f"OK {date} {target} first={numbers[0]}")
            else:
                print(f"NO_20 {date} {target}")
        except Exception as e:
            print(f"ERROR {date} {target}: {type(e).__name__}: {e}")
    if len(sources) < 2:
        print(f"Pendiente: {date} sin dos fuentes completas.")
        return None
    grouped = {}
    for source_url, numbers in sources.items():
        grouped.setdefault(tuple(numbers), []).append(source_url)
    if len(grouped) > 1:
        print(f"DISCREPANCIA {date}: entre fuentes; no se publicará ningún resultado.")
        return None
    (numbers, matching_sources), = grouped.items()
    if len(matching_sources) < 2:
        print(f"Pendiente: {date} sin coincidencia entre dos fuentes.")
        return None
    return {
        "schema": "mi-polla-nocturna-v1",
        "fecha": date.isoformat(),
        "turno": "nocturna",
        "numeros": list(numbers),
        "estado": "cotejado",
        "fuentes": matching_sources,
        "nota": "Los 20 premios coinciden entre dos fuentes externas. No sustituye el extracto oficial."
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
