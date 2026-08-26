// FITNESS+ Interactive Workout Session Controller

class WorkoutSessionManager {
    constructor() {
        this.workoutName = "Today's Workout";
        this.exercises = [];
        this.currentExerciseIndex = 0;
        this.currentSetIndex = 1;
        this.totalSetsTarget = 0;
        
        // Progress metrics
        this.completedSets = 0;
        this.totalReps = 0;
        this.totalVolume = 0;
        this.startTime = Date.now();
        this.durationInterval = null;
        this.durationSeconds = 0;

        // Active state: 'warmup' | 'active_set' | 'resting' | 'completed'
        this.state = 'warmup';
        this.currentSessionId = null;

        this.allExercises = [];
        this.init();
    }

    async init() {
        const urlParams = new URLSearchParams(window.location.search);
        const singleExParam = urlParams.get('exercise');
        const routineParam = urlParams.get('routine');

        try {
            const res = await fetch('/api/exercises');
            this.allExercises = await res.json();

            if (singleExParam) {
                const single = this.allExercises.find(e => e.id === singleExParam || e.name.toLowerCase() === singleExParam.toLowerCase());
                this.exercises = single ? [single] : [this.allExercises[0]];
                this.workoutName = this.exercises[0].name + " Session";
            } else if (routineParam) {
                // Parse or select routine
                this.exercises = this.allExercises.slice(0, 5); // In real app, fetch routine exercises
                this.workoutName = routineParam;
            } else {
                // Default 5 exercises
                this.exercises = this.allExercises.slice(0, 5);
                this.workoutName = "Chest & Triceps Power";
            }

            this.totalSetsTarget = this.exercises.reduce((acc, ex) => acc + (ex.sets_recommended || 3), 0);
            
            this.populateExerciseDropdown();
            this.startDurationClock();
            this.renderExercise();
            this.startWarmup();
        } catch (err) {
            console.error("Failed to initialize workout exercises", err);
        }
    }

    populateExerciseDropdown() {
        const select = document.getElementById('exercise-select');
        if (!select) return;
        select.innerHTML = '';
        this.allExercises.forEach(ex => {
            const opt = document.createElement('option');
            opt.value = ex.id;
            opt.textContent = ex.name;
            select.appendChild(opt);
        });
    }

    changeExercise(exerciseId) {
        const newEx = this.allExercises.find(e => e.id === exerciseId);
        if (newEx) {
            this.exercises[this.currentExerciseIndex] = newEx;
            this.renderExercise();
        }
    }

    startDurationClock() {
        this.durationInterval = setInterval(() => {
            this.durationSeconds++;
            const durationEl = document.getElementById('workout-duration-display');
            if (durationEl) {
                durationEl.textContent = FitnessTimer.formatTime(this.durationSeconds);
            }
        }, 1000);
    }

    get currentExercise() {
        return this.exercises[this.currentExerciseIndex] || this.exercises[0];
    }

    renderExercise() {
        const ex = this.currentExercise;
        if (!ex) return;

        // Update headers & progress
        const titleEl = document.getElementById('workout-title');
        if (titleEl) titleEl.textContent = this.workoutName;

        const exProgressText = document.getElementById('exercise-progress-text');
        if (exProgressText) {
            exProgressText.textContent = `Exercise ${this.currentExerciseIndex + 1} of ${this.exercises.length}`;
        }

        const totalPercent = Math.round((this.completedSets / Math.max(1, this.totalSetsTarget)) * 100);
        const progressPercentEl = document.getElementById('workout-progress-percent');
        if (progressPercentEl) progressPercentEl.textContent = `${totalPercent}%`;

        const progressBar = document.getElementById('workout-progress-bar');
        if (progressBar) progressBar.style.width = `${Math.min(100, Math.max(5, totalPercent))}%`;

        // Exercise info
        const selectEl = document.getElementById('exercise-select');
        if (selectEl) selectEl.value = ex.id;
        
        const nameEl = document.getElementById('exercise-name');
        if (nameEl) nameEl.textContent = ex.name;

        const muscleEl = document.getElementById('exercise-muscle');
        if (muscleEl) muscleEl.textContent = ex.muscle_group || ex.target_muscle;

        const equipEl = document.getElementById('exercise-equipment');
        if (equipEl) equipEl.textContent = ex.equipment_required || ex.equipment;

        const descEl = document.getElementById('exercise-desc');
        if (descEl) descEl.textContent = ex.description;

        const imgEl = document.getElementById('exercise-image');
        if (imgEl) {
            imgEl.src = ex.image;
            imgEl.alt = ex.name;
        }

        // Reset sets
        const container = document.getElementById('sets-container');
        if (container) {
            container.innerHTML = `
                <div id="no-sets-message" class="text-on-surface-variant text-center py-6">
                    No sets added yet.
                </div>
            `;
        }
    }

