import { znak } from '../lib/znak.js';
export const GET = () => new Response(znak('#3b2e22'), { headers: { 'Content-Type': 'image/svg+xml' } });
