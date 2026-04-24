// Akra Barka — Main JS

// Auto-hide flash messages after 4 seconds
document.addEventListener('DOMContentLoaded', function () {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach(function (f) {
    setTimeout(function () {
      f.style.opacity = '0';
      f.style.transition = 'opacity 0.5s';
      setTimeout(function () { f.remove(); }, 500);
    }, 4000);
  });

  // Toggle correction in exercises
  document.querySelectorAll('.btn-correction').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const target = document.getElementById(btn.dataset.target);
      if (!target) return;
      const isVisible = target.style.display === 'block';
      target.style.display = isVisible ? 'none' : 'block';
      btn.textContent = isVisible ? 'Voir la correction' : 'Masquer la correction';
    });
  });
});
