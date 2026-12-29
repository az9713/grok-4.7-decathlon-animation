# Grok 4.7 decathlon animation

This repository publishes the corrected cut of **The Last Chance**, a 2 minute 32 second decathlon film made with code. An athlete who lost the gold by one step, four years ago, gets one more chance. The original film was reviewed for anatomy and physics faults. Replacement shots were re-rendered from the film's Blender scenes and spliced back at the same times. The original source film is not in this repository and was not modified.

The published video is a compressed copy of that corrected film: 152 seconds, 1280×536, 24 fps, H.264 video and AAC stereo audio, 39.7 MB.

## Watch the corrected film

GitHub README pages do not reliably play a committed MP4 inline. Use the direct link if the player below does not start.

**Direct link:** [film-corrected.mp4](https://raw.githubusercontent.com/az9713/grok-4.7-decathlon-animation/main/film-corrected.mp4)

The same file on GitHub: [film-corrected.mp4](https://github.com/az9713/grok-4.7-decathlon-animation/blob/main/film-corrected.mp4)

<video controls playsinline preload="metadata" width="100%" src="https://raw.githubusercontent.com/az9713/grok-4.7-decathlon-animation/main/film-corrected.mp4">
  <a href="https://raw.githubusercontent.com/az9713/grok-4.7-decathlon-animation/main/film-corrected.mp4">Download film-corrected.mp4</a>
</video>

## What changed

Replacement shots are softer than the surrounding source picture because they were rendered at 640×268 and scaled up. The plastic character look was left alone. High jump was checked against the source frames and left unchanged. Vault grip and the help-up clasp are only partly readable at this resolution. The box previz clip was reviewed and not edited.

Full records:

- [Fault list with timestamps](notes/animation-edit-list.md)
- [Visual cards](notes/animation-edit-visuals.md)
- [How each fault was fixed or left unchanged](notes/film-corrected.md)

## Faults in the original film, and what the corrected film does

Times are original-film timestamps.

### 0:03.6–0:06.4 — Run snaps into a kneel

**Fault.** At 0:03.6 and 0:03.8 the athlete is still in a running stride. By 0:04.0 both knees are already on the track, the torso is upright, and the hands hang beside the thighs. That unbraced kneel holds through 0:06.4.

**Fix.** Fully done. The stride breaks, one knee drops, then the other, and both hands come down onto the track to take the weight.

![Kneel snap](media/00m03.6-kneel-snap.jpg)

### 0:11.2–0:13.6 — Start leaves from the marks crouch

**Fault.** From 0:11.2 through 0:13.2 all five athletes stay in a low marks crouch. At 0:13.4–0:13.6 they are already driving out of the blocks. No set pose appears.

**Fix.** Fully done. The athletes rise from the marks crouch into set, hold set through the gun, then drive out of the blocks.

![Start with no set](media/00m11.2-start-no-set.jpg)

### 0:30.2–0:31.2 — Seated flight, then a seated landing

**Fault.** At 0:30.2 and 0:30.4 the body folds into a seated pose. By 0:31.0 the body is already sitting, and the sand sprays from the legs and hips instead of from a heel-first landing.

**Fix.** Fully done. Flight stays continuous with the legs extended and the heels leading. The heels meet the sand while the hips are still up; the sit comes after that contact.

![Long jump seated landing](media/00m30.2-long-jump-seated.jpg)

### 0:36.8–0:43.5 — Shot leaves the neck, vanishes, then reappears

**Fault.** At 0:36.8 the shot is held at the neck. From 0:38.2 through 0:39.7 the shot is not in the hand. At 0:40.0 the shot is back in or just above the raised hand. From 0:40.3 through 0:43.5 the shot is gone again, with no flight and no landing.

**Fix.** Fully done. The shot stays in the throwing hand through the turn, leaves once, flies, and lands on the grass. On the sampled hold frames the support hand stays off the circle.

![Shot vanishes](media/00m36.8-shot-vanishes.jpg)

### 0:49.2–0:55.2 — High jump takeoff, clearance, and landing

**Fault recorded.** The edit list says that at 0:50.8 and 0:51.0 the landing mat sits between the athlete and the bar, and that the takeoff is on the landing side of the bar. It also asks for the arch at 0:52.2–0:52.5 to be retimed so the hips clear the bar before the legs drop, while keeping the back landing on the mat at 0:54.6–0:55.2.

**What was done.** Checked, and left unchanged. Source frames already show the run and takeoff on the runway in front of the bar, the mat beyond the bar, the hips over the bar before the legs drop, and a landing on the back on the mat. The visual card's "mat between athlete and bar" reading does not match those frames or the scene geometry. No new high-jump animation was made.

![High jump wrong-side card](media/00m49.2-high-jump-wrong-side.jpg)

![High jump clearance card](media/00m52.2-high-jump-clearance.jpg)

### 1:08.8–1:10.2 — 400 m collapse

**Fault.** At 1:08.4 the athlete is still running. At 1:09.0 the stride is breaking and the torso is bent. By 1:09.8 both hands and both knees are on the track. The collapse is present; the order of contact needed to be explicit.

**Fix.** Fully done. The stride breaks, the knees drop, then the hands catch the track.

![400 m collapse](media/01m08.8-400m-collapse.jpg)

### 1:26.6–1:31.2 — Discus never appears

**Fault.** At 1:26.6 both hands are on the head and the discus is in neither hand. Through the spin, the release at 1:29.6, and the follow-through at 1:30.4–1:31.2, the discus is not in the hand and not in flight. The white flag at 1:32.8 marks a fair throw that the picture never shows.

**Fix.** Fully done. The discus stays in the throwing hand through the turn, is released, flies, and lands on the grass before the flag.

![Discus missing](media/01m26.6-discus-missing.jpg)

### 1:40.0–1:50.4 — Pole vault grip, plant, clearance, and bar hang

**Faults.**

- **1:40.0–1:42.4.** The failed vault has no clear grip. At 1:40.6 the pole is angled away and the hands are free. By 1:41.8–1:42.4 the athlete is on the mat and the pole is lying beside him, with the pole's own fall not shown.
- **1:44.2–1:45.4.** The successful plant seats the tip on the flat ground at the edge of the landing mat. No vault box is visible.
- **1:46.9–1:50.4.** Clearance becomes a flop with free hands and no pole, then a hang from the bar at 1:48.4–1:48.6, then a fall onto the mat.

**Fix, with limits.** The failed attempt keeps the hands on the pole through the swing, then releases; the pole falls and lies on the mat beside the athlete. The successful plant seats the tip in a vault box. Clearance does not hang from the bar. The pole is released after clearance and is lying on the mat at the landing. Limits: a closed two-hand wrap is not readable on every grip frame at this resolution, the failed-vault pole reads thin, and the falling pole is not clear on every descent frame.

![Vault no grip](media/01m40.0-vault-no-grip.jpg)

![Pole plant with no box](media/01m44.2-pole-plant-no-box.jpg)

![Vault bar hang](media/01m46.9-vault-bar-hang.jpg)

### 1:55.8–1:59.6 — Javelin follow-through and flight

**Faults.**

- **1:55.8–1:56.4.** The edit list cites both feet leaving the ground at 1:56.4 after the javelin has left the hand. The visual card notes that the extracted frame shows the javelin already gone with both feet still on the track.
- **1:57.0–1:59.6.** From 1:57.0 to 1:58.4 the javelin flies tip-first. At 1:59.2 and 1:59.6 it is still high against the sky and nearly horizontal. The tip-down landing is not shown.

**Fix.** The follow-through was re-rendered so the front foot stays on the runway through release and the rear foot steps through. Extracted frames: at 1:56.0 both feet are down with the javelin drawn back; at 1:56.2 the front foot is planted as the javelin leaves and the rear foot is coming through; at 1:56.4 the front sole is on the track and the rear foot is off the ground in the step-through; at 1:56.6 the landing foot is on the track. The flight still pitches tip-down, and the stuck landing is unchanged.

![Javelin feet](media/01m55.8-javelin-feet.jpg)

![Javelin flight](media/01m57.0-javelin-flight.jpg)

Corrected follow-through at 1:56.4, not a fault card: the front sole is on the track and the rear foot is stepping through.

![Corrected javelin follow-through at 1:56.4](media/javelin-116.4.jpg)

### 2:18.4–2:19.5 — Fall after the win

**Fault.** At 2:18.4 the athlete is standing. At 2:19.2 the body is tipping backward with the feet still on the track. By 2:19.5 he is on his back. The fall is present; the legs needed to give way first.

**Fix.** Fully done. The knees buckle while the feet are still down, then the hips and back go to the track.

![Fall after the win](media/02m18.4-fall-after-win.jpg)

### 2:22.2–2:26.2 — Help up

**Fault.** At 2:23.4 the hands are clasped and the rival's feet are planted. The clasp can still read as the hands merely meeting.

**Fix, limited.** The rival's feet stay planted and the hands stay in contact through the rise. A finger wrap is not readable; the clasp reads as hands meeting.

![Help up](media/02m22.2-help-up.jpg)

## Checked stretches left as in the source

These were reviewed and were not treated as faults:

- **0:15.5–0:19.4 sprint form.** Flight phase, plant, and arm swing stay within a normal sprint stride.
- **1:00.5 400 m running.** Planted support foot and raised trail foot.
- **1:11–1:23 hurdles.** Sampled clearances show the lead leg over the hurdle and the trail leg coming through. Left unchanged.
- **2:04.5 and 2:14.5 1500 m running.** Planted support and raised trail foot. The rainy past-self overlay at about 2:08–2:11 is a story device and was left as is.
- **2:27.5–2:32.0 medal portrait.** The gold medal hangs from a ribbon on the chest. The pose is static. Left unchanged.

![Sprint form](media/00m15.5-sprint-form.jpg)

![400 m running](media/01m00.5-400m-running.jpg)

![Hurdles clearance](media/01m13.8-hurdles-clearance.jpg)

![1500 m running](media/02m04.5-1500m-running.jpg)

![Medal portrait](media/02m27.5-medal-portrait.jpg)

## Box previz faults — recorded, not applied

The box previz clip is a separate 15-second grey-box take. It is not the film, and it is not included here. These faults were found. **Those box edits were not applied to the film, and the box clip itself was not edited.**

### About 0:05–0:08 — Stair does not meet the floor

Through the doorway and on the climb, the stair starts above the floor. The block figure stands on the floor beside the lowest steps, then later stands on the upper landing. A stair that does not reach the floor has no first step to stand on.

![Stair gap](media/box-00m05-stair-gap.jpg)

### About 0:10–0:12 — Blade overlaps the figure

At about 0:10 and 0:12 a teal blade crosses the block figure on the balcony. At about 0:11 the blade is beside the figure. A solid blade cannot occupy the same space as the figure.

![Blade overlap](media/box-00m10-blade-overlap.jpg)

## Limits

- High jump was checked and left unchanged.
- Vault grip and the help-up clasp are only partly readable.
- Replacement shots are softer than the source picture.
- Box previz was not edited.
- The plastic character look was left alone.
- This repository holds the corrected film, the fault record, the visual cards, and the correction sources under `code/`. It does not include the original source film or the box previz clip.
- The correction working copy was recovered from the recorded edits. `code/film.py` and `code/rig.py` are the corrected sources. `code/grade.py`, `code/splice.py`, and `code/render_windows.sh` are the grade, splice, and re-render scripts used for the replacement shots. `stage.py`, `titles.py`, and `finish.sh` are the unchanged animation sources used with them.

## Credits

The source film is **The Last Chance**, a code-rendered decathlon short. Motion reference: AthleticsPose, CC BY-NC-SA 4.0. Human model: MakeHuman, CC0.
