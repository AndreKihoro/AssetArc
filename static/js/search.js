/* Asset search: filters the registry rendered into the page, with
   keyboard navigation. Data comes from the #asset-search-data JSON
   block in base.html, which the backend builds from assets.py. */
(function () {
    var dataEl = document.getElementById('asset-search-data');
    var input = document.getElementById('assetSearch');
    var results = document.getElementById('searchResults');
    if (!dataEl || !input || !results) return;

    var assets;
    try {
        assets = JSON.parse(dataEl.textContent);
    } catch (e) {
        return;
    }

    var matches = [];
    var activeIndex = -1;
    var debounceTimer = null;

    function closeResults() {
        results.innerHTML = '';
        matches = [];
        activeIndex = -1;
        input.setAttribute('aria-expanded', 'false');
    }

    function render(list) {
        results.innerHTML = '';
        matches = list;
        activeIndex = list.length ? 0 : -1;
        input.setAttribute('aria-expanded', list.length ? 'true' : 'false');

        list.forEach(function (asset, index) {
            var li = document.createElement('li');
            li.className = 'search-result-item' + (index === activeIndex ? ' active' : '');
            li.setAttribute('role', 'option');
            li.tabIndex = -1;

            var label = document.createElement('strong');
            label.textContent = asset.label;
            var meta = document.createElement('span');
            meta.className = 'asset-type';
            meta.textContent = asset.symbol + ' • ' + asset.type.toUpperCase();
            li.appendChild(label);
            li.appendChild(document.createTextNode(' '));
            li.appendChild(meta);

            li.addEventListener('click', function () {
                window.location.href = asset.href;
            });
            li.addEventListener('mouseenter', function () {
                setActive(index);
            });

            results.appendChild(li);
        });
    }

    function setActive(index) {
        if (!matches.length) return;
        activeIndex = (index + matches.length) % matches.length;
        Array.prototype.forEach.call(results.children, function (li, i) {
            li.classList.toggle('active', i === activeIndex);
        });
    }

    function runSearch(query) {
        var q = query.trim().toLowerCase();
        if (!q) {
            closeResults();
            return;
        }
        render(assets.filter(function (asset) {
            return asset.label.toLowerCase().indexOf(q) !== -1 ||
                   asset.symbol.toLowerCase().indexOf(q) !== -1;
        }).slice(0, 8));
    }

    input.addEventListener('input', function () {
        clearTimeout(debounceTimer);
        var value = input.value;
        debounceTimer = setTimeout(function () { runSearch(value); }, 100);
    });

    input.addEventListener('focus', function () {
        runSearch(input.value);
    });

    input.addEventListener('keydown', function (e) {
        if (!matches.length) return;
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
            e.preventDefault();
            setActive(activeIndex + (e.key === 'ArrowDown' ? 1 : -1));
        } else if (e.key === 'Enter' && activeIndex >= 0) {
            e.preventDefault();
            window.location.href = matches[activeIndex].href;
        } else if (e.key === 'Escape') {
            closeResults();
            input.blur();
        }
    });

    document.addEventListener('click', function (e) {
        var container = document.querySelector('.search-bar-container');
        if (container && !e.composedPath().includes(container)) {
            closeResults();
        }
    });
})();
