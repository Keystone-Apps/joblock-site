// getjoblock.com used to serve the JobLock app, which registered a service
// worker on this domain. That worker could keep showing old app screens here.
// This replacement removes itself and its caches, then reloads open pages so
// they get the marketing site. The app now lives at app.getjoblock.com.
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (event) {
  event.waitUntil((async function () {
    var keys = await caches.keys();
    await Promise.all(keys.map(function (k) { return caches.delete(k); }));
    await self.registration.unregister();
    var clients = await self.clients.matchAll({ type: 'window' });
    clients.forEach(function (c) { c.navigate(c.url); });
  })());
});
