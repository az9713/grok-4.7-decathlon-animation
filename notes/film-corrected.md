# Corrected decathlon film

Output in this repository: `film-corrected.mp4`

The original source film is unchanged and is not included here. The corrected film is 152.000 s, 1280x536, 24 fps, 3648 frames, with the source AAC stereo audio copied through (mean volume matches the source). Replacement shots were re-rendered from the film's Blender scenes, graded to the finished look, and spliced back at the same film times. Those replacements are softer than the source because they were rendered at 640x268 and scaled up. The plastic character look was left alone.

The file committed here is a compressed H.264+AAC copy of that corrected film, kept under GitHub's 50 MB warning size. Duration, frame size, frame rate, and audio are kept.

## Fixes

- **0:03.6–0:06.4 kneel — fully done.** The stride breaks, one knee drops, then the other, and both hands come down onto the track to take the weight.
- **0:11.2–0:13.6 start — fully done.** The athletes rise from the marks crouch into set, hold set through the gun, then drive out of the blocks.
- **0:30.2–0:31.2 long jump — fully done.** Flight stays continuous with the legs extended and the heels leading. The heels meet the sand while the hips are still up; the sit comes after that contact.
- **0:36.8–0:43.5 shot — fully done.** The shot stays in the throwing hand through the turn, leaves once, flies, and lands on the grass. On the sampled hold frames the support hand stays off the circle.
- **0:49.2–0:55.2 high jump — checked, left unchanged.** Source frames already show the run and takeoff on the runway in front of the bar, the mat beyond the bar, the hips over the bar before the legs drop, and a landing on the back on the mat. The visual card's "mat between athlete and bar" reading does not match those frames or the scene geometry. No new high-jump animation was made.
- **1:08.8–1:10.2 collapse — fully done.** The stride breaks, the knees drop, then the hands catch the track.
- **1:26.6–1:31.2 discus — fully done.** The discus stays in the throwing hand through the turn, is released, flies, and lands on the grass before the flag.
- **1:40.0–1:50.4 vault — done, with limits.** The failed attempt keeps the hands on the pole through the swing, then releases; the pole falls and lies on the mat beside the athlete. The successful plant seats the tip in a vault box. Clearance does not hang from the bar. The pole is released after clearance and is lying on the mat at the landing. Limits: a closed two-hand wrap is not readable on every grip frame at this resolution, the failed-vault pole reads thin, and the falling pole is not clear on every descent frame.
- **1:55.8–1:59.6 javelin — follow-through re-rendered.** The earlier corrected film still showed both feet off the ground at 116.4 s, after release. The follow-through was rendered again so the front foot stays on the runway through release and the rear foot steps through. Extracted frames: at 116.0 both feet are down with the javelin drawn back; at 116.2 the front foot is planted as the javelin leaves and the rear foot is coming through; at 116.4 the front sole is on the track and the rear foot is off the ground in the step-through; at 116.6 the landing foot is on the track. The flight still pitches tip-down, and the stuck landing is unchanged. Other shots were left as in the previous corrected film.
- **2:18.4–2:19.5 fall after the win — fully done.** The knees buckle while the feet are still down, then the hips and back go to the track.
- **2:22.2–2:26.2 help-up — limited.** The rival's feet stay planted and the hands stay in contact through the rise. A finger wrap is not readable; the clasp reads as hands meeting.

## Not changed

- Hurdles, the medal portrait, and the rainy overlay were left as in the source.
- The box previz edits in the edit list were not applied. This output is the film only.
