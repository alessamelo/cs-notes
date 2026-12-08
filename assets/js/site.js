/* CS Notes — small progressive enhancements. The site works without JS. */
(function () {
    'use strict';

    // Theme toggle: light / dark override on top of prefers-color-scheme.
    var root = document.documentElement;
    function storedTheme() { try { return localStorage.getItem('cs-notes-theme'); } catch (e) { return null; } }
    function storeTheme(t) { try { localStorage.setItem('cs-notes-theme', t); } catch (e) { /* storage blocked */ } }
    var saved = storedTheme();
    if (saved === 'light' || saved === 'dark') root.setAttribute('data-theme', saved);

    function currentTheme() {
        var t = root.getAttribute('data-theme');
        if (t) return t;
        return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }

    document.addEventListener('DOMContentLoaded', function () {
        var btn = document.querySelector('.theme-toggle');
        if (btn) {
            var paint = function () {
                var dark = currentTheme() === 'dark';
                btn.setAttribute('aria-pressed', String(dark));
                btn.innerHTML = dark ? '☀︎ <span>Light</span>' : '☾ <span>Dark</span>';
            };
            paint();
            btn.addEventListener('click', function () {
                var next = currentTheme() === 'dark' ? 'light' : 'dark';
                root.setAttribute('data-theme', next);
                storeTheme(next);
                paint();
            });
        }

        // Copy buttons on code blocks.
        if (navigator.clipboard) {
            document.querySelectorAll('.article pre').forEach(function (pre) {
                var b = document.createElement('button');
                b.type = 'button';
                b.className = 'copy-btn';
                b.textContent = 'Copy';
                b.addEventListener('click', function () {
                    var text = (pre.querySelector('code') || pre).innerText;
                    navigator.clipboard.writeText(text).then(function () {
                        b.textContent = 'Copied';
                        setTimeout(function () { b.textContent = 'Copy'; }, 1400);
                    }, function () { b.textContent = 'Failed'; });
                });
                pre.appendChild(b);
            });
        }

        // Table of contents: open by default on wide screens, highlight current section.
        var toc = document.querySelector('details.toc');
        if (toc && window.matchMedia('(min-width: 1081px)').matches) toc.open = true;
        var links = document.querySelectorAll('.toc a[href^="#"]');
        if (!links.length || !('IntersectionObserver' in window)) return;
        var byId = {};
        links.forEach(function (a) { byId[decodeURIComponent(a.getAttribute('href').slice(1))] = a; });
        var visible = {};
        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
            var firstVisible = null;
            Object.keys(byId).some(function (id) { if (visible[id]) { firstVisible = id; return true; } return false; });
            if (firstVisible) {
                links.forEach(function (a) { a.classList.remove('active'); });
                byId[firstVisible].classList.add('active');
            }
        }, { rootMargin: '-70px 0px -65% 0px' });
        Object.keys(byId).forEach(function (id) {
            var el = document.getElementById(id);
            if (el) observer.observe(el);
        });
    });
})();
