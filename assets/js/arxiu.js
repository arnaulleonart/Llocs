// Cercador i filtre per any de la pàgina d'arxiu.
(function () {
  var cerca = document.getElementById('cerca');
  var botons = Array.prototype.slice.call(document.querySelectorAll('.any'));
  var seccions = Array.prototype.slice.call(document.querySelectorAll('.arxiu__any'));
  var comptador = document.getElementById('comptador');
  var cap = document.getElementById('cap-resultat');
  var anyActiu = '';

  function normalitza(t) {
    return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }
  seccions.forEach(function (s) {
    s.querySelectorAll('li').forEach(function (li) { li._text = normalitza(li.getAttribute('data-text') || ''); });
  });

  function aplica() {
    var termes = normalitza(cerca.value.trim()).split(/\s+/).filter(Boolean);
    var total = 0;
    seccions.forEach(function (s) {
      var visibles = 0;
      var anyOk = !anyActiu || s.getAttribute('data-any') === anyActiu;
      s.querySelectorAll('li').forEach(function (li) {
        var ok = anyOk && termes.every(function (t) { return li._text.indexOf(t) !== -1; });
        li.hidden = !ok;
        if (ok) visibles++;
      });
      s.hidden = visibles === 0;
      total += visibles;
    });
    cap.hidden = total !== 0;
    comptador.textContent = (termes.length || anyActiu) ? total + (total === 1 ? ' article' : ' articles') : '';
  }

  cerca.addEventListener('input', aplica);
  botons.forEach(function (b) {
    b.addEventListener('click', function () {
      anyActiu = b.getAttribute('data-any');
      botons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      aplica();
    });
  });
  var q = new URLSearchParams(location.search).get('q');
  if (q) { cerca.value = q; aplica(); }
})();
