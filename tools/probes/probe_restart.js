/* 0. save progress the normal way: clear level 5 so SAVE.progress becomes 6 */
F.doButton('play');
G.wave = 5; G.spawnQueue = []; G.zombies = []; G.waveBreakT = 0.001;
G.hitStop = 0; step(40);
out.waveAfterClear = G.wave;
out.savedProgress = JSON.parse(localStorage.getItem('nightshift.save')||'{}').progress;

/* 1. pause on level 7 -> RESTART replays level 7 */
G.wave = 7; F.buildWave(7); G.hitStop = 0; step(5);
F.doButton('pause');
out.statePause = G.state;
F.doButton('restart');
out.pauseRestartWave = G.wave;

/* 2. die on level 5 -> PLAY AGAIN resumes at the saved level, not level 1 */
G.wave = 5; F.buildWave(5); G.spawnQueue = []; G.zombies = [];
G.hitStop = 0; step(2);
G.player.hp = 5; G.player.invuln = 0;
F.spawnZombie('runner');
var z = G.zombies[0]; z.x = G.player.x; z.y = G.player.y;
step(60);
out.stateOver = G.state;
out.deadWave = G.wave;
F.doButton('restart');
out.overRestartWave = G.wave;
out.stateAfterRestart = G.state;
out.hpAfterRestart = G.player.hp;

/* 3. win screen -> PLAY AGAIN is a fresh run from level 1 */
F.doButton('play');
G.wave = F.LEVEL_MAX; F.buildWave(F.LEVEL_MAX);
G.spawnQueue = []; G.zombies = []; G.waveBreakT = 0.01; G.hitStop = 0; step(30);
out.winState = G.state;
F.doButton('restart');
out.winRestartWave = G.wave;

/* 4. title PLAY is still level 1 */
F.doButton('quit');
out.titleState = G.state;
F.doButton('play');
out.titlePlayWave = G.wave;
