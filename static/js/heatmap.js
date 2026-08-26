// FITNESS+ GitHub-Style 6-Month Activity Heatmap

document.addEventListener('DOMContentLoaded', async () => {
    const container = document.getElementById('heatmap-container');
    if (!container) return;

    // Create Tooltip element
    let tooltip = document.getElementById('heatmap-tooltip');
    if (!tooltip) {
        tooltip = document.createElement('div');
        tooltip.id = 'heatmap-tooltip';
        tooltip.className = 'fixed hidden z-50 px-3 py-1.5 bg-on-background text-surface-container-lowest text-xs font-label-md rounded-md shadow-lg pointer-events-none transition-opacity duration-150';
        document.body.appendChild(tooltip);
    }

    try {
        const res = await fetch('/api/progress');
        const data = await res.json();
        const heatmapDays = data.heatmap_days || [];

        container.innerHTML = '';

        // Group into columns of 7 days
        const totalCells = heatmapDays.length;
        const cols = Math.ceil(totalCells / 7);

        for (let c = 0; c < cols; c++) {
            const colDiv = document.createElement('div');
            colDiv.className = 'grid grid-rows-7 gap-1.5';

            for (let r = 0; r < 7; r++) {
                const idx = c * 7 + r;
                if (idx < totalCells) {
                    const day = heatmapDays[idx];
                    const cell = document.createElement('div');
                    cell.className = 'w-3.5 h-3.5 rounded-sm transition-transform cursor-pointer';

                    // Apply intensity color
                    if (day.count >= 3) {
                        cell.style.backgroundColor = '#006948';
                    } else if (day.count === 2) {
                        cell.style.backgroundColor = '#00855d';
                        cell.style.opacity = '0.8';
                    } else if (day.count === 1) {
                        cell.style.backgroundColor = '#68dba9';
                    } else {
                        cell.style.backgroundColor = '#edeeef';
                    }

                    // Hover events
                    cell.addEventListener('mouseenter', (e) => {
                        cell.style.transform = 'scale(1.35)';
                        const countText = day.count === 1 ? '1 workout' : (day.count === 0 ? 'No workouts' : `${day.count} workouts`);
                        tooltip.textContent = `${day.display_date} — ${countText}`;
                        tooltip.classList.remove('hidden');
                        
                        const rect = cell.getBoundingClientRect();
                        tooltip.style.left = `${rect.left + window.scrollX - (tooltip.offsetWidth / 2) + 7}px`;
                        tooltip.style.top = `${rect.top + window.scrollY - 32}px`;
                    });

                    cell.addEventListener('mouseleave', () => {
                        cell.style.transform = 'scale(1)';
                        tooltip.classList.add('hidden');
                    });

                    colDiv.appendChild(cell);
                }
            }
            container.appendChild(colDiv);
        }
    } catch (err) {
        console.error("Failed to render activity heatmap", err);
    }
});
