/* held keys that never get a keyup: does pause or blur clear them? */
F.doButton('play'); F.startGame(1);
for (var i = 0; i < 20; i++) window.NIGHT_UPDATE(1/60);
G.in.keys.up = true; G.in.keys.right = true;
out.beforePause = { up:G.in.keys.up, right:G.in.keys.right };
F.doButton('pause');
out.afterPause = { up:G.in.keys.up, right:G.in.keys.right, state:G.state };
F.doButton('resume');
var fuel0 = G.player.fuel;
for (var j = 0; j < 30; j++){ G.hitStop = 0; window.NIGHT_UPDATE(1/60); }
out.afterResumeThrust = G.player.thrust;
out.fuelDrop = Math.round(fuel0 - G.player.fuel);
out.vy = Math.round(G.player.vy);
window.dispatchEvent(new Event('blur'));
out.afterBlur = { up:G.in.keys.up, right:G.in.keys.right };
