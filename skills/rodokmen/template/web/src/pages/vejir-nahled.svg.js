// Vějíř na úvod jako obrázek, který se načte, až když na něj dojde řada: se jmény, oříznutý na to, co je vyplněné.
import fan from '../generated/fan.svg?raw';
import { nahledVejire } from '../lib/vejir-nahled.js';
export const GET = () => new Response(nahledVejire(fan), { headers: { 'Content-Type': 'image/svg+xml' } });
