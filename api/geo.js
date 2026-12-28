// Country check for the cookie notice (same list as ichingyui.com/src/cookie.js).
// Visitors from the EEA, the UK, Switzerland and their territories get the notice;
// an unknown country (XX) or Tor (T1) gets it too, to be safe.
export const config = { runtime: 'edge' };

const LAND = new Set('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO GB CH AX GF GP MQ RE YT MF GI JE GG IM'.split(' '));

export default function handler(request) {
  const c = request.headers.get('x-vercel-ip-country') || 'XX';
  return new Response(JSON.stringify({ eu: LAND.has(c) || c === 'XX' || c === 'T1' }), {
    headers: { 'content-type': 'application/json', 'cache-control': 'private, no-store' },
  });
}
