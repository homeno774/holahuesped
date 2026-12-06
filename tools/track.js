/* HolaHuésped: atribución anónima por canal. Solo cuenta "sesión desde canal X"; sin cookies ni identificadores. */
(function(){var API="https://holahuesped.netlify.app/api/e",ss=window.sessionStorage,ls=window.localStorage;
function ok(){try{if(/[?&]notrack=1/.test(location.search))ls.setItem("hh_nt","1");if(ls.getItem("hh_nt"))return false}catch(e){}return location.protocol==="https:"&&!/bot|crawl|spider|headless|lighthouse/i.test(navigator.userAgent)}
function send(t){if(!ok())return;try{var b=JSON.stringify({t:t});if(!(navigator.sendBeacon&&navigator.sendBeacon(API,new Blob([b],{type:"text/plain"}))))fetch(API,{method:"POST",body:b,keepalive:true,mode:"no-cors"})}catch(e){}}
function classify(){var q=(location.search.match(/[?&](?:ref|utm_source)=([a-zA-Z0-9-]{2,20})/)||[])[1];if(q)return q.toLowerCase();
var h="";try{h=document.referrer?new URL(document.referrer).hostname.replace(/^www\./,""):""}catch(e){}
if(!h)return"directo";if(h===location.hostname)return"interno";
var R=[[/google\./,"google"],[/bing\.com$/,"bing"],[/duckduckgo/,"duckduckgo"],[/yahoo\./,"yahoo"],[/ecosia/,"ecosia"],[/(^|\.)(facebook|fb)\.(com|me)$|^l\.facebook/,"facebook"],[/instagram/,"instagram"],[/reddit/,"reddit"],[/airbnb\./,"airbnb"],[/linkedin|lnkd\.in/,"linkedin"],[/^t\.co$|twitter|^x\.com$/,"x"],[/whatsapp/,"whatsapp"],[/t\.me$|telegram/,"telegram"],[/github/,"github"],[/chatgpt|openai|perplexity|claude\.ai|gemini|copilot/,"ia"],[/rankia/,"rankia"],[/forocoches/,"forocoches"]];
for(var i=0;i<R.length;i++)if(R[i][0].test(h))return R[i][1];return"otro"}
var s="directo",nuevo=false;try{s=ss.getItem("hh_src");if(!s){s=classify();ss.setItem("hh_src",s);nuevo=true}}catch(e){s=classify();nuevo=true}
var hecho={};
window.HHT={src:s,conv:function(p){if(hecho[p])return;try{if(ss.getItem("hh_"+p))return;ss.setItem("hh_"+p,"1")}catch(e){}hecho[p]=1;send(p+"_"+s)},send:send,ok:ok};
if(nuevo&&s!=="interno"&&!/#g=/.test(location.hash))send("src_"+s);
})();
