// ── NAVBAR MÓVIL ─────────────────────────────────────────────────────────────
const navToggle = document.getElementById('navToggle');
const navMenu   = document.getElementById('navMenu');

if (navToggle) {
    navToggle.addEventListener('click', () => {
        const abierto = navMenu.classList.toggle('active');
        navToggle.setAttribute('aria-expanded', abierto);
    });
}

// Cerrar menú al hacer clic en un link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
    });
});

// ── TABS DASHBOARD ────────────────────────────────────────────────────────────
const tabBtns    = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const tab = btn.dataset.tab;

        tabBtns.forEach(b => {
            b.classList.remove('active');
            b.setAttribute('aria-selected', 'false');
        });
        tabContents.forEach(c => {
            c.classList.remove('active');
            c.hidden = true;
        });

        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');
        const panel = document.getElementById(`tab-${tab}`);
        panel.classList.add('active');
        panel.hidden = false;
    });
});

// ── FILTROS MENÚ ──────────────────────────────────────────────────────────────
const filtroBtns  = document.querySelectorAll('.filtro-btn');
const secciones   = document.querySelectorAll('.categoria-seccion');

filtroBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const categoria = btn.dataset.categoria;

        filtroBtns.forEach(b => {
            b.classList.remove('active');
            b.setAttribute('aria-pressed', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-pressed', 'true');

        if (categoria === 'todos') {
            secciones.forEach(s => { s.hidden = false; });
        } else {
            secciones.forEach(s => {
                s.hidden = s.dataset.categoria !== categoria;
            });
        }
    });
});

// ── FLASH MESSAGES AUTO-HIDE ──────────────────────────────────────────────────
const flashes = document.querySelectorAll('.flash');
flashes.forEach(flash => {
    setTimeout(() => {
        flash.style.opacity = '0';
        flash.style.transition = 'opacity 0.5s ease';
        setTimeout(() => flash.remove(), 500);
    }, 3000);
});

// ── NAVBAR SCROLL ─────────────────────────────────────────────────────────────
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(26,26,26,0.98)';
    } else {
        navbar.style.background = 'rgba(26,26,26,0.95)';
    }
});