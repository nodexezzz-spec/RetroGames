#!/usr/bin/env python3
"""Inspecciona todos los HTML de NEBULACDN y separa ports, emuladores y lanzadores."""
import json, re, html
from pathlib import Path
from collections import Counter

ROOT = Path("../source")
OUT = Path("CLASIFICACION-NEBULA.md")
BASE = "https://github.com/GoatTech-42/NEBULACDN/blob/main/"
CDN = "https://cdn.jsdelivr.net/gh/GoatTech-42/NEBULACDN@main/"
EXTERNAL_README = Path("../ports-catalog/README.md")

def normalize_title(value):
    value = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"\s*\(\d+\)$", "", value)
    return re.sub(r"[^a-z0-9]+", "", value.lower())

def load_external_port_names():
    if not EXTERNAL_README.is_file():
        return set()
    names = set()
    for line in EXTERNAL_README.read_text(encoding="utf-8", errors="ignore").splitlines():
        match = re.match(r"\|\s*\d+\s*\|\s*(.*?)\s*\|", line)
        if match:
            names.add(normalize_title(match.group(1)))
    return names

PATTERNS = {
 "EmulatorJS": r"\bEJS_(?:core|player|_gameUrl|biosUrl)|EmulatorJS|emulatorjs",
 "RetroArch / libretro": r"libretro|retroarch|retroarch\.js",
 "DOSBox / js-dos": r"dosbox|js-dos|jsdos",
 "Ruffle (Flash)": r"ruffle(?:\.js)?|ruffle\.wasm",
 "v86 (PC x86)": r"v86\.wasm|v86\.js|\bV86\(",
 "ScummVM": r"scummvm",
 "MAME": r"\bmame(?:\.js|\.wasm)?\b",
 "Otros cores de emulación": r"\b(?:gambatte|mgba|nestopia|snes9x|desmume|melonds|ppsspp|duckstation|pcsx|parallel_n64|fbneo|mednafen)\b",
 "Emuladores de NES": r"jsnes|nesbox|js7800",
 "Emuladores de Game Boy": r"jsboy|jsgb|vba[-_ ]?m|visualboyadvance",
 "Emuladores de 3DS": r"\bcitra\b|\bazahar\b",
 "Emuladores de N64": r"mupen64|n64wasm|parallel-n64",
 "Emuladores de Sega": r"genesis plus gx|picodrive|jgenesis",
 "Emuladores de PlayStation": r"duckstation|pcsx2?|beetle[-_ ]?psx",
 "Emuladores arcade": r"finalburn|fbneo|mame|mamejs",
 "Emuladores de Java": r"cheerpj|microemulator|j2me",
 "Emuladores adicionales": r"emulatorjs|retroarch|libretro|ppsspp|dolphin-emu|xemu|xenia|rpcs3",
}
PORTS = {
 "Unity WebGL": r"createUnityInstance|UnityLoader|unityframework|UnityWebRequest|\.data\.unityweb|\.wasm\.unityweb",
 "Godot Web": r"Engine\.load\(|godot\.js|godot\.wasm|\.pck",
 "Emscripten / WASM": r"emscripten|wasmBinary|locateFile\s*[:=]|Module\s*=\s*\{|instantiateStreaming",
 "PICO-8": r"pico-8|pico8|pico8_gpio|p8c",
 "RSDK / Sonic runtime": r"RSDK|Retro\s*Engine|rsdk",
 "PlayCanvas / WebGL": r"playcanvas|BABYLON\.Engine|THREE\.WebGLRenderer",
 "Motores JS": r"Phaser\.(?:Game|AUTO)|PIXI\.Application|Crafty\(|melonJS|createjs",
 "Construct / GameMaker": r"c3\.runtime|cr\.createRuntime|g_GameMaker|GameMaker",
}
LAUNCHER = r"ultimate game stash|\bUGS\b|game-stash|cdn-streamed|games\.json.{0,200}(?:fetch|\.then)|(?:fetch|XMLHttpRequest).{0,180}(?:game\.html|index\.html)|<iframe[^>]+src=['\"]https?://"

def find_patterns(text, patterns):
    return [name for name, pat in patterns.items() if re.search(pat, text, re.I | re.S)]

def clean(v):
    return html.unescape(str(v or "")).replace("|", "\\|").replace("\n", " ").strip()

