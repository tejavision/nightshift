/* does a real tap near the pause chip hit it? uses the actual pointerdown path */
var cv = document.querySelector('canvas');
var CW = cv.width, CH = cv.height;
function tap(px, py){
  var r = cv.getBoundingClientRect();
  cv.dispatchEvent(new PointerEvent('pointerdown', {
    clientX: r.left + px, clientY: r.top + py, pointerType: 'touch',
    pointerId: 7, bubbles: true, cancelable: true }));
}
out.canvas = [CW, CH];
F.doButton('play');
for (var i = 0; i < 10; i++) window.NIGHT_UPDATE(1/60);
out.stateBefore = G.state;
var pb = F.uiButtons().filter(function(b){ return b.id === 'pause'; })[0];
out.chip = pb ? {x:Math.round(pb.x), y:Math.round(pb.y), w:Math.round(pb.w), h:Math.round(pb.h)} : null;
tap(CW - 6, 38);
out.stateAfterCornerTap = G.state;
if (G.state === 'pause'){ F.doButton('resume'); }
var cx = pb.x + pb.w/2, cy = pb.y + pb.h/2;
tap(cx, cy);
out.stateAfterChipTap = G.state;

if (G.state === 'pause'){ F.doButton('resume'); }
tap(CW*0.5, CH*0.5);
out.stateAfterFarTap = G.state;
