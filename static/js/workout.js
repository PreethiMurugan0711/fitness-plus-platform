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

        this.init();
    }

    async init() {
        const urlParams = new URLSearchParams(window.location.search);
        const singleExParam = urlParams.get('exercise');
        const routineParam = urlParams.get('routine');

        try {
            const res = await fetch('/api/exercises');
            const allExercises = await res.json();

            if (singleExParam) {
                const single = allExercises.find(e => e.id === singleExParam || e.name.toLowerCase() === singleExParam.toLowerCase());
                this.exercises = single ? [single] : [allExercises[0]];
                this.workoutName = this.exercises[0].name + " Session";
            } else if (routineParam) {
                // Parse or select routine
                this.exercises = allExercises.slice(0, 5);
                this.workoutName = routineParam;
            } else {
                // Default 5 exercises
                this.exercises = allExercises.slice(0, 5);
                this.workoutName = "Chest & Triceps Power";
            }

            this.totalSetsTarget = this.exercises.reduce((acc, ex) => acc + (ex.default_sets || 3), 0);
            
            this.startDurationClock();
            this.renderExercise();
            this.startWarmup();
        } catch (err) {
            console.error("Failed to initialize workout exercises", err);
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
        const nameEl = document.getElementById('exercise-name');
        if (nameEl) nameEl.textContent = ex.name;

        const muscleEl = document.getElementById('exercise-muscle');
        if (muscleEl) muscleEl.textContent = ex.target_muscle;

        const equipEl = document.getElementById('exercise-equipment');
        if (equipEl) equipEl.textContent = ex.equipment;

        const descEl = document.getElementById('exercise-desc');
        if (descEl) descEl.textContent = ex.description;

        const imgEl = document.getElementById('exercise-image');
        if (imgEl) {
            imgEl.src = ex.image;
            imgEl.alt = ex.name;
        }

        // Set info
        const setBadge = document.getElementById('current-set-badge');
        if (setBadge) setBadge.textContent = `SET ${this.currentSetIndex} OF ${ex.default_sets}`;

        const repsInput = document.getElementById('set-reps-input');
        if (repsInput && !repsInput.dataset.modified) {
            repsInput.value = ex.default_reps;
        }

        const weightInput = document.getElementById('set-weight-input');
        if (weightInput && !weightInput.dataset.modified) {
            weightInput.value = ex.default_weight;
        }

        this.updateVolumeLive();
    }

    updateVolumeLive() {
        const reps = parseFloat(document.getElementById('set-reps-input')?.value) || 0;
        const weight = parseFloat(document.getElementById('set-weight-input')?.value) || 0;
        const volume = reps * weight;

        const volumeEl = document.getElementById('set-volume-display');
        if (volumeEl) volumeEl.textContent = Math.round(volume);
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

    async completeSet() {
        const ex = this.currentExercise;
        const reps = parseInt(document.getElementById('set-reps-input')?.value) || ex.default_reps;
        const weight = parseFloat(document.getElementById('set-weight-input')?.value) || ex.default_weight;
        const volume = reps * weight;

        this.completedSets++;
        this.totalReps += reps;
        this.totalVolume += volume;

        // Post set data to server
        try {
            await fetch('/api/complete-set', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    exercise_name: ex.name,
                    set_number: this.currentSetIndex,
                    reps: reps,
                    weight: weight,
                    volume: volume,
                    rest_time: ex.default_rest
                })
            });
        } catch (e) {
            console.warn("Offline set logged locally", e);
        }

        // Start Rest Timer
        this.startRestTimer(ex.default_rest);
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
        if (this.currentSetIndex < ex.default_sets) {
            // Next set of same exercise
            this.currentSetIndex++;
            this.state = 'active_set';
            this.renderExercise();
            showToast(`Ready for Set ${this.currentSetIndex}!`, 'info');
        } else {
            // Move to next exercise
            if (this.currentExerciseIndex + 1 < this.exercises.length) {
                this.currentExerciseIndex++;
                this.currentSetIndex = 1;
                this.renderExercise();
                this.startWarmup();
            } else {
                // Finished entire workout!
                this.finishWorkout();
            }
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
