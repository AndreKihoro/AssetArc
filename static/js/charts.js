/* Generic chart loader for the home page.
   Each canvas declares its endpoint via data-* attributes in home.html.
   On load it also fills the card's latest price and period change
   from the same fetched series. */
(function () {
    var SYMBOLS = { KES: 'KSh', USD: '$' };

    function hexToRgba(hex, alpha) {
        var n = parseInt(hex.slice(1), 16);
        return 'rgba(' + ((n >> 16) & 255) + ',' + ((n >> 8) & 255) + ',' + (n & 255) + ',' + alpha + ')';
    }

    function formatDate(timestamp) {
        return new Date(timestamp).toLocaleDateString(undefined, {
            month: 'short', day: 'numeric'
        });
    }

    function formatPrice(value) {
        return value.toLocaleString(undefined, {
            minimumFractionDigits: 2, maximumFractionDigits: 2
        });
    }

    function rangeLabel(prices) {
        if (!prices.length) return 'No data available';
        var first = new Date(prices[0][0]);
        var last = new Date(prices[prices.length - 1][0]);
        var range = formatDate(prices[0][0]) + ' – ' + formatDate(prices[prices.length - 1][0]);
        return range + (first.getFullYear() === last.getFullYear() ? ' ' + last.getFullYear() : '');
    }

    function fillCardData(canvas, prices, symbol) {
        var card = canvas.parentElement;
        var priceEl = card.querySelector('[data-chart-price]');
        var changeEl = card.querySelector('[data-chart-change]');
        if (!prices.length) {
            if (priceEl) priceEl.textContent = '—';
            if (changeEl) changeEl.textContent = '';
            return;
        }
        var first = prices[0][1];
        var last = prices[prices.length - 1][1];
        if (priceEl) priceEl.textContent = symbol + formatPrice(last);
        if (changeEl && first) {
            var pct = (last - first) / first * 100;
            changeEl.textContent = (pct >= 0 ? '+' : '') + pct.toFixed(2) + '%';
            changeEl.classList.add(pct >= 0 ? 'profit' : 'loss');
        }
    }

    function loadChart(canvas) {
        var endpoint = canvas.getAttribute('data-chart-endpoint');
        var color = canvas.getAttribute('data-chart-color') || '#38bdf8';
        var currency = canvas.getAttribute('data-chart-currency') || 'USD';
        var label = canvas.getAttribute('data-chart-label') || '';
        var rangeEl = canvas.parentElement.querySelector('[data-chart-range]');
        var symbol = SYMBOLS[currency] || currency + ' ';

        fetch(endpoint)
            .then(function (response) { return response.json(); })
            .then(function (data) {
                var prices = data.prices || [];
                if (rangeEl) rangeEl.textContent = rangeLabel(prices);
                fillCardData(canvas, prices, symbol);
                if (!prices.length || typeof Chart === 'undefined') return;

                new Chart(canvas.getContext('2d'), {
                    type: 'line',
                    data: {
                        labels: prices.map(function (p) { return formatDate(p[0]); }),
                        datasets: [{
                            label: label + ' (' + currency + ')',
                            data: prices.map(function (p) { return p[1]; }),
                            borderColor: color,
                            backgroundColor: hexToRgba(color, 0.1),
                            borderWidth: 2,
                            fill: true,
                            tension: 0.4,
                            pointRadius: 0,
                            pointHoverRadius: 4,
                            pointHoverBackgroundColor: color
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        interaction: { intersect: false, mode: 'index' },
                        plugins: {
                            legend: { labels: { color: '#a9b6a7', font: { family: "'IBM Plex Mono', monospace" } } },
                            tooltip: {
                                callbacks: {
                                    label: function (ctx) {
                                        return ' ' + symbol + formatPrice(ctx.parsed.y);
                                    }
                                }
                            }
                        },
                        scales: {
                            y: {
                                ticks: {
                                    color: '#7d8a7a',
                                    font: { family: "'IBM Plex Mono', monospace", size: 10 },
                                    callback: function (value) { return symbol + Number(value).toLocaleString(); }
                                },
                                grid: { color: 'rgba(248, 247, 241, 0.05)' }
                            },
                            x: {
                                ticks: {
                                    color: '#7d8a7a',
                                    font: { family: "'IBM Plex Mono', monospace", size: 10 },
                                    maxTicksLimit: 6
                                },
                                grid: { color: 'rgba(248, 247, 241, 0.05)' }
                            }
                        },
                        animation: { duration: 700 }
                    }
                });
            })
            .catch(function (error) {
                console.error('Chart failed to load (' + endpoint + '):', error);
                if (rangeEl) rangeEl.textContent = 'No data available';
                fillCardData(canvas, [], symbol);
            });
    }

    document.addEventListener('DOMContentLoaded', function () {
        document.querySelectorAll('canvas[data-chart-endpoint]').forEach(loadChart);
    });
})();
