/* quitting a live run: are the coins, kills, best score and run count kept? */
function saved(){ try { return JSON.parse(localStorage.getItem('nightshift.save') || '{}'); } catch(e){ return {}; } }
F.doButton('play'); F.startGame(1);
for (var i = 0; i < 30; i++) window.NIGHT_UPDATE(1/60);
G.coins = 40; G.gems = 3; G.kills = 7; G.score = 900; G.wave = 3;
out.beforeQuit = saved();
F.doButton('pause');
F.doButton('quit');
out.afterQuit = saved();
out.stateAfterQuit = G.state;

/* now die in a fresh run and tap MENU on the death card: must not bank twice */
F.doButton('play'); F.startGame(1);
for (var j = 0; j < 10; j++) window.NIGHT_UPDATE(1/60);
G.coins = 20; G.kills = 4; G.score = 300;
G.hitStop = 0; G.player.hp = 5; G.player.invuln = 0;
F.spawnZombie('runner');
var z = G.zombies[0]; z.x = G.player.x; z.y = G.player.y;
for (var k = 0; k < 60; k++){ G.hitStop = 0; window.NIGHT_UPDATE(1/60); }
out.stateAtDeath = G.state;
out.afterDeath = saved();
F.doButton('quit');
out.afterMenuOnDeath = saved();
