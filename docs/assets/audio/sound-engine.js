/* Original procedural RPG sound engine. No bundled or sampled music.
 * Call PQAudio.unlock() from a click/tap before requesting playback.
 */
(() => {
  "use strict";
  const AudioContextClass = window.AudioContext || window.webkitAudioContext;
  let context = null;
  let master = null;
  let muted = false;
  let unlocked = false;
  const active = new Set();
  let musicTimer = null;
  let musicStep = 0;

  function ensure() {
    if (!AudioContextClass) return null;
    if (!context) {
      context = new AudioContextClass();
      master = context.createGain();
      master.gain.value = muted ? 0 : 0.22;
      master.connect(context.destination);
    }
    return context;
  }
  function track(node) {
    active.add(node);
    node.addEventListener?.("ended", () => active.delete(node), { once: true });
    return node;
  }
  function tone(frequency, duration, options = {}) {
    const ctx = ensure();
    if (!ctx || !unlocked) return false;
    const oscillator = ctx.createOscillator();
    const gain = ctx.createGain();
    const start = ctx.currentTime;
    oscillator.type = options.wave || "sine";
    oscillator.frequency.setValueAtTime(Math.max(30, frequency), start);
    if (options.endFrequency) {
      oscillator.frequency.exponentialRampToValueAtTime(
        Math.max(30, options.endFrequency), start + duration
      );
    }
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.exponentialRampToValueAtTime(options.volume || 0.16, start + 0.015);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    oscillator.connect(gain);
    gain.connect(master);
    oscillator.start(start);
    oscillator.stop(start + duration + 0.02);
    track(oscillator);
    return true;
  }
  function sequence(notes, gap = 0.12) {
    const ctx = ensure();
    if (!ctx || !unlocked) return false;
    notes.forEach((note, index) => {
      window.setTimeout(() => tone(note[0], note[1], { wave: note[2] || "triangle" }), index * gap * 1000);
    });
    return true;
  }
  const api = {
    async unlock() {
      const ctx = ensure();
      if (!ctx) return false;
      await ctx.resume();
      unlocked = true;
      return true;
    },
    setVolume(value) {
      const ctx = ensure();
      if (!ctx) return;
      master.gain.setTargetAtTime(muted ? 0 : Math.max(0, Math.min(1, value)), ctx.currentTime, 0.04);
    },
    mute(value = !muted) {
      muted = Boolean(value);
      if (master && context) master.gain.setTargetAtTime(muted ? 0 : 0.22, context.currentTime, 0.04);
      return muted;
    },
    ui() { return sequence([[660, .055], [880, .07]], .065); },
    hit() { return tone(115, .13, { wave: "sawtooth", endFrequency: 55, volume: .2 }); },
    critical() { return sequence([[220, .08, "sawtooth"], [440, .08, "square"], [880, .16, "triangle"]], .075); },
    heal() { return sequence([[523, .13], [659, .13], [784, .2]], .11); },
    levelUp() { return sequence([[392, .12], [523, .12], [659, .12], [784, .28]], .13); },
    quest() { return sequence([[587, .1], [740, .1], [880, .22]], .1); },
    music() {
      const ctx = ensure();
      if (!ctx || !unlocked) return false;
      if (musicTimer !== null) return true;
      // Original four-bar modal loop, synthesized from short oscillator notes.
      const phrase = [220, 261.63, 329.63, 293.66, 196, 246.94, 293.66, 261.63];
      musicTimer = window.setInterval(() => {
        if (!muted) tone(phrase[musicStep % phrase.length], .42, { wave: "triangle", volume: .045 });
        musicStep += 1;
      }, 440);
      return true;
    },
    stopMusic() {
      if (musicTimer !== null) window.clearInterval(musicTimer);
      musicTimer = null;
    },
    ambient() {
      const ctx = ensure();
      if (!ctx || !unlocked) return false;
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = 55;
      gain.gain.value = .018;
      osc.connect(gain); gain.connect(master); osc.start();
      active.add(osc);
      return true;
    },
    stopAll() {
      api.stopMusic();
      for (const node of active) { try { node.stop(); } catch (_) {} }
      active.clear();
    }
  };
  window.PQAudio = Object.freeze(api);
  // Browsers require a user gesture. Unlock on the first pointer interaction,
  // then provide a quiet UI tick for buttons without coupling to game logic.
  document.addEventListener("pointerdown", () => { api.unlock(); }, { once: true });
  document.addEventListener("click", event => {
    if (event.target && event.target.closest && event.target.closest("button") && unlocked) api.ui();
  }, true);
})();
