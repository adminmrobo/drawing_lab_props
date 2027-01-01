(function(){
var L10=window.L10N||{};function tr(k,o){var v=L10[k]||k;for(var q in o||{})v=v.split('{'+q+'}').join(o[q]);return v}
var $=function(i){return document.getElementById(i)},sv=$('sv'),kind='round',moved={},D=Math.PI/180;
var ids=['yaw','pit','siz','px','lit'];
function val(){var o={};ids.forEach(function(i){o[i]=+$(i).value});return o}
function dir(a){return a===0?tr('정면'):tr(a>0?'오른쪽 {a}°':'왼쪽 {a}°',{a:Math.abs(a)})}
function draw(){
 var v=val(),y=v.yaw*D,p=v.pit*D,cx=v.px*6,cy=190,s=v.siz*6/14;
 // 좌표 단위 cm. 안경 전체 폭 14, 렌즈 폭 5.4
 function pt(x,yy,z){var X=x*Math.cos(y)-z*Math.sin(y),Z=x*Math.sin(y)+z*Math.cos(y),Y=yy*Math.cos(p)+Z*Math.sin(p);return[cx+X*s,cy-Y*s]}
 function path(a,close){return 'M'+a.map(function(q){return q[0].toFixed(1)+' '+q[1].toFixed(1)}).join(' L')+(close?' Z':'')}
 function lens(c,z,dx,dy){var a=[];for(var i=0;i<72;i++){var t=i*5*D,x,yy;if(kind==='round'){x=2.7*Math.cos(t);yy=2.7*Math.sin(t)}else{var n=5;x=2.9*Math.sign(Math.cos(t))*Math.pow(Math.abs(Math.cos(t)),2/n);yy=1.75*Math.sign(Math.sin(t))*Math.pow(Math.abs(Math.sin(t)),2/n)}a.push(pt(c+x+(dx||0),yy+(dy||0),z))}return path(a,true)}
 var col=kind==='round'?'#2b3540':'#0f6e78',w=Math.max(3,s*.22),c=3.6;
 // 반사: 안경 면의 법선에서 카메라는 +yaw, 거울 방향의 빛은 -yaw
 var off=Math.abs(v.lit+v.yaw),gl=Math.max(0,1-off/20)*(Math.abs(v.pit)<=20?1:.3);
 var sh=2*Math.tan(-v.lit*D),shc=Math.max(-4,Math.min(4,sh)),h='';
 h+='<rect width="600" height="400" fill="#fff"/>';
 function tmp(k){var e=k*(c+(kind==='round'?2.7:2.9));return '<path d="'+path([pt(e,.5,0),pt(e+k*.3,.4,-9)])+'" fill="none" stroke="'+col+'" stroke-width="'+w*.8+'"/>'}
 h+=tmp(v.yaw>=0?-1:1);var hd=pt(0,-1.5,-3.5);var fc='<ellipse cx="'+hd[0]+'" cy="'+hd[1]+'" rx="'+s*7.3+'" ry="'+s*8.6+'" fill="#fbe3cf"/>';h+='<defs><clipPath id="fc">'+fc+'</clipPath></defs>'+fc;
 h+='<g clip-path="url(#fc)" fill="none" stroke="#9a6b4c" stroke-opacity=".45" stroke-width="'+w+'"><path d="'+lens(-c,-2,shc,-.5)+'"/><path d="'+lens(c,-2,shc,-.5)+'"/></g>';
 [-c,c].forEach(function(e){var q=pt(e,0,-2),rx=s*.95*Math.max(.25,Math.cos(y));h+='<ellipse cx="'+q[0]+'" cy="'+q[1]+'" rx="'+rx+'" ry="'+s*1.05+'" fill="#fff" stroke="#16212b" stroke-width="2"/><ellipse cx="'+q[0]+'" cy="'+q[1]+'" rx="'+rx*.55+'" ry="'+s*.6+'" fill="#2f7d62"/>'});
 [-c,c].forEach(function(e){h+='<path d="'+lens(e,0)+'" fill="#fff" fill-opacity="'+(.08+.9*gl).toFixed(2)+'" stroke="'+col+'" stroke-width="'+w+'"/>'});
 var b=c-(kind==='round'?2.7:2.9);h+='<path d="'+path([pt(-b,.6,0),pt(0,1,0.1),pt(b,.6,0)])+'" fill="none" stroke="'+col+'" stroke-width="'+w+'"/>';
 h+=tmp(v.yaw>=0?1:-1);if(Math.abs(v.yaw)<10)h+=tmp(v.yaw>=0?-1:1);
 h+='<path d="M200 0V400M400 0V400M0 133.3H600M0 266.7H600" stroke="#0b8f8a" stroke-width="1.5" stroke-dasharray="6 6" fill="none"/>';
 var lx=300+250*Math.sin(v.lit*D),ly=52-26*Math.cos(v.lit*D)+Math.abs(v.lit)*.5;h+='<circle cx="'+lx+'" cy="'+ly+'" r="14" fill="#ffd54a" stroke="#d99a00" stroke-width="3"/>';
 sv.innerHTML=h;
 var W=Math.cos(y)*100;
 $('v-yaw').textContent=dir(v.yaw);$('v-pit').textContent=v.pit===0?tr('눈높이'):tr(v.pit>0?'위에서 {a}°':'아래에서 {a}°',{a:Math.abs(v.pit)});$('v-siz').textContent=v.siz+'%';$('v-px').textContent=v.px+'%';$('v-lit').textContent=dir(v.lit);
 $('ro').innerHTML=tr('렌즈 폭 {w}% · 반사 {g}% · 테 그림자 {s} cm 밀림',{w:'<b>'+W.toFixed(0)+'</b>',g:'<b>'+(gl*100).toFixed(0)+'</b>',s:'<b>'+Math.abs(sh).toFixed(1)+'</b>'})+'<br>'+(gl>.5?tr('렌즈가 하얗게 반사되어 눈이 잘 안 보입니다. 빛을 옆으로 옮겨 보세요.'):Math.abs(v.yaw)>=60?tr('렌즈가 좁은 타원으로 보입니다. 안경다리까지 잘 보이는 각도입니다.'):tr('눈이 잘 보입니다. 이제 자리와 크기로 눈길을 모아 보세요.'));
 var t=Math.min(Math.abs(v.px-33.3),Math.abs(v.px-66.7));
 pass(0,moved.yaw&&kind==='round'&&Math.abs(v.yaw)===60);
 pass(1,moved.lit&&v.yaw===0&&gl<.2);
 pass(2,moved.siz&&moved.px&&v.siz<=40&&t<=1.5);
}
function pass(i,ok){var li=$('ml').children[i];if(ok&&!li.classList.contains('ok')){li.classList.add('ok');li.querySelector('span').textContent=tr('— 통과')}}
ids.forEach(function(i){$(i).addEventListener('input',function(){moved[i]=1;draw()})});
$('kind').querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){kind=b.dataset.v;$('kind').querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});draw()})});
draw();
})();
