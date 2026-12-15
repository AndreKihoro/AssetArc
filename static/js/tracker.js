/* Tracker range stats: low / high / change over the fetched series.
   The period label ("Last 30 calendar days" for crypto, "Last 30
   trading days" for stocks) is rendered by the template; this only
   fills values and the covered dates. Empty series hide the block. */
(function () {
    var section = document.querySelector('[data-range-endpoint]');
    if (!section) return;

    var endpoint = section.getAttribute('data-range-endpoint');
    var symbol = section.getAttribute('data-range-currency') || '';

    function formatPrice(value) {
        return symbol + value.toLocaleString(undefined, {
            minimumFractionDigits: 2, maximumFractionDigits: 2
        });
    }

    function formatDate(timestamp) {
        return new Date(timestamp).toLocaleDateString(undefined, {
            month: 'short', day: 'numeric', year: 'numeric'
        });
    }

    function setText(selector, text) {
        var el = section.querySelector(selector);
        if (el) el.textContent = text;
    }

    fetch(endpoint)
        .then(function (response) { return response.json(); })
        .then(function (data) {
            var prices = data.prices || [];
            if (!prices.length) {
                section.hidden = true;
                return;
            }
            var values = prices.map(function (p) { return p[1]; });
            var low = Math.min.apply(null, values);
            var high = Math.max.apply(null, values);
            var first = prices[0][1];
            var last = prices[prices.length - 1][1];

            setText('[data-range-low]', formatPrice(low));
            setText('[data-range-high]', formatPrice(high));

            var changeEl = section.querySelector('[data-range-change]');
            if (changeEl && first) {
                var pct = (last - first) / first * 100;
                changeEl.textContent = (pct >= 0 ? '+' : '') + pct.toFixed(2) + '%';
                changeEl.classList.add(pct >= 0 ? 'profit' : 'loss');
            }

            setText('[data-range-dates]',
                '· ' + formatDate(prices[0][0]) + ' – ' + formatDate(prices[prices.length - 1][0]));
        })
        .catch(function () {
            section.hidden = true;
        });
})();
