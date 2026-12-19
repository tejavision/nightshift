/* the very first thing a new player might do: tap SETTINGS or PROFILE on the title screen */
out.freshState = G.state;
out.freshPlayer = G.player ? 'yes' : 'null';
try {
  F.doButton('settings');
  for (var i = 0; i < 3; i++) window.NIGHT_UPDATE(1/60);
  out.settingsFromFreshSurvived = true;
} catch(e){ out.settingsFromFreshSurvived = false; out.settingsError = String(e && e.message || e); }
try {
  F.doButton('back');
  F.doButton('profile');
  for (var j = 0; j < 3; j++) window.NIGHT_UPDATE(1/60);
  out.profileFromFreshSurvived = true;
} catch(e){ out.profileFromFreshSurvived = false; out.profileError = String(e && e.message || e); }