def main():
    data = json.loads((ROOT / "games.json").read_text(encoding="utf-8"))
    games = data.get("games", [])
    external_ports = load_external_port_names()
    groups = {"Ports y builds web": [], "Emuladores": [], "Lanzadores": []}
    missing = 0
    for g in games:
        rel = g.get("file") or ("games/" + g.get("filename", ""))
        path = ROOT / rel
        name = clean(g.get("name") or g.get("slug") or path.stem)
        tags = [str(x).lower() for x in g.get("tags", [])]
        inspected = path.is_file()
        source = path.read_text(encoding="utf-8", errors="ignore") if inspected else ""
        if not inspected:
            missing += 1
        emu = find_patterns(source, PATTERNS)
        port = find_patterns(source, PORTS)
        is_launcher = bool(re.search(LAUNCHER, source, re.I | re.S)) or ("cdn-streamed" in tags or "ugs" in tags)
        external_match = normalize_title(name) in external_ports
        link = BASE + rel
        if emu:
            group, engine = "Emuladores", ", ".join(emu)
            evidence = "Firma técnica de emulación detectada en el HTML"
            confidence = "Alta" if any(x in emu for x in ["EmulatorJS", "RetroArch / libretro", "DOSBox / js-dos", "Ruffle (Flash)", "v86 (PC x86)"]) else "Media"
        elif is_launcher:
            group = "Lanzadores"
            engine = "UGS/CDN/HTML remoto" if ("cdn-streamed" in tags or "ugs" in tags) else "Carga/iframe remoto"
            evidence = "Etiqueta de catálogo o patrón de carga externa; no prueba un port nativo"
            if external_match:
                evidence += "; título también listado en catálogo externo de ports web"
            confidence = "Media" if inspected else "Baja"
        elif port:
            group, engine = "Ports y builds web", ", ".join(port)
            evidence, confidence = "Runtime/motor web detectado en el HTML", "Alta"
        elif external_match:
            group, engine = "Ports y builds web", "Port web listado externamente"
            evidence = "Coincidencia exacta de título con el catálogo externo de ports web"
            confidence = "Media"
        else:
            group, engine = "Ports y builds web", "HTML5 autónomo / runtime no identificado"
            evidence = "No se detectó una firma conocida de emulador ni launcher"
            confidence = "Baja"
        groups[group].append((name, rel, engine, confidence, evidence, link))

    lines = [
      "# Clasificación técnica de NEBULA CDN", "",
      f"Entradas del catálogo: {len(games)} · HTML encontrados en checkout: {len(games)-missing} · HTML no encontrados: {missing}", "",
      "Generado automáticamente leyendo el contenido de cada HTML, no solo el nombre del juego. Se priorizan las firmas de emuladores; después los runtimes/ports; finalmente los lanzadores. Un HTML sin firma reconocida queda en Ports y builds web como HTML5 autónomo/no identificado con confianza baja: eso NO demuestra que sea un port de un juego comercial.", "",
      "## Resumen", "", "| Grupo | Entradas |", "|---|---:|",
    ]
    for group, rows in groups.items():
        lines.append(f"| {group} | {len(rows)} |")
    specs = [
      ("Ports y builds web", "1. Ports y builds web", "Incluye runtimes web detectados y HTML5 autónomos sin emulador/launcher reconocido. La tecnología indica si hay evidencia de un motor concreto."),
      ("Emuladores", "2. Emuladores", "Se detecta un runtime/core de emulación en el HTML. No es un port nativo aunque el juego se abra en el navegador."),
      ("Lanzadores", "3. Lanzadores", "El HTML funciona como envoltorio: redirige, incrusta o carga el juego/recursos desde otro origen/CDN. El juego real puede ser un port, build web o emulador."),
    ]
    for key, heading, intro in specs:
        lines += ["", "## " + heading, "", intro, "", "| Juego | Archivo original | Tecnología/firma | Confianza | Evidencia |", "|---|---|---|---|---|"]
        for name, rel, engine, conf, evidence, link in sorted(groups[key], key=lambda x:x[0].lower()):
            lines.append(f"| [{name}]({link}) | {rel} | {engine} | {conf} | {evidence} |")
    lines += ["", "## Límites y criterios", "",
      "- La clasificación se basa en firmas encontradas en el HTML y en las etiquetas cdn-streamed/ugs del catálogo; no se ejecutan los juegos ni se inspecciona el código remoto descargado en tiempo de ejecución.",
      "- Los lanzadores pueden ocultar un emulador o un port en el repositorio externo. Si el HTML solo apunta a ese recurso, se mantiene como lanzador hasta analizar también el destino.",
      "- Los HTML5 autónomos sin firmas conocidas no se etiquetan como port confirmado.",
      "- Se contrastan los nombres con [Ultimate Catalog of Web Game Ports](https://github.com/matapandax/ultimate-catalog-of-web-game-ports), un catálogo externo de ports web; una coincidencia por nombre aporta evidencia secundaria, no prueba por sí sola el contenido del HTML.",
      "- Referencia adicional: [Awesome Browser Game Ports](https://github.com/bitburner/Awesome-Browser-Game-Ports).",
      "", f"CDN de ejecución: {CDN}", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("Clasificación creada:", {k: len(v) for k, v in groups.items()}, "Total:", len(games))

if __name__ == "__main__":
    main()