    addSetRow() {
        const container = document.getElementById('sets-container');
        if (!container) return;
        
        const noSets = document.getElementById('no-sets-message');
        if (noSets) noSets.style.display = 'none';

        const ex = this.currentExercise;
        const isBodyweight = ex && (ex.equipment_required === 'none' || ex.exercise_type === 'bodyweight' || ex.exercise_type === 'cardio');
        const setIndex = container.querySelectorAll('.set-row').length + 1;

        const row = document.createElement('div');
        row.className = 'set-row bg-surface-container-low p-4 rounded-xl flex items-center justify-between gap-4 animate-fade-in relative';
        
        row.innerHTML = `
            <div class="font-label-md text-on-surface-variant w-12 text-center set-number-label">
                SET ${setIndex}
            </div>
            
            <div class="flex-1 flex gap-4">
                <div class="flex flex-col items-center flex-1">
                    <label class="font-label-md text-xs text-on-surface-variant mb-1">REPS</label>
                    <input type="number" class="set-reps-input w-full text-center font-headline-md text-primary font-bold bg-surface-container rounded-lg px-2 py-1 outline-none" value="${ex.reps_recommended || 10}" min="1" max="500" oninput="window.workoutManager?.updateVolumeLive()">
                </div>
                
                ${isBodyweight ? '' : `
                <div class="flex flex-col items-center flex-1">
                    <label class="font-label-md text-xs text-on-surface-variant mb-1">WEIGHT</label>
                    <input type="number" class="set-weight-input w-full text-center font-headline-md text-on-surface font-bold bg-surface-container rounded-lg px-2 py-1 outline-none" value="40" min="0" step="0.5" oninput="window.workoutManager?.updateVolumeLive()">
                </div>
                <div class="flex flex-col items-center flex-1">
                    <label class="font-label-md text-xs text-on-surface-variant mb-1">VOL</label>
                    <div class="set-volume-display w-full text-center font-headline-md text-on-surface-variant font-bold px-2 py-1">0</div>
                </div>
                `}
            </div>

            <button onclick="window.workoutManager?.removeSetRow(this)" class="text-on-surface-variant hover:text-error transition-colors p-2 rounded-full hover:bg-surface-container">
                <span class="material-symbols-outlined text-lg">delete</span>
            </button>
        `;
        
        container.appendChild(row);
        this.updateVolumeLive();
    }

    removeSetRow(btn) {
        const row = btn.closest('.set-row');
        if (row) {
            row.remove();
            this.reindexSets();
            this.updateVolumeLive();
        }
    }

    reindexSets() {
        const container = document.getElementById('sets-container');
        if (!container) return;
        const rows = container.querySelectorAll('.set-row');
        rows.forEach((row, i) => {
            const label = row.querySelector('.set-number-label');
            if (label) label.textContent = `SET ${i + 1}`;
        });
        
        const noSets = document.getElementById('no-sets-message');
        if (noSets) {
            noSets.style.display = rows.length === 0 ? 'block' : 'none';
        }
    }

    updateVolumeLive() {
        const container = document.getElementById('sets-container');
        if (!container) return;
        
        let totalVolume = 0;
        let isAnyWeight = false;
        
        const rows = container.querySelectorAll('.set-row');
        rows.forEach(row => {
            const repsInput = row.querySelector('.set-reps-input');
            const weightInput = row.querySelector('.set-weight-input');
            const volumeDisplay = row.querySelector('.set-volume-display');
            
            const reps = parseInt(repsInput?.value) || 0;
            if (weightInput && volumeDisplay) {
                isAnyWeight = true;
                const weight = parseFloat(weightInput.value) || 0;
                const vol = reps * weight;
                volumeDisplay.textContent = Math.round(vol);
                totalVolume += vol;
            }
        });
        
        const liveVolContainer = document.getElementById('live-volume-container');
        const liveVolDisplay = document.getElementById('live-volume-display');
        
        if (liveVolContainer && liveVolDisplay) {
            if (isAnyWeight && totalVolume > 0) {
                liveVolContainer.classList.remove('hidden');
                liveVolDisplay.textContent = Math.round(totalVolume);
            } else {
                liveVolContainer.classList.add('hidden');
            }
        }
    }

    startWarmup() {
        this.state = 'warmup';
        const ex = this.currentExercise;
        const warmupDuration = ex.warmup_duration || 30;

        const warmupOverlay = document.getElementById('warmup-overlay');
        if (warmupOverlay) {
            warmupOverlay.classList.remove('hidden');
        }

        const timerDisplay = document.getElementById('warmup-timer-display');
        const timerBtn = document.getElementById('warmup-pause-btn');

        window.fitnessTimer.start(
            warmupDuration,
            (remaining, total) => {
                if (timerDisplay) timerDisplay.textContent = FitnessTimer.formatTime(remaining);
            },
            () => {
                this.endWarmup();
            }
        );

        if (timerBtn) {
            timerBtn.innerHTML = `<span class="material-symbols-outlined">pause</span> Pause`;
        }
    }

    toggleWarmup() {
        const isPaused = window.fitnessTimer.toggle();
        const timerBtn = document.getElementById('warmup-pause-btn');
        if (timerBtn) {
            timerBtn.innerHTML = isPaused 
                ? `<span class="material-symbols-outlined">play_arrow</span> Resume`
                : `<span class="material-symbols-outlined">pause</span> Pause`;
        }
    }

