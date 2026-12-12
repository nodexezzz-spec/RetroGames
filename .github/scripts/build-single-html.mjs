import { readFile, writeFile } from "node:fs/promises";

const source = await readFile("index.html", "utf8");
const controller = await readFile("controller.js", "utf8");

const include = '<script src="./controller.js"></script>';
if (!source.includes(include)) {
  throw new Error('No se encontró la referencia exacta a controller.js en index.html.');
}

const standalone = source.replace(
  include,
  '<script>\n' + controller.replace(/<\/script/gi, '<\\/script') + '\n</script>'
);

if (standalone.includes('src="./controller.js"')) {
  throw new Error("La compilación dejó una dependencia externa de controller.js.");
}

await writeFile("retrogames-standalone.html", standalone, "utf8");
console.log("HTML independiente generado correctamente.");
