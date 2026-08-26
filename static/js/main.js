// FITNESS+ Main UI & Global Utilities

document.addEventListener('DOMContentLoaded', () => {
    // Flash message auto-dismiss
    const flashes = document.querySelectorAll('.flash-message');
    flashes.forEach(f => {
        setTimeout(() => {
            f.style.opacity = '0';
            f.style.transform = 'translateY(-10px)';
            setTimeout(() => f.remove(), 300);
        }, 4000);
    });

    // Mobile nav active highlighting
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('nav a, header a, aside a');
    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href && (href === currentPath || (currentPath.startsWith(href) && href !== '/'))) {
            // Keep active styling
        }
    });
});

// Toast Notification Utility
function showToast(message, type = 'success') {
    let toast = document.getElementById('global-toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'global-toast';
        toast.className = 'fixed top-6 right-6 z-50 px-6 py-4 rounded-xl shadow-xl flex items-center gap-3 transition-all duration-300 transform -translate-y-12 opacity-0 font-body-md text-white';
        document.body.appendChild(toast);
    }

    toast.className = `fixed top-6 right-6 z-50 px-6 py-4 rounded-xl shadow-xl flex items-center gap-3 transition-all duration-300 font-body-md text-white ${
        type === 'error' ? 'bg-error' : (type === 'info' ? 'bg-secondary' : 'bg-primary')
    }`;
    toast.innerHTML = `
        <span class="material-symbols-outlined">${type === 'error' ? 'error' : (type === 'info' ? 'info' : 'check_circle')}</span>
        <span>${message}</span>
    `;

    toast.style.transform = 'translateY(0)';
    toast.style.opacity = '1';

    setTimeout(() => {
        toast.style.transform = 'translateY(-20px)';
        toast.style.opacity = '0';
    }, 3500);
}

