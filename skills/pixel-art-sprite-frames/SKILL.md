---
name: pixel-art-sprite-frames
description: >-
  Pixel art sprite frames, verified frame by frame. Use when producing or checking sprite animation frames for a pixel-art game: integer-multiple scaling only, never scale a source twice, verify each actual frame file visually against measured geometry before claiming it checked, and hold the project pixel rules for margins and source resolution.
---

# Pixel Art Sprite Frames

## Verify each frame before you claim it

- Inspect the actual image file for each frame in this conversation before you describe it as checked or verified.

- Name the frame and the numbers you measured for it, such as its height in pixels, its bounding box and its foot line, when you report a check.

- List any frame you have only read about in text as not yet seen, and do not count it toward the finished total.

- Keep the finished count as seen frames only, and show done, pending and failed frames separately for the batch.

## Measure the pixels instead of trusting an impression

- Judge pose, facing direction and colour from measured geometry and sampled pixel values, not from a visual impression.

- Compare the weapon column with the body column to decide whether a pose is a windup or a swing.

- Sample the pixels behind a colour claim and compare them with the project threshold before you call a colour forbidden or glowing.

- Treat a visual model reading that contradicts the measured geometry as the weaker evidence, and say which measurement decided the call.

## Build frames to the pixel rules

- Scale by integer multiples only, and never scale a source image a second time.

- Draw each sprite type at its own integer height, and size a character by its foot to head pixel count, not by its share of the frame.

- Keep source pixels at least twice the target height, and keep a margin of at least 6 percent on each side of the canvas.

- When the pose and size are right but the margin is short, paste the image unchanged onto a same colour background instead of rescaling it.

- The numeric values in this section (the 6 percent margin, the two-times source resolution) are one project’s settings, kept as a worked example; set your own numbers to your project’s grid and keep them consistent across frames.

- Give each animation state one hitbox from its widest frame plus 2 pixels of margin, and include head, torso and legs only.

- Share one cropping baseline and one foot line across every frame in a walk or animation group, and never centre frames one by one.

- Fill every seam row left by a segmented displacement, and leave no empty row in the finished frame.

- Keep the frame rate and the judgment windows in seconds fixed for the set, and align them only at the key nodes the project defines.

## Plan batches inside the generation cap

- Plan each message batch to fit the per message image cap you observed in this session, and confirm the cap before you promise a larger batch.

- Generate one animation state at a time, and stop the batch when the cap is reached instead of starting the next state in the same message.

- Prepare a short starter for a fresh conversation when the current conversation grows long or the quota is spent, and carry the locked spec by file reference rather than rederiving it.

- Open a new side conversation for the next batch when the main chat cannot be cleared, and start it from the starter text.

## Stop retrying a generator wall

- Stop after two retries that repeat the same prompt and the same defect, and do not spend more quota on the same wording.

- Switch the work split after a wall, such as writing a landable spec for the reviewer to generate or redraw, or handing a small landing fix to the reviewer.

- Record the wall, the defect and the new split in the handover, so the next conversation does not restart the same retries.


## Alternatives for better results

- Ask the reviewer to check a frame against the filed spec before you treat it as finished, when a measurement is close to a threshold.

- Split a large enemy set into one type at a time, so a cap or a quota stop leaves one finished type instead of several half finished types.

- Keep the locked sizes and palettes in the project files, and read them from there instead of recalling them from conversation.
