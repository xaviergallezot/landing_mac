/* ============================================================
   METHOD ACTING CENTER — JS partagé (site v2)
   - menu mobile
   - apparitions au scroll
   - formulaire de contact (Web3Forms)
   ============================================================ */
(function(){
  "use strict";

  /* >>> Collez ici la clé Web3Forms (la même que la landing JPO) <<< */
  var WEB3FORMS_KEY = "32e0909e-41ce-41e3-9071-bd30e997e69f";

  /* ---- menu mobile ---- */
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.querySelector(".nav-menu");
  if(toggle && menu){
    toggle.addEventListener("click", function(){
      menu.classList.toggle("open");
      toggle.setAttribute("aria-expanded", menu.classList.contains("open") ? "true" : "false");
    });
    menu.querySelectorAll("a").forEach(function(a){
      a.addEventListener("click", function(){ menu.classList.remove("open"); });
    });
  }

  /* ---- hauteur du bloc fixe (bandeau + header) pour les ancres ---- */
  var topbar=document.querySelector(".topbar");
  function setTopbarH(){ if(topbar) document.documentElement.style.setProperty("--topbar-h", topbar.offsetHeight+"px"); }
  setTopbarH(); window.addEventListener("resize", setTopbarH); window.addEventListener("load", setTopbarH);

  /* ---- timeline du planning : passé / à venir + ligne qui avance avec le scroll ---- */
  (function(){
    var tl=document.querySelector(".tl"); if(!tl) return;
    var items=[].slice.call(tl.querySelectorAll(".tl-item")), today=new Date(); today.setHours(0,0,0,0);
    var todayMark=tl.querySelector(".tl-today"), firstUpcoming=null;
    items.forEach(function(it){
      var end=new Date((it.getAttribute("data-end")||it.getAttribute("data-start"))+"T23:59:59");
      if(end<today){ it.classList.add("is-past"); } else if(!firstUpcoming){ firstUpcoming=it; }
    });
    /* ordre : à venir d'abord (du plus proche au plus lointain), puis les dates déjà passées */
    var past=items.filter(function(i){ return i.classList.contains("is-past"); });
    past.forEach(function(i){ tl.appendChild(i); });
    if(past.length){ var sep=document.createElement("li"); sep.className="tl-today tl-sep"; sep.setAttribute("aria-hidden","true"); sep.innerHTML="<span>Déjà passé</span>"; tl.insertBefore(sep, past[0]); }
    /* zigzag desktop : chaque carte démarre un peu sous la précédente (côté opposé), sans chevaucher celle du même côté */
    function zigzag(){
      var lis=[].slice.call(tl.children); lis.forEach(function(li){ li.style.marginTop=""; });
      if(window.innerWidth<900) return;
      var H=lis.map(function(li){ return li.offsetHeight; }), top=[];
      lis.forEach(function(li,i){
        if(i===0){ top[i]=0; return; }
        var natural=top[i-1]+H[i-1], t=natural, isItem=li.classList.contains("tl-item"), prevItem=lis[i-1].classList.contains("tl-item");
        if(isItem && prevItem){
          t=top[i-1]+120;
          if(i>=2 && lis[i-2].classList.contains("tl-item")) t=Math.max(t, top[i-2]+H[i-2]);
        } else if(!isItem){
          t=natural; if(i>=2) t=Math.max(t, top[i-2]+H[i-2]);
        }
        top[i]=t; li.style.marginTop=(t-natural)+"px";
      });
    }
    function update(){
      var r=tl.getBoundingClientRect(), line=window.innerHeight*0.62;
      var prog=Math.max(0, Math.min(r.height, line-r.top));
      tl.style.setProperty("--tl-progress", prog+"px");
      items.forEach(function(it){ var d=it.querySelector(".tl-dot").getBoundingClientRect(); it.classList.toggle("is-on", d.top<=line+8); });
    }
    zigzag(); update();
    window.addEventListener("scroll", update, {passive:true});
    window.addEventListener("resize", function(){ zigzag(); update(); });
    window.addEventListener("load", function(){ zigzag(); update(); });
  })();

  /* ---- apparitions au scroll ---- */
  var reveals = [].slice.call(document.querySelectorAll("[data-reveal]"));
  if("IntersectionObserver" in window && reveals.length){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold:0.12, rootMargin:"0px 0px -8% 0px" });
    reveals.forEach(function(el){ io.observe(el); });
  } else { reveals.forEach(function(el){ el.classList.add("in"); }); }


  /* ---- champs obligatoires communs : prénom + nom, et email ou téléphone ---- */
  function checkIdentity(form){
    function el(n){ return form.querySelector('[name="'+n+'"]'); }
    function val(n){ var e=el(n); return e?String(e.value||"").trim():""; }
    var bad=[], msgs=[];
    var miss=[];
    if(!val("prenom")){ bad.push(el("prenom")); miss.push("votre prénom"); }
    if(!val("nom")){ bad.push(el("nom")); miss.push("votre nom"); }
    if(miss.length) msgs.push(miss.join(" et "));
    var email=val("email"), tel=val("telephone");
    if(!email && !tel){ bad.push(el("email"), el("telephone")); msgs.push("un email ou un numéro de téléphone"); }
    else {
      if(email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)){ bad.push(el("email")); msgs.push("un email valide"); }
      if(tel && tel.replace(/\D/g,"").length<9){ bad.push(el("telephone")); msgs.push("un numéro de téléphone valide"); }
    }
    var warn=form.querySelector(".field-warn");
    if(!warn){
      warn=document.createElement("div"); warn.className="field-warn"; warn.setAttribute("role","alert");
      var telEl=el("telephone"), row=telEl&&(telEl.closest(".field-2")||telEl.parentNode.parentNode);
      if(row&&row.parentNode) row.parentNode.insertBefore(warn,row.nextSibling); else form.insertBefore(warn,form.firstChild);
    }
    [].slice.call(form.querySelectorAll(".is-invalid")).forEach(function(i){ i.classList.remove("is-invalid"); i.removeAttribute("aria-invalid"); });
    if(!bad.length){ warn.style.display="none"; return true; }
    bad.forEach(function(i){ if(!i) return; i.classList.add("is-invalid"); i.setAttribute("aria-invalid","true");
      i.addEventListener("input",function h(){ i.classList.remove("is-invalid"); i.removeAttribute("aria-invalid"); i.removeEventListener("input",h); }); });
    warn.textContent="Pour vous recontacter, merci d’indiquer "+msgs.join(", ")+".";
    warn.style.display="";
    warn.scrollIntoView({behavior:"smooth",block:"center"});
    var first=bad.filter(Boolean)[0]; if(first) try{ first.focus({preventScroll:true}); }catch(e){ first.focus(); }
    return false;
  }

  /* ---- formulaire de contact ---- */
  var form = document.getElementById("contact-form");
  if(form){
    var ok = document.getElementById("contact-success");
    var errBox = document.getElementById("contact-error");
    function field(n){ var el=form.querySelector('[name="'+n+'"]'); return el?String(el.value||"").trim():""; }
    form.addEventListener("submit", function(e){
      e.preventDefault();
      if(!checkIdentity(form)) return;
      var btn = form.querySelector('button[type="submit"]'); var label = btn?btn.innerHTML:"";
      if(errBox){ errBox.style.display="none"; }
      var payload = {
        access_key: WEB3FORMS_KEY,
        subject: "Nouveau message — site Method Acting Center",
        from_name: "Site Method Acting Center",
        "Prénom": field("prenom"),
        "Nom": field("nom"),
        "Email": field("email"),
        "Téléphone": field("telephone") || "—",
        "Parcours": field("parcours") || "—",
        "Comment nous a connus": field("source") || "—",
        "Message": field("message") || "—",
        botcheck: (function(){ var b=form.querySelector('[name="botcheck"]'); return b?b.checked:false; })()
      };
      if(!WEB3FORMS_KEY){ if(window.console) console.warn("Web3Forms: clé manquante."); showOk(); return; }
      if(btn){ btn.disabled=true; btn.innerHTML="Envoi en cours…"; }
      fetch("https://api.web3forms.com/submit", {
        method:"POST", headers:{"Content-Type":"application/json","Accept":"application/json"},
        body: JSON.stringify(payload)
      }).then(function(r){ return r.json(); }).then(function(d){
        if(d && d.success){ showOk(); } else { throw new Error((d&&d.message)||"echec"); }
      }).catch(function(){
        if(btn){ btn.disabled=false; btn.innerHTML=label; }
        if(errBox){ errBox.style.display=""; errBox.scrollIntoView({behavior:"smooth",block:"center"}); }
      });
    });
    function showOk(){ if(ok){ form.style.display="none"; ok.style.display=""; ok.scrollIntoView({behavior:"smooth",block:"center"}); } }
  }

  /* ---- formulaire d'inscription JPO (ateliers + créneaux) ---- */
  /* JPO des 20 & 21 mars 2027 + deux cours de la semaine ouverts aux visiteurs (Acting Amateur, Improvisation).
     TODO(Rami) : planning non publié -> on réserve l'atelier, jour et horaire confirmés par email ;
     dates des cours de la semaine à confirmer. */
  var JPO_ATELIERS = [
    { id:"emotionnel", seg:"#E0261F", name:"Faire jaillir de vraies émotions", tech:"Acting · Travail Émotionnel",                 slots:["Week-end des 20 & 21 mars (jour et horaire à venir)"] },
    { id:"scene",      seg:"#14120F", name:"Donner vie à un texte",            tech:"Acting · Travail de Scène",                   slots:["Week-end des 20 & 21 mars (jour et horaire à venir)"] },
    { id:"srda",       seg:"#4A6FB5", name:"Écrire & réaliser vos films",      tech:"Scénario, Réalisation & Direction d'acteurs", slots:["Week-end des 20 & 21 mars (jour et horaire à venir)"] },
    { id:"english",    seg:"#5F7A3A", name:"Jouer vrai, en anglais",           tech:"Acting in English",                           slots:["Week-end des 20 & 21 mars (jour et horaire à venir)"] },
    { id:"amateur",    seg:"#6B655C", name:"Oser vous libérer",                tech:"Acting Amateur · cours de la semaine",        slots:["En semaine, avant le 20 mars (date et horaire à venir)"] },
    { id:"impro",      seg:"#B8842E", name:"Inventer dans l'instant",          tech:"Improvisation · cours de la semaine",         slots:["En semaine, avant le 20 mars (date et horaire à venir)"] }
  ];
  function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
  function initJpo(){
    var form=document.getElementById("jpo-form"); if(!form) return;
    var list=document.getElementById("jpo-list"), recap=document.getElementById("jpo-recap"),
        ok=document.getElementById("jpo-success"), errBox=document.getElementById("jpo-error"),
        successRecap=document.getElementById("jpo-success-recap");
    list.innerHTML = JPO_ATELIERS.map(function(a){
      var opts='<option value="">— Je ne réserve pas cet atelier —</option>'+a.slots.map(function(s){return '<option value="'+esc(s)+'">'+esc(s)+'</option>';}).join("");
      return '<div class="book-row" style="--seg:'+a.seg+'">'+
        '<div class="book-name"><strong>'+esc(a.name)+'</strong><span class="book-cat">'+esc(a.tech)+'</span></div>'+
        '<select class="book-select" data-name="'+esc(a.name)+'" data-tech="'+esc(a.tech)+'">'+opts+'</select></div>';
    }).join("");
    var selects=[].slice.call(list.querySelectorAll("select"));
    function chosen(){ return selects.filter(function(s){return s.value;}).map(function(s){return {name:s.getAttribute("data-name"), tech:s.getAttribute("data-tech"), slot:s.value};}); }
    function field(n){ var el=form.querySelector('[name="'+n+'"]'); return el?String(el.value||"").trim():""; }
    function updateRecap(){
      var ch=chosen();
      if(!ch.length){ recap.className="book-recap"; recap.textContent="Aucun atelier sélectionné pour l’instant."; return; }
      recap.className="book-recap active";
      recap.innerHTML=ch.length+" atelier"+(ch.length>1?"s":"")+" : "+ch.map(function(c){return "<strong>"+esc(c.name)+"</strong> ("+esc(c.slot)+")";}).join(" · ");
    }
    selects.forEach(function(s){ s.addEventListener("change",updateRecap); });
    updateRecap();
    form.addEventListener("submit",function(e){
      e.preventDefault();
      var ch=chosen();
      if(!ch.length){ recap.className="book-recap warn"; recap.textContent="Choisissez au moins un atelier avant d’envoyer."; recap.scrollIntoView({behavior:"smooth",block:"center"}); return; }
      if(!checkIdentity(form)) return;
      var btn=form.querySelector('button[type="submit"]'), label=btn?btn.innerHTML:"";
      if(errBox) errBox.style.display="none";
      var payload={
        access_key: WEB3FORMS_KEY,
        subject: "Inscription JPO — "+((field("prenom")+" "+field("nom")).trim()||"sans nom"),
        from_name: "Inscriptions JPO · Method Acting Center",
        "Prénom": field("prenom"), "Nom": field("nom"), "Email": field("email"),
        "Téléphone": field("telephone")||"—",
        "Ateliers réservés": ch.map(function(c){return "• "+c.tech+" — "+c.slot;}).join("\n"),
        "Comment nous a connus": field("source")||"—",
        "Message": field("message")||"—",
        botcheck: (function(){ var b=form.querySelector('[name="botcheck"]'); return b?b.checked:false; })()
      };
      function done(){ if(successRecap) successRecap.innerHTML="Merci&nbsp;! Nous avons bien reçu votre demande pour "+ch.length+" atelier"+(ch.length>1?"s":"")+". Un membre de l’équipe vous confirme votre place très vite."; form.style.display="none"; ok.style.display=""; ok.scrollIntoView({behavior:"smooth",block:"center"}); }
      if(!WEB3FORMS_KEY){ if(window.console) console.warn("Web3Forms: clé manquante."); done(); return; }
      if(btn){ btn.disabled=true; btn.innerHTML="Envoi en cours…"; }
      fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(payload)})
        .then(function(r){return r.json();}).then(function(d){ if(d&&d.success){done();}else{throw new Error((d&&d.message)||"echec");} })
        .catch(function(){ if(btn){btn.disabled=false;btn.innerHTML=label;} if(errBox){errBox.style.display="";errBox.scrollIntoView({behavior:"smooth",block:"center"});} });
    });
  }
  initJpo();

  /* ---- formulaires génériques : cours d'essai, stages, inscription ---- */
  function bindForm(cfg){
    var form=document.getElementById(cfg.id); if(!form) return;
    var base=cfg.id.replace(/-form$/,"");
    var ok=document.getElementById(base+"-success"), errBox=document.getElementById(base+"-error"), recap=document.getElementById(base+"-recap");
    function field(n){ var el=form.querySelector('[name="'+n+'"]'); return el?String(el.value||"").trim():""; }
    function checked(n){ return [].slice.call(form.querySelectorAll('input[name="'+n+'"]:checked')).map(function(c){return c.value;}); }
    if(recap && cfg.recapName){
      var boxes=[].slice.call(form.querySelectorAll('input[name="'+cfg.recapName+'"]'));
      function updateRecap(){
        var ch=checked(cfg.recapName);
        if(!ch.length){ recap.className="book-recap"; recap.textContent=cfg.recapEmpty; return; }
        recap.className="book-recap active";
        recap.innerHTML=ch.length+" "+cfg.recapUnit+(ch.length>1?"s":"")+" : "+ch.map(function(c){return "<strong>"+esc(c)+"</strong>";}).join(" · ")+(cfg.recapHint&&ch.length>2?"<br><span style=\"color:var(--muted)\">"+cfg.recapHint+"</span>":"");
      }
      boxes.forEach(function(b){ b.addEventListener("change",updateRecap); });
      updateRecap();
    }
    form.addEventListener("submit",function(e){
      e.preventDefault();
      if(cfg.validate){ var msg=cfg.validate(field,checked); if(msg){ if(recap){ recap.className="book-recap warn"; recap.textContent=msg; recap.scrollIntoView({behavior:"smooth",block:"center"}); } else { alert(msg); } return; } }
      if(!checkIdentity(form)) return;
      var btn=form.querySelector('button[type="submit"]'), label=btn?btn.innerHTML:"";
      if(errBox) errBox.style.display="none";
      var name=(field("prenom")+" "+field("nom")).trim()||"sans nom";
      var payload={ access_key:WEB3FORMS_KEY, subject:cfg.subject+" — "+name, from_name:cfg.from };
      cfg.fields.forEach(function(f){ payload[f[0]] = (typeof f[1]==="function" ? f[1](field,checked) : field(f[1])) || "—"; });
      payload.botcheck=(function(){ var b=form.querySelector('[name="botcheck"]'); return b?b.checked:false; })();
      function done(){ form.style.display="none"; if(ok){ ok.style.display=""; ok.scrollIntoView({behavior:"smooth",block:"center"}); } }
      if(!WEB3FORMS_KEY){ if(window.console) console.warn("Web3Forms: clé manquante."); done(); return; }
      if(btn){ btn.disabled=true; btn.innerHTML="Envoi en cours…"; }
      fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(payload)})
        .then(function(r){return r.json();}).then(function(d){ if(d&&d.success){done();}else{throw new Error((d&&d.message)||"echec");} })
        .catch(function(){ if(btn){btn.disabled=false;btn.innerHTML=label;} if(errBox){errBox.style.display="";errBox.scrollIntoView({behavior:"smooth",block:"center"});} });
    });
  }
  function joinList(list){ return list.length ? list.map(function(v){return "• "+v;}).join("\n") : ""; }

  bindForm({
    id:"essai-form", subject:"Cours d'essai", from:"Cours d'essai · Method Acting Center",
    recapName:"atelier", recapUnit:"atelier", recapEmpty:"Aucun atelier sélectionné pour l’instant.",
    recapHint:"Vous avez droit à 2 essais gratuits : le bureau vous précisera les conditions au-delà.",
    validate:function(field,checked){ return checked("atelier").length ? "" : "Cochez au moins un atelier à tester avant d’envoyer."; },
    fields:[["Ateliers à tester",function(f,c){return joinList(c("atelier"));}],["Préférence","preference"],["Prénom","prenom"],["Nom","nom"],["Email","email"],["Téléphone","telephone"],["Message","message"],["Comment nous a connus","source"]]
  });
  bindForm({
    id:"stages-form", subject:"Réservation stage", from:"Stages · Method Acting Center",
    recapName:"stage", recapUnit:"stage", recapEmpty:"Aucun stage coché pour l’instant.",
    validate:function(field,checked){ return checked("stage").length ? "" : "Cochez au moins un stage avant d’envoyer."; },
    fields:[["Stages",function(f,c){return joinList(c("stage"));}],["Prénom","prenom"],["Nom","nom"],["Email","email"],["Téléphone","telephone"],["Message","message"],["Comment nous a connus","source"]]
  });
  /* compte à rebours « J-x » des prochains stages */
  [].slice.call(document.querySelectorAll(".next-count[data-date]")).forEach(function(el){
    var d=new Date(el.getAttribute("data-date")+"T00:00:00"), now=new Date(); now.setHours(0,0,0,0);
    var days=Math.round((d-now)/86400000);
    el.textContent = days>1 ? "J-"+days : days===1 ? "Demain" : days===0 ? "Aujourd’hui" : "";
  });

  /* boutons « Réserver ce stage » et ?stage= : cochent le(s) stage(s) dans le formulaire */
  (function(){
    var form=document.getElementById("stages-form"); if(!form) return;
    var boxes=[].slice.call(form.querySelectorAll('input[name="stage"]')); if(!boxes.length) return;
    var tmp=document.createElement("textarea");
    function decode(t){ tmp.innerHTML=t; return tmp.value; }
    function norm(t){ return decode(t).replace(/\s+/g," ").trim(); }
    function tick(box, ms){
      if(!box) return;
      box.checked=true; box.dispatchEvent(new Event("change",{bubbles:true}));
      var row=box.closest(".pick"); if(row){ row.classList.add("is-prefilled"); setTimeout(function(){ row.classList.remove("is-prefilled"); }, ms||2500); }
    }
    /* arrivée depuis une autre page (landings…) : ?stage=a|b|scenario|camera|hiver|rattrapage|printemps (hiver2 = ancien lien, gardé) (plusieurs séparés par des virgules) */
    try{
      var KEYS={a:"Stage A", b:"Stage B", scenario:"Stage Scénario", camera:"Acting Caméra", hiver:"intensif d’hiver —", rattrapage:"intensif de rattrapage", hiver2:"intensif de rattrapage", printemps:"intensif de printemps", ete:"intensif d’été"};
      var q=new URLSearchParams(location.search).get("stage");
      if(q){ q.toLowerCase().split(",").forEach(function(key){ var needle=KEYS[key.trim()]; if(!needle) return;
        tick(boxes.filter(function(b){ return norm(b.value).indexOf(needle)>=0; })[0], 4000); }); }
    }catch(e){}
    [].slice.call(document.querySelectorAll("[data-stage]")).forEach(function(b){
      b.addEventListener("click",function(){
        var want=norm(b.getAttribute("data-stage"));
        tick(boxes.filter(function(x){ return norm(x.value)===want; })[0]);
      });
    });
  })();

  /* arrivée sur l'inscription avec ?programme=acting|scenario (plusieurs séparés par des virgules) : coche le programme */
  (function(){
    var form=document.getElementById("inscription-form"); if(!form) return;
    try{
      var q=new URLSearchParams(location.search).get("programme"); if(!q) return;
      var boxes=[].slice.call(form.querySelectorAll('input[name="programme"]'));
      q.toLowerCase().split(",").forEach(function(key){
        key=key.trim(); var needle=key==="acting"?"Programme complet Acting":key==="scenario"?"Scénario":"";
        var box=needle&&boxes.filter(function(b){ return b.value.indexOf(needle)>=0; })[0];
        if(box){ box.checked=true; box.dispatchEvent(new Event("change",{bubbles:true})); var row=box.closest(".pick"); if(row){ row.classList.add("is-prefilled"); setTimeout(function(){ row.classList.remove("is-prefilled"); },4000); } }
      });
    }catch(e){}
  })();

  bindForm({
    id:"inscription-form", subject:"Demande d'inscription", from:"Inscriptions · Method Acting Center",
    recapName:"programme", recapUnit:"programme", recapEmpty:"Aucun programme coché pour l’instant — vous pouvez aussi ne choisir que des cours ponctuels.",
    validate:function(field,checked){ return (checked("programme").length||checked("option").length) ? "" : "Cochez au moins un programme ou un cours ponctuel avant d’envoyer."; },
    fields:[["Programmes",function(f,c){ return joinList(c("programme").map(function(v){ if(/Scénario/.test(v)) return v+" — "+f("scenario_annee"); if(/Acting/.test(v)) return v+" — "+f("acting_annee"); return v; })); }],["Cours ponctuels",function(f,c){return joinList(c("option"));}],["Rentrée souhaitée","rentree"],["Créneaux préférés","creneau"],["Prénom","prenom"],["Nom","nom"],["Email","email"],["Téléphone","telephone"],["Message","message"],["Comment nous a connus","source"]]
  });
  /* ---- suivi des clics sur les CTA marqués data-track (aucun outil de mesure n'est installé :
     l'événement est prêt pour Google Tag Manager / gtag dès qu'une balise sera ajoutée) ---- */
  document.addEventListener("click",function(e){
    var el=e.target.closest&&e.target.closest("[data-track]"); if(!el) return;
    var data={event:"cta_click", cta_id:el.getAttribute("data-track"), cta_text:(el.textContent||"").trim(), page_path:location.pathname};
    try{ window.dataLayer=window.dataLayer||[]; window.dataLayer.push(data); if(typeof window.gtag==="function"){ window.gtag("event","cta_click",{cta_id:data.cta_id, cta_text:data.cta_text, page_path:data.page_path}); } }catch(err){}
  });

  /* ---- bouton collant mobile (page JustPlayCasting) : visible quand aucun autre CTA n'est à l'écran ---- */
  (function(){
    var bar=document.getElementById("sticky-cta"); if(!bar || !("IntersectionObserver" in window)) return;
    var watched=[].slice.call(document.querySelectorAll("[data-sticky-watch], .site-footer")), visible=new Set();
    var link=bar.querySelector("a");
    function update(){ var show=visible.size===0 && window.scrollY>200; bar.classList.toggle("show",show); bar.setAttribute("aria-hidden",show?"false":"true"); if(link) link.tabIndex=show?0:-1; }
    var io=new IntersectionObserver(function(entries){ entries.forEach(function(en){ if(en.isIntersecting) visible.add(en.target); else visible.delete(en.target); }); update(); });
    watched.forEach(function(w){ io.observe(w); });
    window.addEventListener("scroll",update,{passive:true});
  })();
})();
