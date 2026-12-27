// Cifra el contenido del área de administración (AES-GCM, clave PBKDF2-SHA256).
// Uso: node cifra.mjs <entrada.html> <salida.json> <clave>
import { readFileSync, writeFileSync } from 'node:fs';
import { webcrypto as c } from 'node:crypto';

const [, , ent, sal, clave] = process.argv;
const texto = new TextEncoder().encode(readFileSync(ent, 'utf8'));
const salt = c.getRandomValues(new Uint8Array(16));
const iv = c.getRandomValues(new Uint8Array(12));
const ITER = 250000;
const base = await c.subtle.importKey('raw', new TextEncoder().encode(clave), 'PBKDF2', false, ['deriveKey']);
const key = await c.subtle.deriveKey({ name: 'PBKDF2', salt, iterations: ITER, hash: 'SHA-256' }, base,
  { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
const ct = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, key, texto));
const b64 = (u) => Buffer.from(u).toString('base64');
writeFileSync(sal, JSON.stringify({ it: ITER, s: b64(salt), iv: b64(iv), ct: b64(ct) }));
