// Lets workout.html show a "time is up" notification while Gemini is in front.
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:'window'}).then(cs=>{for(const c of cs)if(c.url.includes('workout.html'))return c.focus();return self.clients.openWindow('workout.html')}))});
