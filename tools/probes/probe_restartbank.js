/* pause -> RESTART LEVEL: do the coins he already earned survive? */
function saved(){ try { return JSON.parse(localStorage.getItem('nightshift.save') || '{}'); } catch(e){ return {}; } }
F.doButton('play'); F.startGame(1);
for (var i = 0; i < 20; i++) window.NIGHT_UPDATE(1/60);
G.coins = 40; G.gems = 2; G.kills = 9; G.score = 700; G.wave = 5;
out.beforeRestart = { save: saved(), runCoins: G.coins, runScore: G.score };
F.doButton('pause');
F.doButton('restart');
out.afterRestart = { save: saved(), runCoins: G.coins, runScore: G.score, wave: G.wave };

G.coins = 0; G.kills = 0; G.score = 0;
F.doButton('play'); F.startGame(1);
for (var j = 0; j < 10; j++) window.NIGHT_UPDATE(1/60);
G.coins = 20; G.kills = 4; G.score = 300;
G.hitStop = 0; G.player.hp = 5; G.player.invuln = 0;
F.spawnZombie('runner');
var z = G.zombies[0]; z.x = G.player.x; z.y = G.player.y;
for (var k = 0; k < 60; k++){ G.hitStop = 0; window.NIGHT_UPDATE(1/60); }
out.afterDeath = saved();
F.doButton('restart');
out.afterDeathRestart = saved();
