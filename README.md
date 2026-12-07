# NEBULA CDN — clasificación de juegos

<details>
<summary><strong>Clasificación individual de todo el catálogo (3.074 juegos)</strong></summary>

La tabla completa con cada juego, su archivo original, categoría, clasificación técnica, nivel de confianza y motivo está en:

**[Abrir las tres tablas técnicas: ports, emuladores y lanzadores](./CLASIFICACION-NEBULA.md)** (generadas leyendo los HTML)  
**[Ver el inventario anterior de los 3.074 juegos](./NEBULA-CLASIFICACION-COMPLETA.md)**

Repositorio original: [GoatTech-42/NEBULACDN](https://github.com/GoatTech-42/NEBULACDN) · [Carpeta games](https://github.com/GoatTech-42/NEBULACDN/tree/main/games) · [Catálogo games.json](https://github.com/GoatTech-42/NEBULACDN/blob/main/games.json)

**Nota de rigor:** todas las 3.074 entradas tienen una fila individual. La nueva revisión usa un escáner de firmas sobre el contenido de los HTML y separa tres grupos: ports/builds web, emuladores y lanzadores. El escáner también deja indicado cuándo solo hay una señal débil o falta confirmar el destino remoto.

</details>

# NEBULA CDN — clasificación de juegos

Este documento clasifica los juegos del directorio **[`GoatTech-42/NEBULACDN`](https://github.com/GoatTech-42/NEBULACDN/tree/main/games)** para distinguir los ports que ejecutan una versión web del juego de los archivos que simplemente cargan un emulador.

- **Repositorio original:** https://github.com/GoatTech-42/NEBULACDN
- **Carpeta con los juegos:** https://github.com/GoatTech-42/NEBULACDN/tree/main/games
- **Catálogo JSON:** https://github.com/GoatTech-42/NEBULACDN/blob/main/games.json
- **CDN jsDelivr:** `https://cdn.jsdelivr.net/gh/GoatTech-42/NEBULACDN@main/`

> **Alcance de esta revisión:** las filas de las tablas siguientes corresponden a HTML inspeccionados individualmente. No se debe interpretar esta lista como una auditoría completa de todos los archivos del catálogo. Los archivos pendientes de inspección no se clasifican por su nombre, porque eso podría dar resultados falsos.

## Cómo se clasifican

| Tipo | Qué significa |
|---|---|
| **Port web** | El juego se ejecuta mediante una versión adaptada/compilada para navegador, por ejemplo Unity WebGL, JavaScript o un motor portado. |
| **Emulador** | El HTML carga un emulador (por ejemplo EmulatorJS) y ejecuta una ROM o imagen de disco de una consola. No es un port nativo del juego. |
| **PICO-8** | El HTML utiliza el runtime/exportación de PICO-8. Se registra por separado para no confundirlo con un port web convencional. |

## 1. Juegos que usan emulador

| Juego | Archivo | Sistema / core detectado | Clasificación | Evidencia |
|---|---|---|---|---|
| Super Mario 64 | [supermario64.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/supermario64.html) | Nintendo 64 — `parallel_n64` | **EmulatorJS** | Configura `EJS_core = "parallel_n64"` y carga una ROM N64. |
| Mario Party Advance | [mario-party-advance.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/mario-party-advance.html) | Game Boy Advance — `gba` | **EmulatorJS** | Configura el core `gba` y carga un archivo GBA. |
| Animal Crossing: Wild World | [animalcrossingwildworld.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/animalcrossingwildworld.html) | Nintendo DS — `nds` | **EmulatorJS** | Configura el core `nds` y carga un archivo NDS dividido en partes. |
| Pokémon Emerald | [pokemonemerald.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/pokemonemerald.html) | Game Boy Advance — `gba` | **EmulatorJS** | Configura el core `gba` y carga un archivo GBA. |
| Tekken 3 | [tekken3ps1.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/tekken3ps1.html) | PlayStation — `psx` | **EmulatorJS** | Configura el core `psx` y carga una imagen de disco dividida en partes. |
| Doom | [doom.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/doom.html) | Atari Jaguar — `jaguar` | **EmulatorJS** | El HTML configura el core `jaguar` y carga el paquete del juego. |
| Contra | [contra.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/contra.html) | NES — `nes` | **EmulatorJS** | Configura el core `nes`. |
| Portal 64 | [portal.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/portal.html) | Nintendo 64 — `n64` | **EmulatorJS** | Aunque el HTML contiene un comentario que habla de una recreación, el código ejecutable configura EmulatorJS y carga `Portal 64 v0.90.z64`. Por eso se clasifica como emulación, no como port web nativo. |

## 2. Ports y versiones ejecutadas en navegador

| Juego | Archivo | Tecnología detectada | Clasificación | Observaciones |
|---|---|---|---|---|
| ULTRAKILL | [ultrakill.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/ultrakill.html) | Unity WebGL / WASM | **Port web** | Carga el loader de Unity y los recursos de compilación `.data.unityweb` y `.wasm.unityweb`, servidos por partes. |
| 3D Flight Simulator | [3d-flight-simulator.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/3d-flight-simulator.html) | Unity WebGL | **Port web / build Unity** | Utiliza la plantilla de ejecución WebGL de Unity. |
| Angry Birds | [angrybirds.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/angrybirds.html) | Unity Web Player / UnityLoader | **Build web** | El HTML carga los recursos de una build Unity (`birds.js` y `birds.json`). |
| Among Us | [amongus.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/amongus.html) | JavaScript | **Versión web** | Carga código cliente web (`offlineclient.js` y `main.js`). La inspección del HTML no basta para certificar que sea una conversión oficial del juego original. |
| Sonic Mania | [sonicmania.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/sonicmania.html) | RSDK / JavaScript | **Port basado en RSDK** | Usa recursos `.rsdk` y un runtime web; no configura EmulatorJS. |

## 3. Runtime PICO-8

| Juego | Archivo | Tecnología | Clasificación | Observaciones |
|---|---|---|---|---|
| Celeste (exportación PICO-8) | [celeste.html](https://github.com/GoatTech-42/NEBULACDN/blob/main/games/celeste.html) | PICO-8 HTML export | **PICO-8** | Utiliza el runtime exportado de PICO-8. Se mantiene separado de los ports Unity/WASM y de los juegos cargados con EmulatorJS. |

## Resumen de los archivos inspeccionados

| Clasificación | Cantidad |
|---|---:|
| EmulatorJS | 8 |
| Port web / build web | 5 |
| Runtime PICO-8 | 1 |
| **Total inspeccionado** | **14** |

## Importante para RetroPorts

Si quieres integrar un juego en RetroPorts como **port real**, prioriza los de las secciones 2 y 3, pero comprueba también que sus recursos externos sigan disponibles y que el proyecto permita su distribución. Los juegos de la sección 1 necesitan el emulador correspondiente y una ROM/imagen de juego; no deben anunciarse como ports nativos.

Esta clasificación describe la tecnología encontrada en el HTML, no garantiza que todos los juegos funcionen actualmente ni que sus recursos CDN estén disponibles. Comprueba también las licencias y permisos de cada proyecto antes de redistribuir archivos o recursos.

---

Catálogo original: [GoatTech-42/NEBULACDN](https://github.com/GoatTech-42/NEBULACDN) · Proyecto: [nodexezzz-spec/RetroPorts](https://github.com/nodexezzz-spec/RetroPorts)
