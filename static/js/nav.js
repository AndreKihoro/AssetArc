/* Header navigation: mobile menu toggle and click-to-open dropdowns.
   Desktop still opens dropdowns on hover via CSS; the click handling
   here covers touch devices, where hover doesn't exist. */
(function () {
    var toggle = document.getElementById('navToggle');
    var nav = document.getElementById('mainNav');
    var dropdownButtons = document.querySelectorAll('.dropdown .dropbtn');

    function closeDropdowns(except) {
        dropdownButtons.forEach(function (btn) {
            var dropdown = btn.parentElement;
            if (dropdown !== except) {
                dropdown.classList.remove('open');
                btn.setAttribute('aria-expanded', 'false');
            }
        });
    }

    if (toggle && nav) {
        toggle.addEventListener('click', function () {
            var open = nav.classList.toggle('nav-open');
            toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        });
    }

    dropdownButtons.forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.stopPropagation();
            var dropdown = btn.parentElement;
            var isOpen = dropdown.classList.toggle('open');
            btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
            if (isOpen) closeDropdowns(dropdown);
        });
    });

    document.addEventListener('click', function () {
        closeDropdowns(null);
    });

    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
            closeDropdowns(null);
            if (nav) nav.classList.remove('nav-open');
        }
    });
})();
