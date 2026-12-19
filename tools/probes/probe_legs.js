/* does a shot that lands on the legs count? player aims at the feet of a zombie
   standing on open ground 80px away, then at its head */
F.doButton('play');
G.spawnQueue = []; G.zombies = []; G.bullets = []; G.hitStop = 0;
F.spawnZombie('runner');
var z = G.zombies[0];
z.hp = 1e6; z.maxHp = 1e6;
var hp0 = z.hp, cx = 300;
G.player.hp = 1e9; G.player.maxHp = 1e9;
for (var f = 0; f < 60; f++){
  z.x = cx; z.y = G.groundY; z.vy = 0; z.onGround = true;
  G.player.x = cx - 80; G.player.y = G.groundY; G.player.vy = 0;
  G.in.mouse.x = cx; G.in.mouse.y = G.groundY - 4; G.in.mouse.used = true; G.in.mouse.down = true;
  G.hitStop = 0;
  window.NIGHT_UPDATE(1/60);
}
out.legsHits = hp0 - z.hp;
var hp1 = z.hp;
for (var f2 = 0; f2 < 60; f2++){
  z.x = cx; z.y = G.groundY; z.vy = 0; z.onGround = true;
  G.player.x = cx - 80; G.player.y = G.groundY; G.player.vy = 0;
  G.in.mouse.x = cx; G.in.mouse.y = G.groundY - z.h + 6; G.in.mouse.used = true; G.in.mouse.down = true;
  G.hitStop = 0;
  window.NIGHT_UPDATE(1/60);
}
out.headHits = hp1 - z.hp;
out.spriteH = Math.round(z.h); out.spriteW = Math.round(z.w);
