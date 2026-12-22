// Run after a deployment:  node tools/indexnow.js
// Sends every URL in the live sitemap to IndexNow (Bing and others). Google does not use IndexNow.
const HOST = 'classconnect.madebygrads.me';
const KEY = 'dbf3202a10f591d2a05167a6a243cfa7';

(async () => {
  const xml = await (await fetch(`https://${HOST}/sitemap.xml`)).text();
  const urlList = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1]);
  const res = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList })
  });
  console.log(`Sent ${urlList.length} URLs: HTTP ${res.status}`);
})();
