document.addEventListener('DOMContentLoaded', () => {
    const sim = document.getElementById('simulation-data');
    const chart = document.getElementById('simulationChart');
    if (sim && chart && window.Plotly) { try { const rows = JSON.parse(sim.textContent); Plotly.newPlot(chart, [{ x: rows.map(x => x.day), y: rows.map(x => x.closing_stock), name: 'Closing stock', type: 'scatter', mode: 'lines' }, { x: rows.map(x => x.day), y: rows.map(x => x.backlog), name: 'Backlog', type: 'scatter', mode: 'lines' }], { paper_bgcolor: 'transparent', plot_bgcolor: 'transparent', font: { color: '#dce8f8' }, margin: { t: 20, r: 20, b: 40, l: 45 }, legend: { orientation: 'h' } }, { responsive: true }); } catch (e) { console.error('Simulation chart failed', e); } }
    const overview = document.getElementById('overviewChart');
    if (overview && window.Plotly) { fetch('/api/kpis').then(r => r.json()).then(k => Plotly.newPlot(overview, [{ x: ['OTIF', 'Late rate'], y: [k.otif, k.late_rate], type: 'bar', marker: { color: ['#45c6a5', '#f28b82'] } }], { paper_bgcolor: 'transparent', plot_bgcolor: 'transparent', font: { color: '#dce8f8' }, yaxis: { ticksuffix: '%' }, margin: { t: 15, b: 35 } }, { responsive: true })).catch(e => console.error('Overview chart failed', e)); }
});
