(function(){
  // Selecciones curadas: ?seleccion=chiloe muestra solo esos proyectos
  var SEL = window.KSAA_SEL || {};
  var f = document.getElementById('filters');
  if (f) {
    var count = document.getElementById('count');
    var apply = function(key){
      var list = SEL[key];
      var shown = 0;
      document.querySelectorAll('.pj, a.ix-row').forEach(function(el){
        var ok = !list || list.indexOf(el.dataset.slug) > -1;
        el.classList.toggle('hide', !ok);
        if (ok && el.classList.contains('pj')) shown++;
      });
      f.querySelectorAll('a').forEach(function(a){ a.classList.toggle('on', (a.dataset.sel||'') === (list ? key : '')); });
      if (count) count.textContent = shown + (shown === 1 ? ' proyecto' : ' proyectos');
      var u = new URL(location.href);
      if (list) u.searchParams.set('seleccion', key); else u.searchParams.delete('seleccion');
      history.replaceState(null, '', u);
    };
    f.addEventListener('click', function(ev){
      var a = ev.target.closest('a'); if (!a) return;
      ev.preventDefault(); apply(a.dataset.sel);
    });
    apply(new URL(location.href).searchParams.get('seleccion') || '');
  }

  // Aparición suave al hacer scroll
  var els = document.querySelectorAll('.pj, .fr, .dw, .st, .next');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(x){ if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, {rootMargin: '0px 0px -8% 0px'});
    els.forEach(function(el){ el.classList.add('rv'); io.observe(el); });
  }

  // Visor de imágenes
  var lb = document.getElementById('lb'), lbi = lb.querySelector('img'), lbc = lb.querySelector('.lb-c');
  var zs = Array.prototype.slice.call(document.querySelectorAll('img[data-full]')), cur = -1;
  var show = function(i){ cur = (i + zs.length) % zs.length; var z = zs[cur]; lbi.src = z.dataset.full; lbc.textContent = (cur+1) + ' / ' + zs.length + (z.alt ? '  ·  ' + z.alt : ''); lb.hidden = false; };
  var hide = function(){ lb.hidden = true; lbi.src = ''; };
  zs.forEach(function(z, i){ z.addEventListener('click', function(){ show(i); }); });
  lb.addEventListener('click', function(ev){ if (ev.target === lbi) show(cur + 1); else hide(); });
  document.addEventListener('keydown', function(ev){
    if (lb.hidden) return;
    if (ev.key === 'Escape') hide();
    if (ev.key === 'ArrowRight') show(cur + 1);
    if (ev.key === 'ArrowLeft') show(cur - 1);
  });
})();
