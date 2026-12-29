'use strict';
const $=id=>document.getElementById(id);
let lang = new URLSearchParams(location.search).get('lang') || 'en';
if (!LANGS.includes(lang)) lang='en';
const t=k=>MESSAGES[k]?.[LANGS.indexOf(lang)] ?? k;
const primes=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n,53n];
const alphabet={'0':1,'=':2,S:3,'(':4,')':5,'+':6,'*':7,...Object.fromEntries(Array.from({length:10},(_,i)=>['x'+i,15+i]))};
const byCode=Object.fromEntries(Object.entries(alphabet).map(([k,v])=>[v,k]));
function tokenize(raw){let compact=raw.replace(/\s/g,'').replace(/×/g,'*');let tokens=compact.match(/x\d+|[0=S()+*]/g)||[];if(!tokens.length||tokens.length>16||tokens.join('')!==compact||tokens.some(x=>!Object.hasOwn(alphabet,x)))throw Error('invalidExpr');return tokens;}
function encode(tokens){return tokens.reduce((n,x,i)=>n*primes[i]**BigInt(alphabet[x]),1n);}
function decode(raw){if(!/^\d{1,800}$/.test(raw.trim())||BigInt(raw)<=0n)throw Error('invalidInt');let n=BigInt(raw),out=[];for(let p of primes){if(n===1n)break;let power=0;while(n%p===0n){n/=p;power++;if(power>24)throw Error('invalidCode');}if(!byCode[power])throw Error('invalidCode');out.push(byCode[power]);}if(n!==1n||!out.length)throw Error('invalidCode');return out;}
let encodedState=null, decodedState=null;
function drawEncoder(){let f=$('factorRows');f.replaceChildren();if(!encodedState)return; if(encodedState.error){$('encoded').textContent=t(encodedState.error);$('digitCount').textContent='';return;}
let {tokens,num}=encodedState;tokens.forEach((v,i)=>{let item=document.createElement('div');item.className='factor';let b=document.createElement('b');b.textContent=v;let a=document.createElement('small');a.textContent='a'+(i+1)+' = '+alphabet[v];let c=document.createElement('code');c.append(String(primes[i]));let sup=document.createElement('sup');sup.textContent=alphabet[v];c.append(sup,' = '+String(primes[i]**BigInt(alphabet[v])));item.append(b,a,c);f.append(item)});$('encoded').textContent=num.toString();$('digitCount').textContent=num.toString().length+' '+t('digits');}
function doEncode(){try{let tokens=tokenize($('expr').value);let num=encode(tokens);encodedState={tokens,num};$('decodeInput').value=String(num);decodedState=null;$('decoded').textContent='';}catch(e){encodedState={error:e.message};}drawEncoder();}
function drawDecoder(){if(!decodedState){$('decoded').textContent='';return;}$('decoded').textContent=decodedState.error?t(decodedState.error):t('decoded')+': '+decodedState.tokens.join(' ');}
function doDecode(){try{decodedState={tokens:decode($('decodeInput').value)}}catch(e){decodedState={error:e.message}}drawDecoder();}
for(const [token,code] of Object.entries(alphabet)){let b=document.createElement('button');b.type='button';b.className='token';b.append(token+' → ');let v=document.createElement('b');v.textContent=code;b.append(v);b.addEventListener('click',()=>{$('expr').value=($('expr').value.trim()+' '+token).trim();doEncode()});$('alphabet').append(b);}
document.querySelectorAll('[data-expr]').forEach(b=>b.onclick=()=>{$('expr').value=b.dataset.expr;doEncode()});
$('encode').onclick=doEncode;$('decode').onclick=doDecode;$('expr').onkeydown=e=>{if(e.key==='Enter')doEncode()};$('decodeInput').onkeydown=e=>{if(e.key==='Enter')doDecode()};
$('sub').onclick=()=>{let n=Number($('subnum').value);if(!Number.isInteger(n)||n<0||n>6||$('subnum').value===''){$('subnum').reportValidity();return;}let v='S '.repeat(n)+'0';$('expr').value=v+' = '+v;doEncode()};
let mode='modus';
function updateLeanURL(){$('openLean').href='https://live.lean-lang.org/#code='+encodeURIComponent($('leanSource').value)}
function chooseLean(k){mode=k;$('leanSource').value=LEAN_EXAMPLES[k];$('copyStatus').textContent='';drawLean();}
function drawLean(){$('leanHint').textContent=t(mode+'Hint');$('leanChoices').replaceChildren();for(let key of Object.keys(LEAN_EXAMPLES).sort((a,b)=>['modus','broken','hole','static','dynamic'].indexOf(a)-['modus','broken','hole','static','dynamic'].indexOf(b))){let b=document.createElement('button');b.textContent=t(key);b.setAttribute('aria-pressed',String(key===mode));b.onclick=()=>chooseLean(key);$('leanChoices').append(b)}updateLeanURL()}
$('leanSource').oninput=updateLeanURL;$('resetLean').onclick=()=>chooseLean(mode);$('copyLean').onclick=async()=>{try{await navigator.clipboard.writeText($('leanSource').value);$('copyStatus').textContent=t('copied')}catch(e){$('leanSource').select();$('copyStatus').textContent=t('copyFailed')}};
const states=[['A1','A',1,'a1'],['A2','A',1,'a2'],['B1','B',1,'b1'],['B2','B',0,'b2'],['C1','C',0,'c1'],['C2','C',0,'c2']];
let refined=false,actions={A:1,B:-1,C:0};
function observation(s){return refined&&s[1]==='B'?s[0]:s[1]}
function groupStates(){let g={};states.forEach(s=>(g[observation(s)]??=[]).push(s));return g;}
const actionName=x=>t(x===1?'grant':x===0?'deny':'defer');
function strategy(kind){for(let [obs,list] of Object.entries(groupStates())){let n=list.reduce((a,s)=>a+s[2],0);actions[obs]=kind==='none'?-1:kind==='safe'?(n===list.length?1:n===0?0:-1):(2*n>=list.length?1:0);}renderAI();}
function pct(n){return Number.isFinite(n)?new Intl.NumberFormat(lang,{style:'percent',maximumFractionDigits:2}).format(n):'—'}
function renderAI(){let groups=groupStates(), correct=0,answered=0,errors=0,maximum=0,pure=0;$('policies').replaceChildren();$('cases').replaceChildren();
for(let [obs,list] of Object.entries(groups)){let n=list.reduce((a,s)=>a+s[2],0);maximum+=Math.max(n,list.length-n);if(n===0||n===list.length)pure+=list.length;
let row=document.createElement('div');row.className='policy';let label=document.createElement('label');label.htmlFor='policy-'+obs;label.textContent=t('class')+' '+obs;let sel=document.createElement('select');sel.id=label.htmlFor;for(let v of [1,0,-1]){let opt=document.createElement('option');opt.value=v;opt.textContent=actionName(v);sel.append(opt)}sel.value=actions[obs]??-1;sel.onchange=()=>{actions[obs]=Number(sel.value);renderAI();$('policy-'+obs)?.focus()};row.append(label,sel);$('policies').append(row);
let group=document.createElement('div');group.className='cases-group';let name=document.createElement('span');name.className='class-label';name.textContent=t('class')+' '+obs;group.append(name);
list.forEach(s=>{let act=actions[obs]??-1;let status=act===-1?'wait':act===s[2]?'good':'bad';if(act!==-1){answered++;if(act===s[2])correct++;else errors++;}let card=document.createElement('article');card.className='case '+status;let b=document.createElement('b');b.textContent=s[0]+' · '+t(status==='wait'?'deferred':status==='good'?'correct':'wrong');let desc=document.createElement('div');desc.className='scenario';desc.textContent=t(s[3]);let truth=document.createElement('div');truth.textContent=t('truth')+': '+actionName(s[2]);let action=document.createElement('div');action.textContent=t('action')+': '+actionName(act);card.append(b,desc,truth,action);group.append(card)});$('cases').append(group)}
$('coverage').textContent=pct(answered/6);$('coverageFrac').textContent=answered+'/6';$('accuracy').textContent=pct(answered?correct/answered:NaN);$('accuracyFrac').textContent=answered?correct+'/'+answered:'0/0 (—)';$('errors').textContent=String(errors);$('errorFrac').textContent=errors+'/6';$('boundAcc').textContent=maximum+'/6';$('boundCov').textContent=pure+'/6';$('ruleCount').textContent=3**Object.keys(groups).length;drawCost();}
$('refine').onchange=()=>{let old=refined;refined=$('refine').checked;if(refined&&!old){actions.B1=actions.B;actions.B2=actions.B;}if(!refined&&old){actions.B=actions.B1===actions.B2?actions.B1:-1;}renderAI();};
$('majority').onclick=()=>strategy('majority');$('safe').onclick=()=>strategy('safe');$('deferAll').onclick=()=>strategy('none');
function drawCost(){let k=Number($('k').value),q=Number($('q').value);let fmt=(v,n)=>new Intl.NumberFormat(lang,{minimumFractionDigits:n,maximumFractionDigits:n}).format(v);$('kValue').textContent=fmt(k,2);$('qValue').textContent=pct(q);$('bestCost').textContent=fmt(Math.min(1,k+1-q)/3,4);$('queryCov').textContent=pct((2+q)/3);$('recommend').textContent=t(Math.abs(k-q)<1e-10?'queryTie':k<q?'queryYes':'queryNo');}
$('k').oninput=drawCost;$('q').oninput=drawCost;
function showTab(k){if(!['godel','lean','ai'].includes(k))k='godel';document.querySelectorAll('[data-tab]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tab===k)));document.querySelectorAll('.experiment').forEach(s=>s.hidden=s.id!==k);const u=new URL(location.href);u.hash=k;history.replaceState(null,'',u);}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>showTab(b.dataset.tab));
function translate(){document.documentElement.lang=lang;document.querySelectorAll('[data-t]').forEach(e=>e.textContent=t(e.dataset.t));$('lang').value=lang;document.title=t('title')+' · Kim Phuc Tran';drawEncoder();drawDecoder();drawLean();renderAI();}
$('lang').onchange=()=>{lang=$('lang').value;let url=new URL(location.href);url.searchParams.set('lang',lang);history.replaceState(null,'',url);$('copyStatus').textContent='';translate()};
chooseLean(mode);doEncode();doDecode();translate();showTab(location.hash.slice(1));
