// FITNESS+ Chart.js Visualizations (Weight Progress & Workout Volume)

document.addEventListener('DOMContentLoaded', async () => {
    const weightContainer = document.getElementById('weight-chart-wrapper') || document.getElementById('weightChart')?.parentElement;
    const volumeContainer = document.getElementById('volume-chart-wrapper') || document.getElementById('volumeChart')?.parentElement;

    if (!weightContainer && !volumeContainer) return;

    const brandEmerald = '#006948';
    const brandEmeraldLight = 'rgba(0, 105, 72, 0.12)';
    const brandGrid = '#edeeef';
    const brandText = '#3d4a42';

    if (window.Chart) {
        Chart.defaults.font.family = 'Inter, sans-serif';
        Chart.defaults.color = brandText;
    }

    try {
        const res = await fetch('/api/progress');
        const data = await res.json();

        // 1. Weight Progress Chart
        const weightCanvas = document.getElementById('weightChart');
        if (weightCanvas && weightContainer) {
            const history = data.weight_history || [];

            if (history.length === 0) {
                weightContainer.innerHTML = `
                    <div class="h-64 w-full flex flex-col items-center justify-center text-center p-6 bg-surface-container-low/40 rounded-xl border border-dashed border-surface-container-high">
                        <span class="material-symbols-outlined text-4xl text-secondary mb-2">monitor_weight</span>
                        <p class="text-on-surface font-headline-md font-bold mb-1">No Weight Logs Recorded</p>
                        <p class="text-xs text-on-surface-variant max-w-xs mb-3">Update your weight in your profile to start tracking your weight trajectory.</p>
                        <a href="/edit-profile" class="bg-surface-container hover:bg-surface-container-high text-on-surface text-xs font-label-md px-4 py-2 rounded-xl font-bold">Edit Profile</a>
                    </div>
                `;
            } else {
                const weightCtx = weightCanvas.getContext('2d');
                const labels = history.map(h => {
                    const d = new Date(h.date);
                    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
                });
                const points = history.map(h => h.weight);

                const minW = Math.max(0, Math.min(...points) - 5);
                const maxW = Math.max(...points) + 5;

                new Chart(weightCtx, {
                    type: 'line',
                    data: {
                        labels: labels,
                        datasets: [{
                            label: 'Weight (kg)',
                            data: points,
                            borderColor: brandEmerald,
                            backgroundColor: brandEmeraldLight,
                            borderWidth: 3,
                            pointBackgroundColor: '#ffffff',
                            pointBorderColor: brandEmerald,
                            pointBorderWidth: 2,
                            pointRadius: history.length === 1 ? 8 : 5,
                            pointHoverRadius: 9,
                            fill: true,
                            tension: 0.3
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: { display: false },
                            tooltip: {
                                backgroundColor: '#191c1d',
                                padding: 10,
                                titleFont: { size: 12, weight: '600' },
                                bodyFont: { size: 14, weight: '700' },
                                callbacks: {
                                    label: (ctx) => `${ctx.parsed.y} kg`
                                }
                            }
                        },
                        scales: {
                            x: {
                                grid: { display: false },
                                ticks: { font: { size: 12, weight: '600' } }
                            },
                            y: {
                                grid: { color: brandGrid, drawBorder: false },
                                suggestedMin: minW,
                                suggestedMax: maxW,
                                ticks: {
                                    callback: (val) => `${val} kg`,
                                    font: { size: 12 }
                                }
                            }
                        }
                    }
                });
            }
        }

        // 2. Workout Volume Chart
        const volumeCanvas = document.getElementById('volumeChart');
        if (volumeCanvas && volumeContainer) {
            const volumeHistory = data.volume_history || [];

            if (volumeHistory.length === 0) {
                volumeContainer.innerHTML = `
                    <div class="h-64 w-full flex flex-col items-center justify-center text-center p-6 bg-surface-container-low/40 rounded-xl border border-dashed border-surface-container-high">
                        <span class="material-symbols-outlined text-4xl text-primary mb-2">fitness_center</span>
                        <p class="text-on-surface font-headline-md font-bold mb-1">No Workout Volume Yet</p>
                        <p class="text-xs text-on-surface-variant max-w-xs mb-4">Complete your first workout session to track daily volume and intensity.</p>
                        <a href="/start-workout" class="bg-primary hover:bg-primary-container text-on-primary text-xs font-label-md px-4 py-2.5 rounded-xl font-bold transition-all shadow-sm">Start First Workout</a>
                    </div>
                `;
            } else {
                const volumeCtx = volumeCanvas.getContext('2d');
                const volLabels = volumeHistory.map(v => {
                    const d = new Date(v.date);
                    return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
                });
                const volValues = volumeHistory.map(v => v.daily_volume);

                new Chart(volumeCtx, {
                    type: 'bar',
                    data: {
                        labels: volLabels,
                        datasets: [{
                            label: 'Volume (kg lifted)',
                            data: volValues,
                            backgroundColor: brandEmerald,
                            borderRadius: 6,
                            hoverBackgroundColor: '#00855d'
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: { display: false },
                            tooltip: {
                                backgroundColor: '#191c1d',
                                padding: 10,
                                titleFont: { size: 12, weight: '600' },
                                bodyFont: { size: 14, weight: '700' },
                                callbacks: {
                                    label: (ctx) => `${ctx.parsed.y.toLocaleString()} kg lifted`
                                }
                            }
                        },
                        scales: {
                            x: {
                                grid: { display: false },
                                ticks: { font: { size: 12, weight: '600' } }
                            },
                            y: {
                                grid: { color: brandGrid, drawBorder: false },
                                ticks: {
                                    callback: (val) => `${val} kg`,
                                    font: { size: 12 }
                                }
                            }
                        }
                    }
                });
            }
        }

    } catch (err) {
        console.error("Error loading chart data", err);
    }
});
