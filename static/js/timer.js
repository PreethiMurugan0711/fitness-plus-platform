// FITNESS+ Modular Timer Engine (Warmup & Rest)

class FitnessTimer {
    constructor() {
        this.totalSeconds = 0;
        this.remainingSeconds = 0;
        this.interval = null;
        this.isPaused = false;
        this.isRunning = false;
        this.onTick = null;
        this.onComplete = null;
        this.audioContext = null;
    }

    initAudio() {
        try {
            if (!this.audioContext) {
                const AudioContext = window.AudioContext || window.webkitAudioContext;
                if (AudioContext) {
                    this.audioContext = new AudioContext();
                }
            }
            if (this.audioContext && this.audioContext.state === 'suspended') {
                this.audioContext.resume();
            }
        } catch (e) {
            console.log("Audio not allowed yet or unsupported");
        }
    }

    playBeep(freq = 880, duration = 0.15, type = 'sine') {
        try {
            this.initAudio();
            if (!this.audioContext) return;
            const osc = this.audioContext.createOscillator();
            const gain = this.audioContext.createGain();
            osc.type = type;
            osc.frequency.setValueAtTime(freq, this.audioContext.currentTime);
            gain.gain.setValueAtTime(0.3, this.audioContext.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, this.audioContext.currentTime + duration);
            osc.connect(gain);
            gain.connect(this.audioContext.destination);
            osc.start();
            osc.stop(this.audioContext.currentTime + duration);
        } catch (e) {
            // Audio ignore
        }
    }

    playSuccessChime() {
        try {
            this.playBeep(587.33, 0.12); // D5
            setTimeout(() => this.playBeep(880.00, 0.25), 130); // A5
        } catch (e) {}
    }

    start(seconds, onTick, onComplete) {
        this.stop();
        this.totalSeconds = Math.max(1, parseInt(seconds) || 30);
        this.remainingSeconds = this.totalSeconds;
        this.onTick = onTick;
        this.onComplete = onComplete;
        this.isPaused = false;
        this.isRunning = true;

        if (this.onTick) this.onTick(this.remainingSeconds, this.totalSeconds);

        this.interval = setInterval(() => {
            if (!this.isPaused) {
                this.remainingSeconds--;
                if (this.onTick) this.onTick(this.remainingSeconds, this.totalSeconds);

                // 3, 2, 1 countdown beeps
                if (this.remainingSeconds <= 3 && this.remainingSeconds > 0) {
                    this.playBeep(440, 0.1);
                }

                if (this.remainingSeconds <= 0) {
                    this.stop();
                    this.playSuccessChime();
                    if (this.onComplete) this.onComplete();
                }
            }
        }, 1000);
    }

    pause() {
        if (this.isRunning && !this.isPaused) {
            this.isPaused = true;
        }
    }

    resume() {
        if (this.isRunning && this.isPaused) {
            this.isPaused = false;
        }
    }

    toggle() {
        if (this.isPaused) {
            this.resume();
            return false; // is not paused
        } else {
            this.pause();
            return true; // is paused
        }
    }

    skip() {
        if (this.isRunning) {
            this.stop();
            if (this.onComplete) this.onComplete();
        }
    }

    reset(newSeconds = null) {
        const secs = newSeconds !== null ? newSeconds : this.totalSeconds;
        this.start(secs, this.onTick, this.onComplete);
    }

    stop() {
        if (this.interval) {
            clearInterval(this.interval);
            this.interval = null;
        }
        this.isRunning = false;
        this.isPaused = false;
    }

    static formatTime(seconds) {
        const s = Math.max(0, parseInt(seconds) || 0);
        const mins = Math.floor(s / 60);
        const remSecs = s % 60;
        return `${mins.toString().padStart(2, '0')}:${remSecs.toString().padStart(2, '0')}`;
    }
}

// Global instance
window.fitnessTimer = new FitnessTimer();
