/* Generic chart loader for the home page.
   Every canvas declares its data via data-* attributes in home.html;
   this file just fetches the endpoint and draws a line chart. */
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

    function rangeLabel(prices) {
        if (!prices.length) return 'No data available';
        var first = new Date(prices[0][0]);
        var last = new Date(prices[prices.length - 1][0]);
        var opts = { month: 'short', day: 'numeric' };
        var range = formatDate(prices[0][0]) + ' – ' + formatDate(prices[prices.length - 1][0]);
        return range + (first.getFullYear() === last.getFullYear() ? ' ' + last.getFullYear() : '');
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
                            legend: { labels: { color: '#94a3b8' } },
                            tooltip: {
                                callbacks: {
                                    label: function (ctx) {
                                        return ' ' + symbol + ctx.parsed.y.toLocaleString(undefined, {
                                            minimumFractionDigits: 2, maximumFractionDigits: 2
                                        });
                                    }
                                }
                            }
                        },
                        scales: {
                            y: {
                                ticks: {
                                    color: '#64748b',
                                    callback: function (value) { return symbol + value.toLocaleString(); }
                                },
                                grid: { color: 'rgba(255, 255, 255, 0.05)' }
                            },
                            x: {
                                ticks: { color: '#64748b', maxTicksLimit: 6 },
                                grid: { color: 'rgba(255, 255, 255, 0.05)' }
                            }
                        },
                        animation: { duration: 700 }
                    }
                });
            })
            .catch(function (error) {
                console.error('Chart failed to load (' + endpoint + '):', error);
                if (rangeEl) rangeEl.textContent = 'No data available';
            });
    }

    document.addEventListener('DOMContentLoaded', function () {
        document.querySelectorAll('canvas[data-chart-endpoint]').forEach(loadChart);
    });
})();
