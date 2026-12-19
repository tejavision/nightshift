/* the wrapper's back button path */
out.hasHook = typeof window.__nsBack === 'function';
F.doButton('play'); F.startGame(2);
for (var i = 0; i < 10; i++) window.NIGHT_UPDATE(1/60);
G.coins = 12; G.kills = 2;
out.fromPlay = { ret: window.__nsBack(), state: G.state };
out.fromPause = { ret: window.__nsBack(), state: G.state };
out.savedCoins = (function(){ try { return JSON.parse(localStorage.getItem('nightshift.save')||'{}').coins; } catch(e){ return null; } })();
out.fromTitle = { ret: window.__nsBack(), state: G.state };
