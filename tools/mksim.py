import io, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'nightshift.html'
game = io.open(src, encoding='utf-8').read()

harness = """
<script>
(function(){
  var ERR = [];
  window.onerror = function(m, s, l, c){ ERR.push(String(m) + ' @' + l + ':' + c); };
  var oldErr = console.error;
  console.error = function(){ ERR.push(Array.prototype.slice.call(arguments).join(' ')); oldErr.apply(console, arguments); };
  var MODE = new URLSearchParams(location.search).get('mode') || 'play';
  var G = window.NIGHT, F = window.NIGHT_FNS, dt = 1/60, out = { mode: MODE, errors: ERR };
  function step(n){ for (var i=0;i<n;i++) window.NIGHT_UPDATE(dt); }
  function aimAt(z){
    var p = G.player;
    if (!z) return;
    G.in.mouse.x = z.x; G.in.mouse.y = z.y - 20*1.55;
    G.in.mouse.used = true; G.in.mouse.down = true;
  }
  try {
    if (MODE === 'play'){
      F.doButton('play');
      out.audio = typeof AudioContext !== 'undefined' || typeof webkitAudioContext !== 'undefined';
      var maxW = 1, deaths = 0;
      for (var i=0;i<14000;i++){
        var p = G.player;
        if (!p) break;
        if (G.state === 'over'){ deaths++; F.doButton('restart'); }
        if (G.state === 'win'){ out.won = true; break; }
        var zs = G.zombies, best = null, bd = 1e9;
        for (var j=0;j<zs.length;j++){ if (zs[j].dying) continue; var d = Math.abs(zs[j].x-p.x)+Math.abs(zs[j].y-p.y); if (d<bd){bd=d;best=zs[j];} }
        aimAt(best);
        G.in.keys.up = p.hp < 55; G.in.keys.left = false; G.in.keys.right = false;
        if (best && Math.abs(best.x-p.x) < 70){ if (best.x > p.x) G.in.keys.left = true; else G.in.keys.right = true; }
        window.NIGHT_UPDATE(dt);
        if (!isFinite(p.x) || !isFinite(p.y)){ out.nan = true; break; }
        if (G.wave > maxW) maxW = G.wave;
      }
      out.maxWave = maxW; out.deaths = deaths; out.kills = G.kills;
      out.coins = G.coins; out.gems = G.gems; out.state = G.state;
      out.save = localStorage.getItem('nightshift.save');
    }

    else if (MODE === 'win'){
      F.doButton('play');
      G.wave = F.LEVEL_MAX;
      F.buildWave(F.LEVEL_MAX);
      G.spawnQueue = []; G.zombies = []; G.waveBreakT = 0.01;
      step(20);
      out.state = G.state; out.won = G.won; out.bestLevel = JSON.parse(localStorage.getItem('nightshift.save')||'{}').bestLevel;
    }

    else if (MODE === 'newtypes'){
      F.doButton('play');
      G.spawnQueue = []; G.zombies = []; G.globs = [];
      F.spawnZombie('spitter'); F.spawnZombie('leaper');
      var sp = G.zombies[0], lp = G.zombies[1];
      sp.x = 100; sp.y = G.groundY; lp.x = 400; lp.y = G.groundY;
      G.player.x = 270; G.player.y = G.groundY;
      var spitFrames = 0, pounceFrames = 0, globsMax = 0, ringsMax = 0;
      for (var k=0;k<900;k++){
        window.NIGHT_UPDATE(dt);
        if (G.globs.length) spitFrames++;
        if (G.globs.length > globsMax) globsMax = G.globs.length;
        if (lp.crouch > 0) pounceFrames++;
        if (G.rings.length > ringsMax) ringsMax = G.rings.length;
      }
      out.globsMax = globsMax; out.spitFrames = spitFrames; out.crouchFrames = pounceFrames;
      out.ringsMax = ringsMax; out.zombies = G.zombies.length;
      out.spitterAlive = G.zombies.some(function(z){return z.type==='spitter';});
      out.leaperAlive = G.zombies.some(function(z){return z.type==='leaper';});
    }

    else if (MODE === 'boss'){
      F.doButton('play');
      G.spawnQueue = []; G.zombies = []; G.bombs = [];
      F.spawnZombie('boss');
      var b = G.zombies[0];
      b.x = 380; b.y = G.groundY; G.player.x = 160; G.player.y = G.groundY;
      G.player.hp = 100000; G.player.maxHp = 100000;
      step(120);
      var sawWind = false, sawCharge = false;
      for (var m=0;m<1500;m++){
        window.NIGHT_UPDATE(dt);
        if (b.wind > 0) sawWind = true;
        if (b.charge > 0) sawCharge = true;
        if (b.hp > b.maxHp*0.5) b.hp = b.maxHp*0.45;   /* force phase two */
      }
      out.sawWind = sawWind; out.sawCharge = sawCharge; out.raged = b.raged;
      out.bombs = G.bombs.length; out.rings = G.rings.length;
      out.bossHp = Math.round(b.hp);
    }

    else if (MODE === 'persistA'){
      try { localStorage.clear(); } catch(e){}
      out.saveBefore = localStorage.getItem('nightshift.save');
      F.doButton('play');
      out.startWave = G.wave;
      out.tutAtStart = G.tut;
      out.hintsShownAtStart = !(window.SAVE && window.SAVE.tutorial);
      step(30);
      /* force two level clears without fighting */
      for (var cl=0; cl<2; cl++){
        G.spawnQueue = []; G.zombies = []; G.waveBreakT = 0.001;
        step(240);
      }
      out.waveAfter = G.wave;
      out.saveAfter = localStorage.getItem('nightshift.save');
      out.tutNow = G.tut;
      step(60);
      out.tutAfterLevel = G.tut;
    }

    else if (MODE === 'persistB'){
      out.saveOnLoad = localStorage.getItem('nightshift.save');
      out.progressOnLoad = (function(){ try { return JSON.parse(localStorage.getItem('nightshift.save')).progress; } catch(e){ return null; } })();
      out.buttonsOnTitle = F.uiButtons().map(function(b){ return b.id + ':' + b.label; });
    }

    else if (MODE === 'boss2'){
      F.doButton('play');
      G.spawnQueue = []; G.zombies = []; G.bombs = [];
      F.spawnZombie('boss');
      var b2 = G.zombies[0];
      b2.x = 400; b2.y = G.groundY; b2.raged = true; b2.volleyCd = 0;
      G.player.x = 140; G.player.y = G.groundY;
      G.player.hp = 100000; G.player.maxHp = 100000;
      var sawVolley = false, bombsMax = 0;
      for (var m2=0;m2<900;m2++){
        window.NIGHT_UPDATE(dt);
        if (b2.volley > 0) sawVolley = true;
        if (G.bombs.length > bombsMax) bombsMax = G.bombs.length;
      }
      out.sawVolley = sawVolley; out.bombsMax = bombsMax; out.raged = b2.raged;
      out.bossAlive = G.zombies.length > 0;
    }

    else if (MODE === 'death'){
      F.doButton('play');
      G.player.hp = 5;
      G.player.invuln = 0;
      G.player.x = 270;
      window.NIGHT_UPDATE(dt);
      G.player.hp = 0; G.player.invuln = 0;
      G.zombies = []; F.spawnZombie('runner');
      var z = G.zombies[0]; z.x = G.player.x; z.y = G.player.y;
      step(60);
      out.stateAfterHit = G.state;
      out.deathT = Math.round((G.player.deathT||0)*100)/100;
      step(90);
      out.deadT = Math.round(G.deadT*100)/100;
      F.doButton('restart');
      out.afterRestart = G.state;
      out.save = localStorage.getItem('nightshift.save');
    }

    else if (MODE === 'sound'){
      F.doButton('play');
      out.ac = !!window.NIGHT && true;
      var ACok = false;
      try { ACok = !!(window.AudioContext || window.webkitAudioContext); } catch(e){}
      out.audioApi = ACok;
      /* the real check: firing calls into the audio path without throwing */
      G.in.mouse.used = true; G.in.mouse.down = true; G.in.mouse.x = 400; G.in.mouse.y = 300;
      step(120);
      F.doButton('settings');
      F.doButton('sound');           /* off */
      out.soundOff = G.settings.sound;
      F.doButton('play');
      step(60);
      F.doButton('settings');
      F.doButton('sound');           /* on */
      out.soundOn = G.settings.sound;
      out.state = G.state;
    }

    else if (MODE === 'soak'){
      F.doButton('play');
      G.player.hp = 100000; G.player.maxHp = 100000;
      var counts = {};
      for (var q2=0;q2<26000;q2++){
        var pp = G.player, zz = G.zombies, bb = null, dd = 1e9;
        for (var jj=0;jj<zz.length;jj++){ if (zz[jj].dying) continue; var dv = Math.abs(zz[jj].x-pp.x)+Math.abs(zz[jj].y-pp.y); if (dv<dd){dd=dv;bb=zz[jj];} }
        if (bb){ G.in.mouse.x = bb.x; G.in.mouse.y = bb.y - 31; G.in.mouse.used = true; G.in.mouse.down = true; }
        G.in.keys.up = pp.hp < 55;
        G.in.keys.left = false; G.in.keys.right = false;
        if (bb && Math.abs(bb.x-pp.x) < 70){ if (bb.x > pp.x) G.in.keys.left = true; else G.in.keys.right = true; }
        window.NIGHT_UPDATE(dt);
        if (G.state === 'over'){ F.doButton('restart'); G.player.hp = 100000; G.player.maxHp = 100000; }
        if (G.state === 'win'){ out.won = true; break; }
      }
      counts.parts = G.parts.length; counts.rings = G.rings.length; counts.corpses = G.corpses.length;
      counts.pools = G.pools.length; counts.pickups = G.pickups.length; counts.globs = G.globs.length;
      counts.bombs = G.bombs.length; counts.shells = G.shells.length; counts.zombies = G.zombies.length;
      out.counts = counts; out.wave = G.wave; out.kills = G.kills; out.coins = G.coins; out.gems = G.gems;
      out.state = G.state;
    }

    else if (MODE === 'perf'){
      F.doButton('play');
      G.wave = 9; F.buildWave(9);
      G.player.hp = 100000; G.player.maxHp = 100000;
      step(400);
      var t0 = performance.now();
      for (var q3=0;q3<120;q3++){ window.NIGHT_UPDATE(dt); F.draw(); }
      out.msPerFrame = Math.round((performance.now()-t0)/120*100)/100;
      out.zombies = G.zombies.length;
      out.parts = G.parts.length;
    }

    else if (MODE === 'perf2'){
      F.doButton('play');
      G.wave = 9; F.buildWave(9);
      G.player.hp = 100000; G.player.maxHp = 100000;
      step(400);
      var names = ['drawSky','drawGround','drawAtmosphere','drawForeground','drawZombies','drawHUD','drawParts','drawRings','drawPlayer'];
      out.parts2 = {};
      var t00 = performance.now();
      for (var q4=0;q4<80;q4++){ window.NIGHT_UPDATE(dt); F.draw(); }
      out.full = Math.round((performance.now()-t00)/80*100)/100;
      for (var ni=0;ni<names.length;ni++){
        var fn = F[names[ni]];
        if (typeof fn !== 'function'){ out.parts2[names[ni]] = 'missing'; continue; }
        var tt = performance.now();
        for (var q5=0;q5<80;q5++){ fn(); }
        out.parts2[names[ni]] = Math.round((performance.now()-tt)/80*100)/100;
      }
      out.atl = F.ATLINFO ? F.ATLINFO() : null;
      var keep = G.zombies; G.zombies = [];
      var tz = performance.now(); for (var q7=0;q7<80;q7++){ F.drawZombies(); } out.emptyDrawZombies = Math.round((performance.now()-tz)/80*100)/100;
      G.zombies = keep;
      var tt2 = performance.now();
      for (var q6=0;q6<80;q6++){ window.NIGHT_UPDATE(dt); }
      out.update = Math.round((performance.now()-tt2)/80*100)/100;
    }

    else if (MODE === 'levels'){
      /* every level builds, spawns and runs for a while */
      var perLevel = [];
      for (var L=1; L<=F.LEVEL_MAX; L++){
        F.doButton('play');
        G.wave = L;
        G.spawnQueue = []; G.zombies = [];
        F.buildWave(L);
        G.player.hp = 100000; G.player.maxHp = 100000;
        var seen = {}, n = 0;
        for (var q=0;q<400;q++){
          window.NIGHT_UPDATE(dt);
          for (var zi=0; zi<G.zombies.length; zi++){
            var t = G.zombies[zi].type;
            if (!seen[t]){ seen[t] = 1; n++; }
          }
        }
        perLevel.push({ level:L, arena:G.arena, types:Object.keys(seen).join('+'), zombies:G.zombies.length,
                        spawnLeft:G.spawnQueue.length, name: F.levelDef(L).name });
      }
      out.levels = perLevel;
    }
  } catch(e){ out.crash = String(e && e.stack || e); }

  var pre = document.createElement('pre');
  pre.id = 'res';
  pre.textContent = 'RESULT ' + JSON.stringify(out);
  document.body.appendChild(pre);
})();
</script>
"""
io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sim.html'), 'w', encoding='utf-8').write(game.replace('</body>', harness + '</body>'))
print('sim written')
