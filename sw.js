// Minimal service worker so phones can install Anon Adda from "Add to Home Screen".
// It does not cache anything, so updates show immediately.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