    skipWarmup() {
        window.fitnessTimer.skip();
    }

    endWarmup() {
        const warmupOverlay = document.getElementById('warmup-overlay');
        if (warmupOverlay) {
            warmupOverlay.classList.add('hidden');
        }
        this.state = 'active_set';
        showToast(`Warm-up complete! Start Set ${this.currentSetIndex}`, 'info');
    }

    async completeExercise() {
        const ex = this.currentExercise;
        const container = document.getElementById('sets-container');
        if (!container) return;

        const rows = container.querySelectorAll('.set-row');
        if (rows.length === 0) {
            alert("Please add at least one set.");
            return;
        }

        const isBodyweight = ex && (ex.equipment_required === 'none' || ex.exercise_type === 'bodyweight' || ex.exercise_type === 'cardio');
        
        let setsData = [];
        let exReps = 0;
        let exVolume = 0;

        for (let i = 0; i < rows.length; i++) {
            const row = rows[i];
            const repsInput = row.querySelector('.set-reps-input');
            const weightInput = row.querySelector('.set-weight-input');
            
            const reps = parseInt(repsInput?.value) || 0;
            if (reps <= 0) {
                alert("Please enter a valid number of reps for all sets.");
                return;
            }

            let weight = null;
            let volume = null;
            
            if (!isBodyweight) {
                weight = parseFloat(weightInput?.value);
                if (isNaN(weight) || weight < 0) {
                    alert("Please enter a valid weight for all sets.");
                    return;
                }
                volume = reps * weight;
                exVolume += volume;
            }

            exReps += reps;
            setsData.push({
                set_number: i + 1,
                reps: reps,
                weight: weight,
                volume: volume,
                rest_time: 60
            });
        }

        this.completedSets += setsData.length;
        this.totalReps += exReps;
        if (!isBodyweight) this.totalVolume += exVolume;

        // Post all sets for the exercise to server
        try {
            await fetch('/api/complete-exercise', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    exercise_name: ex.name,
                    sets: setsData
                })
            });
        } catch (e) {
            console.warn("Offline set logged locally", e);
        }

        // Proceed to rest timer
        this.startRestTimer(60);
    }

    startRestTimer(seconds = 60) {
        this.state = 'resting';
        const restOverlay = document.getElementById('rest-overlay');
        if (restOverlay) {
            restOverlay.classList.remove('hidden');
        }

        const timerDisplay = document.getElementById('rest-timer-display');
        const restLabel = document.getElementById('rest-label');
        const pauseBtn = document.getElementById('rest-pause-btn');

        if (restLabel) restLabel.textContent = "REST";
        if (pauseBtn) pauseBtn.innerHTML = `<span class="material-symbols-outlined">pause</span> Pause`;

        window.fitnessTimer.start(
            seconds,
            (remaining, total) => {
                if (timerDisplay) timerDisplay.textContent = FitnessTimer.formatTime(remaining);
            },
            () => {
                this.endRestTimer();
            }
        );
    }

    toggleRest() {
        const isPaused = window.fitnessTimer.toggle();
        const pauseBtn = document.getElementById('rest-pause-btn');
        if (pauseBtn) {
            pauseBtn.innerHTML = isPaused 
                ? `<span class="material-symbols-outlined">play_arrow</span> Resume`
                : `<span class="material-symbols-outlined">pause</span> Pause`;
        }
    }

    skipRest() {
        window.fitnessTimer.skip();
    }

    endRestTimer() {
        const restOverlay = document.getElementById('rest-overlay');
        if (restOverlay) {
            restOverlay.classList.add('hidden');
        }

        const ex = this.currentExercise;
        // Move to next exercise directly since all sets are done
        if (this.currentExerciseIndex + 1 < this.exercises.length) {
            this.currentExerciseIndex++;
            this.renderExercise();
            this.startWarmup();
        } else {
            // Finished entire workout!
            this.finishWorkout();
        }
    }

    async finishWorkout() {
        clearInterval(this.durationInterval);
        const durationMinutes = Math.max(1, Math.round(this.durationSeconds / 60));

        try {
            const res = await fetch('/api/complete-workout', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    workout_name: this.workoutName,
                    duration: durationMinutes,
                    total_sets: this.completedSets,
                    total_reps: this.totalReps,
                    total_volume: this.totalVolume
                })
            });
            const data = await res.json();
            window.location.href = `/workout-complete?exercises=${this.exercises.length}&sets=${this.completedSets}&reps=${this.totalReps}&volume=${Math.round(this.totalVolume)}&duration=${durationMinutes}&streak=${data.streak || 1}`;
        } catch (err) {
            console.error("Error saving workout completion", err);
            window.location.href = `/workout-complete?exercises=${this.exercises.length}&sets=${this.completedSets}&reps=${this.totalReps}&volume=${Math.round(this.totalVolume)}&duration=${durationMinutes}`;
        }
    }
}

document.addEventListener('DOMContentLoaded', () => {
    if (document.getElementById('workout-session-container')) {
        window.workoutManager = new WorkoutSessionManager();
    }
});