// Exercise Details Modal Controller
async function openExerciseModal(exerciseNameOrId) {
    let modal = document.getElementById('exercise-modal');
    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'exercise-modal';
        modal.className = 'fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm opacity-0 pointer-events-none transition-opacity duration-250';
        modal.innerHTML = `
            <div class="bg-surface-container-lowest rounded-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto shadow-2xl p-6 relative transform scale-95 transition-transform duration-250" id="exercise-modal-content">
                <button onclick="closeExerciseModal()" class="absolute top-4 right-4 text-on-surface-variant hover:text-on-surface p-2 rounded-full hover:bg-surface-container-high transition-colors">
                    <span class="material-symbols-outlined">close</span>
                </button>
                <div id="exercise-modal-body">
                    <div class="flex items-center justify-center p-12">
                        <div class="w-8 h-8 border-4 border-primary border-t-transparent rounded-full animate-spin"></div>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
        modal.addEventListener('click', (e) => {
            if (e.target === modal) closeExerciseModal();
        });
    }

    modal.classList.remove('opacity-0', 'pointer-events-none');
    modal.classList.add('opacity-100', 'pointer-events-auto');
    const content = document.getElementById('exercise-modal-content');
    content.classList.remove('scale-95');
    content.classList.add('scale-100');

    try {
        const res = await fetch(`/api/exercises`);
        const exercises = await res.json();
        const ex = exercises.find(item => item.id === exerciseNameOrId || item.name.toLowerCase() === exerciseNameOrId.toLowerCase()) || exercises[0];

        const body = document.getElementById('exercise-modal-body');
        body.innerHTML = `
            <div class="flex flex-col gap-6">
                <div class="w-full h-64 rounded-xl overflow-hidden bg-surface-container-low relative shadow-inner">
                    <img src="${ex.image}" alt="${ex.name}" class="w-full h-full object-cover" />
                </div>
                <div>
                    <div class="flex flex-wrap gap-2 mb-3">
                        <span class="bg-primary-container text-on-primary-container font-label-md text-xs px-3 py-1 rounded-full flex items-center gap-1">
                            <span class="material-symbols-outlined text-[14px]">target</span> ${ex.target_muscle}
                        </span>
                        <span class="bg-surface-container-high text-on-surface font-label-md text-xs px-3 py-1 rounded-full flex items-center gap-1">
                            <span class="material-symbols-outlined text-[14px]">fitness_center</span> ${ex.equipment}
                        </span>
                    </div>
                    <h2 class="font-headline-lg text-headline-lg text-on-surface mb-3">${ex.name}</h2>
                    <p class="font-body-md text-body-md text-on-surface-variant mb-6">${ex.description}</p>
                </div>
                
                <div>
                    <h3 class="font-headline-md text-headline-md text-on-surface mb-3">Step-by-Step Instructions</h3>
                    <ol class="list-decimal list-inside font-body-md text-body-md text-on-surface-variant space-y-2">
                        ${ex.instructions.map(inst => `<li>${inst}</li>`).join('')}
                    </ol>
                </div>

                <div class="grid grid-cols-3 gap-4 bg-surface-container-low p-4 rounded-xl text-center">
                    <div>
                        <span class="block text-xs font-label-md text-on-surface-variant uppercase">Target Sets</span>
                        <span class="font-headline-md text-primary font-bold">${ex.default_sets}</span>
                    </div>
                    <div>
                        <span class="block text-xs font-label-md text-on-surface-variant uppercase">Target Reps</span>
                        <span class="font-headline-md text-primary font-bold">${ex.default_reps}</span>
                    </div>
                    <div>
                        <span class="block text-xs font-label-md text-on-surface-variant uppercase">Rest Period</span>
                        <span class="font-headline-md text-secondary font-bold">${ex.default_rest}s</span>
                    </div>
                </div>

                <div class="flex gap-4 pt-2">
                    <a href="/start-workout?exercise=${encodeURIComponent(ex.id)}" class="flex-1 bg-primary hover:bg-primary-container text-on-primary font-label-md text-center py-4 rounded-xl shadow-md transition-all flex items-center justify-center gap-2">
                        <span class="material-symbols-outlined">play_circle</span> Start Workout Now
                    </a>
                </div>
            </div>
        `;
    } catch (err) {
        console.error("Error loading exercise:", err);
    }
}

function closeExerciseModal() {
    const modal = document.getElementById('exercise-modal');
    if (modal) {
        modal.classList.add('opacity-0', 'pointer-events-none');
        modal.classList.remove('opacity-100', 'pointer-events-auto');
        const content = document.getElementById('exercise-modal-content');
        content.classList.add('scale-95');
        content.classList.remove('scale-100');
    }
}

// Package Selection Modal
async function selectPackage(packageName, price, duration) {
    try {
        const response = await fetch('/api/select-package', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ package: packageName })
        });
        const result = await response.json();
        if (result.success) {
            showPackageConfirmation(packageName, price, duration);
        } else {
            showToast("Failed to update package", "error");
        }
    } catch (err) {
        console.error(err);
        showPackageConfirmation(packageName, price, duration);
    }
}

function showPackageConfirmation(pkg, price, duration) {
    let modal = document.getElementById('package-modal');
    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'package-modal';
        modal.className = 'fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm';
        document.body.appendChild(modal);
    }
    modal.innerHTML = `
        <div class="bg-surface-container-lowest rounded-2xl max-w-md w-full p-8 shadow-2xl text-center relative animate-fade-in">
            <div class="w-16 h-16 bg-primary-container text-on-primary-container rounded-full flex items-center justify-center mx-auto mb-4">
                <span class="material-symbols-outlined text-4xl">check</span>
            </div>
            <h2 class="font-headline-lg text-headline-lg text-on-surface mb-2">${pkg} Activated!</h2>
            <p class="font-body-md text-on-surface-variant mb-6">
                You have successfully selected the <strong>${pkg}</strong> plan (${price} for ${duration}). This is a demonstration environment — enjoy full access!
            </p>
            <div class="flex gap-4">
                <button onclick="document.getElementById('package-modal').remove(); window.location.href='/dashboard'" class="w-full bg-primary hover:bg-primary-container text-on-primary font-label-md py-4 rounded-xl shadow-md transition-all">
                    Go to Dashboard
                </button>
            </div>
        </div>
    `;
}
