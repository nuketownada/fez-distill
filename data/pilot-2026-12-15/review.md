# Review of pilot-2026-12-15

Every answer the verdict saw, kept or turned down. For each: is it what the player asked for? Mark it right, wrong or unsure on the line provided; a wrong one marked kept is the verdict letting a mistake through. What FEZ played is described as the code describes it now, which for runs before 15 Dec 2026 is more than the verdict saw (it was not shown what the code set as it played).

## 1. script 0, line 1: kept

> Start with a low A2 drone—soft, dark, almost a sine wave—and let it sustain without me playing anything.

Started a soft, dark A2 drone with an almost-sine tone, held open continuously.
```
reg RUN 0
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
```

What FEZ played:

    Pulsers running: none.
    Main voice: no notes in 32 seconds.
    Set by the code as it played, as they ended: CUTOFF 12000 to 6500, CXBLEND 0 to 1200, LPG 0 to 32767, PITCH 15360 to 11520.

The verdict: The patch auto-runs block 0, tunes a nearly sine A2 with a dark cutoff, and holds the lowpass gate fully open for a sustained drone without needing any played notes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
```

</details>

## 2. script 0, line 2: kept

> Let it drift very slowly: the brightness and a little bit of grit should wander on their own, with no obvious rhythm.

I’ve set the filter brightness and a touch of wavefolding grit to wander independently with a very slow Lorenz attractor.
```
reg LZRATE 2200
route LZX CUTOFF 4500
route LZZ FOLD 3500
```

What FEZ played:

    Pulsers running: none.
    Main voice: no notes in 32 seconds.
    Routes: LZX to CUTOFF +4500, LZZ to FOLD +3500.
    Settings changed: LZRATE 8000 to 2200.

The verdict: The slowed Lorenz attractor makes the brightness and a subtle amount of grit wander irregularly with no rhythmic pulse, while the held-open A2 drone continues unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
desc 
listen 
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11520
reg CUTOFF 6500
reg CXBLEND 1200
reg LPG 32767
ca 30 10836 0 4
lz 8000 15291 4
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
```

</details>

## 3. script 0, line 3: kept

> Send it into a long tape echo, around seven seconds, with dark repeats that waver in pitch and take ages to die away.

Added a seven-second tape echo with dark, pitch-wavering repeats that take ages to fade.
```
reg DLYTIME 19000
reg DLYFB 30000
reg DLYMIX 14000
reg DLYLP 10000
reg DLYWOB 4000
```

What FEZ played:

    Pulsers running: none.
    Main voice: no notes in 32 seconds.
    Routes: LZX to CUTOFF +4500, LZZ to FOLD +3500.
    Settings changed: DLYFB 0 to 30000, DLYLP 29165 to 10000, DLYMIX 0 to 14000, DLYTIME 814 to 19000, DLYWOB 0 to 4000.

The verdict: The roughly seven-second delay, high feedback, dark loop filtering, and tape wobble create long-lasting, pitch-wavering echoes while leaving the existing drone unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
desc 
listen 
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11520
reg CUTOFF 6500
reg CXBLEND 1200
reg LPG 32767
route LZX CUTOFF 4500
route LZZ FOLD 3500
ca 30 10836 0 4
lz 2200 15291 4
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
```

</details>

## 4. script 0, line 4: kept

> Now give it a huge, soft room reverb, really wide in the headphones, and make the space louder than the dry drone.

Added a huge, soft Fezverb hall with full stereo width, and made the reverb dominate the dry drone.
```
reg SPRTYPE 32767
reg SPRDEC 30000
reg SPRTONE 30000
reg SPRWID 32767
reg SPRMIX 30000
```

What FEZ played:

    Pulsers running: none.
    Main voice: no notes in 32 seconds.
    Routes: LZX to CUTOFF +4500, LZZ to FOLD +3500.
    Settings changed: SPRDEC 16000 to 30000, SPRMIX 0 to 30000, SPRTONE 16384 to 30000, SPRTYPE 0 to 32767, SPRWID 0 to 32767.

The verdict: The changes select Fezverb with a long decay, large room size, full stereo width and a high wet level, creating a huge, soft, wide space that dominates the unchanged dry drone.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
desc 
listen 
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11520
reg CUTOFF 6500
reg CXBLEND 1200
reg LPG 32767
reg DLYTIME 19000
reg DLYFB 30000
reg DLYMIX 14000
reg DLYLP 10000
reg DLYWOB 4000
route LZX CUTOFF 4500
route LZZ FOLD 3500
ca 30 10836 0 4
lz 2200 15291 4
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
```

</details>

## 5. script 0, line 5: kept

> Once in a while, add a distant, glassy bell from A minor pentatonic, a couple of octaves up, with long silences between the notes.

Added distant, glassy A-minor-pentatonic bells two octaves up, sounding sparsely over the drone with long reverberant tails.
```
pulser 1 on 1 rate 24
reg REL 29000
reg MDRES 8000
reg BP1 2
route ENV MDLVL 11000
block 1
> \ rare glassy bells, A minor pentatonic above the drone
> 12 P 1 JZ
> 5 RND 0x12 SCALE A4 + MDPITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P1 at 24 a minute.
    Main voice: no notes in 32 seconds.
    Routes: LZX to CUTOFF +4500, LZZ to FOLD +3500, ENV to MDLVL +11000.
    Settings changed: BP1 0 to 2, MDRES 0 to 8000, PRATE1 120 to 24, REL 9000 to 29000.

The verdict: The bells use A minor pentatonic from A4—two octaves above the A2 drone—through the quiet, enveloped mod voice and existing effects, and a 12% chance every 2.5 seconds averages one bell every 21 seconds, so 32 seconds without a main-voice note is plausible rather than a fault.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
desc 
listen 
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11520
reg CUTOFF 6500
reg CXBLEND 1200
reg LPG 32767
reg DLYTIME 19000
reg DLYFB 30000
reg DLYMIX 14000
reg DLYLP 10000
reg DLYWOB 4000
reg SPRMIX 30000
reg SPRDEC 30000
reg SPRWID 32767
reg SPRTONE 30000
reg SPRTYPE 32767
route LZX CUTOFF 4500
route LZZ FOLD 3500
ca 30 10836 0 4
lz 2200 15291 4
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
```

</details>

## 6. script 0, line 6: kept

> Beautiful—keep those bells sparse, and feed each one gently into the echo so the old layers stay audible instead of getting buried.

Kept the bells sparse and softened their feed into the echo so the older layers remain audible.
```
reg DLYIN 18000
```

What FEZ played:

    Pulsers running: P1 at 24 a minute.
    Main voice: no notes in 32 seconds.
    Routes: LZX to CUTOFF +4500, LZZ to FOLD +3500, ENV to MDLVL +11000.
    Settings changed: DLYIN 32767 to 18000.

The verdict: Lowering DLYIN to 18000 gently feeds new bells into the echo while preserving the existing layers and sparse timing; a note-free 32-second stretch is plausible with the unchanged 12% chance per pulse.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name (blank)
desc 
listen 
level 16384
pulser 0 on 0 rate 120
pulser 1 on 1 rate 24
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11520
reg CUTOFF 6500
reg REL 29000
reg CXBLEND 1200
reg LPG 32767
reg MDRES 8000
reg DLYTIME 19000
reg DLYFB 30000
reg DLYMIX 14000
reg DLYLP 10000
reg DLYWOB 4000
reg SPRMIX 30000
reg SPRDEC 30000
reg SPRWID 32767
reg SPRTONE 30000
reg SPRTYPE 32767
reg BP1 2
route LZX CUTOFF 4500
route LZZ FOLD 3500
route ENV MDLVL 11000
ca 30 10836 0 4
lz 2200 15291 4
block 0
> \ soft dark A2 drone, held open
> A2 PITCH !
> 32767 LPG !
> 1200 CXBLEND !
> 6500 CUTOFF !
block 1
> \ rare glassy bells, A minor pentatonic above the drone
> 12 P 1 JZ
> 5 RND 0x12 SCALE A4 + MDPITCH !
> 1 GATE !
> 1 L
```

</details>

## 7. script 1, line 1: kept

> Pull those fast glassy pings way back and bring the cell melody forward, with just a little sparkle left behind it.

Pushed the glassy grain pings into the background, brought the cellular melody forward, and left a soft sparkle behind it.
```
reg MIXCX 24576
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
```

What FEZ played:

    Pulsers running: P0 at 290 a minute, P3 at 20 a minute.
    Main voice: 18 notes in 32 seconds, from C3 to F5; first notes C3 D#3 F3 F3 C3 C3 A#3 A#3 C5 G4 C5 C5; most played C5 x5, F3 x4, C3 x3, A#3 x2, F5 x2, D#3 x1, G4 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: GLVL0 4288 to 1200, GLVL1 28672 to 6000, GLVL2 20480 to 4500, GLVL3 24256 to 5500, MIXCX 12288 to 24576.
    Set by the code as it played, as they ended: S0 7 to 10, S1 12288 to 13568.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The grain pings are reduced to faint background levels without disappearing, while doubling MIXCX brings the cellular-automaton melody clearly forward.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 290
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 14085
reg CUTOFF 24288
reg ATK 9541
reg REL 25256
reg LFORATE 6258
reg MIXCX 12288
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 7
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 16753
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 4288
reg GLVL1 28672
reg GLVL2 20480
reg GLVL3 24256
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 11601 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): a note from colour 10 above C3 or F3, then one grain jumps to a new place
> CTR @ S0 @ AND 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): the root of the notes is C3 or F3, an even chance
> C3 F3 50 P ? S1 !
```

</details>

## 8. script 1, line 2: kept

> Keep the melody in C minor pentatonic and stay rooted on C—no more wandering between C and F.

The melody now stays rooted on C in minor pentatonic, with no more shifts to F.
```
reg S1 12288
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

What FEZ played:

    Pulsers running: P0 at 290 a minute, P3 at 20 a minute.
    Main voice: 19 notes in 32 seconds, from C3 to A#3; first notes C3 C3 F3 C3 A#3 A#3 A#3 A#3 C3 C3 C3 C3; most played C3 x10, A#3 x8, F3 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: S1 13568 to 12288.
    Set by the code as it played, as they ended: S0 10 to 4.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The root is now fixed at C3, and the observed C3, F3, and A#3 (B♭3) notes all belong to C minor pentatonic, with the rest of the patch unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 290
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 13568
reg CUTOFF 24288
reg ATK 9541
reg REL 25256
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 10
reg S1 13568
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 4510
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 52176 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): a note from colour 10 above C3 or F3, then one grain jumps to a new place
> CTR @ S0 @ AND 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): the root of the notes is C3 or F3, an even chance
> C3 F3 50 P ? S1 !
```

</details>

## 9. script 1, line 3: kept

> Now let the pattern of living cells choose the notes as well as the timing, roaming across about two octaves but always landing on those five notes.

The live-cell pattern now picks notes across two octaves of the same minor pentatonic, while cell births still set the timing.
```
block 1
> \ a cell is born (pulser 1): the living cells pick a colour 10 note across two octaves, then one grain jumps
> CAROW @ 10 MOD 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
```

What FEZ played:

    Pulsers running: P0 at 290 a minute, P3 at 20 a minute.
    Main voice: 20 notes in 32 seconds, from D#3 to A#4; first notes D#3 C4 D#3 D#3 A#4 D#3 C4 C4 C4 F4 D#3 C4; most played D#3 x9, C4 x6, A#4 x3, F4 x2.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The living-cell row now selects colour-10 scale degrees 0–9, so cell births still control timing while the notes stay in C minor pentatonic across roughly two octaves, and the rest of the patch is unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 290
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 12288
reg CUTOFF 24288
reg ATK 9541
reg REL 25256
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 4
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 20800
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 47719 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): a note from colour 10 above C3 or F3, then one grain jumps to a new place
> CTR @ S0 @ AND 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

</details>

## 10. script 1, line 4: kept

> Slow the cells down to roughly half that speed, so the phrases have room to breathe but the gaps stay irregular.

Slowed the cellular automaton’s clock from 290 to 145 pulses a minute, giving the irregular phrases more space.
```
pulser 0 on 1 rate 145
```

What FEZ played:

    Pulsers running: P0 at 145 a minute, P3 at 20 a minute.
    Main voice: 8 notes in 32 seconds, from D#3 to F4; first notes C4 G3 G3 D#3 F4 D#3 C4 G3; most played G3 x3, C4 x2, D#3 x2, F4 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: PRATE0 290 to 145.
    Set by the code as it played, as they ended: S0 4 to 13.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: Halving pulser 0 from 290 to 145 pulses per minute slows the cellular automaton—and its irregular, birth-triggered phrases—to roughly half speed without changing anything else.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 290
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 13096
reg CUTOFF 24288
reg ATK 9541
reg REL 25256
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 4
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 18784
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 14102 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): the living cells pick a colour 10 note across two octaves, then one grain jumps
> CAROW @ 10 MOD 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

</details>

## 11. script 1, line 5: kept

> Take the brittle edge off the notes: softer attacks, a rounder tone, and a longer fade, like gentle wooden plucks.

I softened the note attacks, darkened the tone for a rounder wooden pluck, and lengthened the fade.
```
reg ATK 14000
reg CUTOFF 18000
reg REL 28500
```

What FEZ played:

    Pulsers running: P0 at 145 a minute, P3 at 20 a minute.
    Main voice: 10 notes in 32 seconds, from D#3 to A#4; first notes C4 F4 D#3 A#4 C4 D#3 F4 D#3 D#3 A#4; most played D#3 x4, C4 x2, F4 x2, A#4 x2.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: ATK 9541 to 14000, CUTOFF 24288 to 18000, REL 25256 to 28500.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The higher ATK softens the attacks, the lower CUTOFF gives a darker, rounder tone, and the higher REL extends the fade, while the notes and timing remain unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 145
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 14085
reg CUTOFF 24288
reg ATK 9541
reg REL 25256
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 13
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 10691
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 643 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): the living cells pick a colour 10 note across two octaves, then one grain jumps
> CAROW @ 10 MOD 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

</details>

## 12. script 1, line 6: kept

> Stretch the echo out and make every repeat darker than the last, but feed new notes in lightly so it never turns to mud.

Lengthened the tape echo, made each repeat progressively darker, and lowered the input so new notes layer gently without muddying the loop.
```
reg DLYTIME 16000
reg DLYLP 12000
reg DLYIN 18000
```

What FEZ played:

    Pulsers running: P0 at 145 a minute, P3 at 20 a minute.
    Main voice: 7 notes in 32 seconds, from D#3 to A#4; first notes D#3 C4 C4 G3 D#3 F4 A#4; most played D#3 x2, C4 x2, G3 x1, F4 x1, A#4 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: DLYIN 32767 to 18000, DLYLP 20973 to 12000, DLYTIME 9007 to 16000.
    Set by the code as it played, as they ended: S0 13 to 8.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The longer DLYTIME stretches the echo, the lower DLYLP makes successive repeats darker, and reducing DLYIN from full to 18000 feeds in new notes gently without changing the patch’s notes or timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 145
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 17965
reg CUTOFF 18000
reg ATK 14000
reg REL 28500
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 9007
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 20973
reg DLYWOB 20992
reg DLYNZ 8192
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 13
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 20372
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 56255 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): the living cells pick a colour 10 note across two octaves, then one grain jumps
> CAROW @ 10 MOD 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

</details>

## 13. script 1, line 7: kept

> Give the whole thing a wide, soft room and a very slow swell in brightness, then leave the cells to wander.

I widened and softened the Fezverb room and added a very slow filter-brightness swell, leaving the cells to wander untouched.
```
reg SPRMIX 14000
reg SPRDEC 27000
reg SPRWID 32767
reg LFORATE 1000
route LFO CUTOFF 9000
```

What FEZ played:

    Pulsers running: P0 at 145 a minute, P3 at 20 a minute.
    Main voice: 7 notes in 32 seconds, from D#3 to A#4; first notes A#4 C4 D#3 D#3 C4 F4 D#3; most played D#3 x3, C4 x2, A#4 x1, F4 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223, LFO to CUTOFF +9000.
    Settings changed: LFORATE 6258 to 1000, SPRDEC 24192 to 27000, SPRMIX 8064 to 14000, SPRWID 16384 to 32767.
    Set by the code as it played, as they ended: S0 8 to 13.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The Fezverb is now wider, wetter and longer, the new very slow LFO route gently sweeps the cutoff for a brightness swell, and the cellular automaton and its note-generating blocks are left to wander unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tide Pools
desc Pings of grain over a slowly turning tape. Pulser 0 ticks 290 times a minute: each tick fires a random set of grain voices (GTRIG) and steps the cellular automaton. Whenever a cell is born, pulser 1 plays a note from colour 10 (minor pentatonic), the step
listen Fast, glassy pings that settle into short pentatonic phrases, with the pattern turning over every few seconds.
level 14912
pulser 0 on 1 rate 145
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 20
reg PITCH 17965
reg CUTOFF 18000
reg ATK 14000
reg REL 28500
reg LFORATE 6258
reg MIXCX 24576
reg NZTONE 20480
reg MIXBF 20480
reg MDPITCH 9216
reg MDWAVE 28672
reg MDCUT 20992
reg DLYTIME 16000
reg DLYFB 20672
reg DLYMIX 12288
reg DLYLP 12000
reg DLYWOB 20992
reg DLYNZ 8192
reg DLYIN 18000
reg SPRMIX 8064
reg SPRDEC 24192
reg SPRWID 16384
reg SPRTYPE 32767
reg S0 8
reg S1 12288
reg BWFB 16384
reg BUFMS 8000
reg GPOS0 2080
reg GPOS1 10368
reg GPOS2 20480
reg GPOS3 15483
reg GRATE0 21504
reg GRATE1 12288
reg GRATE2 20224
reg GRATE3 18944
reg GLEN0 50
reg GLEN1 50
reg GLEN2 50
reg GLEN3 50
reg GLVL0 1200
reg GLVL1 6000
reg GLVL2 4500
reg GLVL3 5500
reg GFLG0 1
reg GFLG1 3
reg GFLG2 1
reg GFLG3 2
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route LZX NZTONE 8224
route LFO MDLVL 16223
ca 30 18175 0 1
lz 0 15291 2
block 0
> \ every tick (pulser 0, 290 a minute): fire a random set of grain voices, and step the cellular automaton
> 255 RND GTRIG !
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): the living cells pick a colour 10 note across two octaves, then one grain jumps
> CAROW @ 10 MOD 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
block 2
> \ the attractor crosses zero (pulser 2): record over the tape, and pick a new random mask for the notes
> 1 BWTRIG !
> 16 RND S0 !
block 3
> \ every 3 s (pulser 3): keep the root of the notes on C
> C3 S1 !
```

</details>

## 14. script 2, line 1: kept

> Can we slow this right down and take the bite out of it? I want something soft and curious, not an urgent acid bassline.

Slowed the line to about a quarter of its pace, softened the fold, filter and envelopes, and added gentler lingering echoes for a more curious feel.
```
pulser 0 on 1 rate 110
pulser 1 on 1 rate 10
reg FOLD 2500
reg ATK 7000
reg DLYTIME 1800
reg DLYFB 16000
reg DLYMIX 9000
route ENV CUTOFF 5000
route ENV FOLD 2500
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C2 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 7000 + CUTOFF !
> 12 SHL 18000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 110 a minute, P1 at 10 a minute.
    Main voice: 29 notes in 32 seconds, from C2 to C3; first notes C2 C2 C3 C2 D#2 G2 C2 A#2 C2 C2 C3 A2; most played C2 x12, C3 x4, D#2 x4, G2 x4, A#2 x3, A2 x2.
    Routes: ENV to CUTOFF +5000, ENV to FOLD +2500.
    Settings changed: ATK 202 to 7000, DLYFB 12000 to 16000, DLYMIX 5000 to 9000, DLYTIME 345 to 1800, FOLD 18000 to 2500, PRATE0 450 to 110, PRATE1 20 to 10.
    Set by the code as it played, as they ended: S11 0 to 7.
    Moving as it played: CUTOFF, PITCH, REL.

The verdict: The much slower pace, softened attack, reduced filter/FM-style bite, longer releases and more spacious delay preserve the line’s pattern and accents while making it soft, unhurried and curious.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Acid Line
desc An eight-step line with accents. An accent bit mask is shifted by the step number, and the bit sets both cutoff and release without any branch. Pulser 1 mutates one step of the pattern now and then.
listen Squelchy bass, accents on steps 1, 4 and 7.
level 16384
pulser 0 on 1 rate 450
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 18000
reg ATK 202
reg REL 6000
reg DLYTIME 345
reg DLYFB 12000
reg DLYMIX 5000
reg DLYLP 24000
reg S10 12
reg S12 3
reg S13 7
reg S15 10
reg BP0 13
reg BP1 2
route ENV CUTOFF 20000
route ENV FOLD 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C2 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 14 SHL 12000 + CUTOFF !
> 13 SHL 6000 + REL !
> 1 GATE !
block 1
> \ mutate: random semitone 0..11 into a random step
> 12 RND 8 RND S8 + !
block 9
> \ setup: the pattern in semitones above C2
> 0 S8 !  0 S9 !  12 S10 !  0 S11 !  3 S12 !  7 S13 !  0 S14 !  10 S15 !
```

</details>

## 15. script 2, line 2: kept

> Move it higher, where it can sound like little glass bells, with a gentle strike and a longer, shimmering fade.

Raised the line into bell territory, added glassy FM, softened the strike, and lengthened the release and shimmering echoes.
```
reg ATK 9000
reg FOLD 1500
reg FMAMT 8500
reg MDPITCH 23040
reg MDTRACK 32767
reg DLYFB 20000
reg DLYMIX 11000
reg SPRMIX 8000
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C5 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 12000 + CUTOFF !
> 11 SHL 22000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 110 a minute, P1 at 10 a minute.
    Main voice: 29 notes in 32 seconds, from C5 to C6; first notes C5 C5 C6 G5 D#5 G5 C5 A#5 C5 C5 C6 A5; most played C5 x11, G5 x5, C6 x4, D#5 x4, A#5 x3, A5 x2.
    Routes: ENV to CUTOFF +5000, ENV to FOLD +2500.
    Settings changed: ATK 7000 to 9000, DLYFB 16000 to 20000, DLYMIX 9000 to 11000, FMAMT 0 to 8500, FOLD 2500 to 1500, MDPITCH 15360 to 23040, MDTRACK 0 to 32767, SPRMIX 0 to 8000.
    Moving as it played: CUTOFF, PITCH, REL.

The verdict: It moves the pattern up three octaves into a C5–C6 bell register, softens the strike, reduces fold, and adds inharmonic FM with longer releases and more delay/reverb for a gentle, shimmering fade.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Acid Line
desc An eight-step line with accents. An accent bit mask is shifted by the step number, and the bit sets both cutoff and release without any branch. Pulser 1 mutates one step of the pattern now and then.
listen Squelchy bass, accents on steps 1, 4 and 7.
level 16384
pulser 0 on 1 rate 110
pulser 1 on 1 rate 10
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9984
reg FOLD 2500
reg CUTOFF 11096
reg ATK 7000
reg REL 22096
reg DLYTIME 1800
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg S10 12
reg S11 7
reg S12 3
reg S13 7
reg S15 10
reg BP0 13
reg BP1 2
route ENV CUTOFF 5000
route ENV FOLD 2500
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C2 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 7000 + CUTOFF !
> 12 SHL 18000 + REL !
> 1 GATE !
block 1
> \ mutate: random semitone 0..11 into a random step
> 12 RND 8 RND S8 + !
block 9
> \ setup: the pattern in semitones above C2
> 0 S8 !  0 S9 !  12 S10 !  0 S11 !  3 S12 !  7 S13 !  0 S14 !  10 S15 !
```

</details>

## 16. script 2, line 3: turned down

> Now stop repeating the pattern. Let the melody wander by itself in smooth, unexpected curves, never quite playing the same phrase twice.

The bass keeps its rhythm and accents, but its melody now follows the Lorenz attractor in smooth, ever-changing curves, staying within C minor pentatonic.
```
reg PITCH 15360
reg QON 1
reg QSCALE 18
reg QROOT 15360
route LZX PITCH 6000
block 0
> \ step counter in P0; accents follow the step, pitch follows Lorenz
> P0 @ DUP 1 + 8 MOD P0 !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 12000 + CUTOFF !
> 11 SHL 22000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 110 a minute, P1 at 10 a minute.
    Main voice: 29 notes in 32 seconds, from C4 to C4; first notes C4 C4 C4 C4 C4 C4 C4 C4 C4 C4 C4 C4; most played C4 x29.
    Routes: ENV to CUTOFF +5000, ENV to FOLD +2500, LZX to PITCH +6000.
    Settings changed: PITCH 19200 to 15360, QON 0 to 1, QSCALE 0 to 18.
    Moving as it played: CUTOFF, REL.

The verdict: The Lorenz modulation produces no audible pitch movement—all 29 notes are C4—so there is no wandering melody, and pulser 1 now mutates pattern data that nothing reads.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Acid Line
desc An eight-step line with accents. An accent bit mask is shifted by the step number, and the bit sets both cutoff and release without any branch. Pulser 1 mutates one step of the pattern now and then.
listen Squelchy bass, accents on steps 1, 4 and 7.
level 16384
pulser 0 on 1 rate 110
pulser 1 on 1 rate 10
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 19200
reg FOLD 1500
reg CUTOFF 16096
reg ATK 9000
reg REL 24048
reg FMAMT 8500
reg MDPITCH 23040
reg MDTRACK 32767
reg DLYTIME 1800
reg DLYFB 20000
reg DLYMIX 11000
reg DLYLP 24000
reg SPRMIX 8000
reg S10 12
reg S11 7
reg S12 3
reg S13 7
reg S15 10
reg BP0 13
reg BP1 2
route ENV CUTOFF 5000
route ENV FOLD 2500
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C5 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 12000 + CUTOFF !
> 11 SHL 22000 + REL !
> 1 GATE !
block 1
> \ mutate: random semitone 0..11 into a random step
> 12 RND 8 RND S8 + !
block 9
> \ setup: the pattern in semitones above C2
> 0 S8 !  0 S9 !  12 S10 !  0 S11 !  3 S12 !  7 S13 !  0 S14 !  10 S15 !
```

</details>

## 17. script 2, line 3: turned down

> Now stop repeating the pattern. Let the melody wander by itself in smooth, unexpected curves, never quite playing the same phrase twice.

The melody now follows the Lorenz attractor’s smooth, ever-changing curves, quantised to C minor pentatonic, while the rhythm and accents remain.
```
pulser 1 on 0 rate 10
reg QON 1
reg QSCALE 18
reg QROOT 12288
route LZX PITCH 12000
remove block 1
block 0
> \ step counter in P0; Lorenz X steers the wandering melody
> P0 @ DUP 1 + 8 MOD P0 !
> C4 PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 12000 + CUTOFF !
> 11 SHL 22000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 110 a minute.
    Main voice: 29 notes in 32 seconds, from C4 to C4; first notes C4 C4 C4 C4 C4 C4 C4 C4 C4 C4 C4 C4; most played C4 x29.
    Routes: ENV to CUTOFF +5000, ENV to FOLD +2500, LZX to PITCH +12000.
    Settings changed: QON 0 to 1, QROOT 15360 to 12288, QSCALE 0 to 18.
    Moving as it played: CUTOFF, REL.

The verdict: The old pattern is gone, but all 29 notes remain C4 on the same fixed pulser, so the Lorenz route produces no audible pitch movement and no smooth, wandering melody results.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Acid Line
desc An eight-step line with accents. An accent bit mask is shifted by the step number, and the bit sets both cutoff and release without any branch. Pulser 1 mutates one step of the pattern now and then.
listen Squelchy bass, accents on steps 1, 4 and 7.
level 16384
pulser 0 on 1 rate 110
pulser 1 on 1 rate 10
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 19200
reg FOLD 1500
reg CUTOFF 16096
reg ATK 9000
reg REL 24048
reg FMAMT 8500
reg MDPITCH 23040
reg MDTRACK 32767
reg DLYTIME 1800
reg DLYFB 20000
reg DLYMIX 11000
reg DLYLP 24000
reg SPRMIX 8000
reg S10 12
reg S11 7
reg S12 3
reg S13 7
reg S15 10
reg BP0 13
reg BP1 2
route ENV CUTOFF 5000
route ENV FOLD 2500
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C5 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 12 SHL 12000 + CUTOFF !
> 11 SHL 22000 + REL !
> 1 GATE !
block 1
> \ mutate: random semitone 0..11 into a random step
> 12 RND 8 RND S8 + !
block 9
> \ setup: the pattern in semitones above C2
> 0 S8 !  0 S9 !  12 S10 !  0 S11 !  3 S12 !  7 S13 !  0 S14 !  10 S15 !
```

</details>

## 18. script 3, line 1: kept

> I like the little splashes, but they feel too scattered—can they settle into one short, gentle tune that keeps coming back?

The splashes now follow a gentle six-note tune that repeats every three seconds, while the automaton continues to colour their brightness.
```
pulser 1 on 1 rate 120
reg SQLEN 6
reg SQEN 63
reg SQDRV 3
reg SQPUL 2
reg SQ0 15360
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
ca 30 256 3 4
block 1
> \ each note: FM depth follows the automaton's cell count
> CACOUNT @ 9 SHL FMAMT !
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 120 a minute.
    Main voice: 32 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x11, G4 x10, C4 x6, A4 x5.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +9000.
    Settings changed: CATRIG 1 to 4, SQ1 15872 to 16384, SQ2 16384 to 17152, SQ3 17152 to 17664, SQ4 17664 to 17152, SQ5 17152 to 16384, SQEN 255 to 63, SQLEN 8 to 6, SQPUL 0 to 2.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: The scattered automaton-triggered notes are replaced by a regularly repeating six-note C-major-pentatonic tune, while the original splashy noise envelope and gentle density-driven timbral variation remain.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 8000
reg CUTOFF 22000
reg ATK 67
reg REL 5000
reg FMAMT 4000
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 9000
ca 30 256 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: pitch from the row (colour 13), FM depth from the cell count
> CAROW @ 7 AND 13 COLOUR C3 + PITCH !
> CACOUNT @ 10 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 19. script 3, line 2: kept

> Slower than that, please, with more space between the notes, like drops falling in a quiet room.

Slowed both clocks so the drops fall further apart, leaving the quiet room and echoes intact.
```
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +9000.
    Settings changed: PRATE0 240 to 120, PRATE1 120 to 60.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: Both the note clock and the automaton clock were halved together, preserving the same rising-and-falling melody and droplet character while creating longer gaps between notes, with the delay and reverb untouched.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 16384
reg FOLD 8000
reg CUTOFF 22000
reg ATK 67
reg REL 5000
reg FMAMT 3072
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 9000
ca 30 55094 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ each note: FM depth follows the automaton's cell count
> CACOUNT @ 9 SHL FMAMT !
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 20. script 3, line 3: kept

> Make them soft, round bells now, and take away some of that sharp buzz and splash at the start.

Softened the droplets into round, lingering bells by easing the attack, FM, fold and brightness, and removed the noise splash.
```
reg FOLD 1200
reg ATK 3000
reg REL 24000
route ENV CUTOFF 3500
route CADENS FOLD 1500
remove route ENV MIXNZ
block 1
> \ each note: gentle FM depth follows the automaton's cell count
> CACOUNT @ 7 SHL FMAMT !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500.
    Settings changed: ATK 67 to 3000, FOLD 8000 to 1200, REL 5000 to 24000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: The longer attack and release, reduced folding and FM, gentler filter envelope, and removed noise-splash route make the drops softer and rounder without changing their notes or timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 8000
reg CUTOFF 22000
reg ATK 67
reg REL 5000
reg FMAMT 3072
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 9000
ca 30 3634 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ each note: FM depth follows the automaton's cell count
> CACOUNT @ 9 SHL FMAMT !
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 21. script 3, line 4: kept

> Keep the tune recognizable, but let just one note change every few times round, as if it's slowly remembering it differently.

I kept the six-note tune and its sound intact, but every four rounds one step is replaced with a note from the same pentatonic scale.
```
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 5 RND 0x11 SCALE C4 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: It preserves the six-note melody and existing sound, changing at most one step to an in-scale, same-octave note every 24 sequencer clocks—four loops—so the tune drifts gradually as requested.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg FMAMT 1152
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
ca 30 12077 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ each note: gentle FM depth follows the automaton's cell count
> CACOUNT @ 7 SHL FMAMT !
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 22. script 3, line 5: kept

> Let the bells reach a little higher and lower, but keep everything sweet together—no jarring wrong notes.

Widened the bell notes above and below C4, keeping every choice within the sweet C major pentatonic scale.
```
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: YES — the mutation range now spans C3–E5 instead of C4–A4, reaching both lower and higher while staying entirely within C major pentatonic, so every new note remains compatible with the existing melody.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg FMAMT 1280
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
ca 30 65066 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 5 RND 0x11 SCALE C4 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 23. script 3, line 6: kept

> I love that echo; make the repeats last longer and get darker each time, so the old tune hangs behind the new one.

I made the echo repeats last much longer and lose more brightness on each pass, leaving the old tune hanging darker behind the new one.
```
reg DLYFB 25000
reg DLYLP 16000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500.
    Settings changed: DLYFB 14000 to 25000, DLYLP 24000 to 16000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: Raising DLYFB makes the repeats last longer, while lowering DLYLP removes more treble on each pass, so the echoes gradually darken behind the new notes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg FMAMT 1024
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 8000
reg DLYLP 24000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
ca 30 63558 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 24. script 3, line 7: kept

> Add a very low, warm hum underneath, steady and quiet, without covering up the bells.

Added a steady, quiet C2 sine hum through the mod voice, gently low-passed so it stays warm beneath the bells.
```
reg MDPITCH 6912
reg MDWAVE 0
reg MDCUT 12000
reg MDLVL 4000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Mod voice, at each beat of P0: D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500.
    Settings changed: MDCUT 32767 to 12000, MDLVL 0 to 4000, MDPITCH 12296 to 6912.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: It adds a steady, quiet D♯1 sine hum with gentle low-pass filtering, while the bell melody and its registers remain essentially unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg FMAMT 1536
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 25000
reg DLYMIX 8000
reg DLYLP 16000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
ca 30 62367 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 25. script 3, line 8: kept

> Make the room feel bigger, and let the brightness drift very slowly so the sound never sits perfectly still.

I switched to a wide, long Fezverb hall and added a very slow LFO drift to the filter brightness.
```
reg SPRTYPE 32767
reg SPRDEC 24000
reg SPRTONE 26000
reg SPRWID 24000
reg LFORATE 6000
route LFO CUTOFF 3000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Mod voice, at each beat of P0: D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500, LFO to CUTOFF +3000.
    Settings changed: LFORATE 26802 to 6000, SPRDEC 20000 to 24000, SPRTONE 16384 to 26000, SPRTYPE 0 to 32767, SPRWID 0 to 24000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: The longer, larger, wider Fezverb makes the room feel bigger, while the very slow LFO gently drifts the cutoff for continually changing brightness without altering the patch’s notes or other parts.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg FMAMT 1152
reg MDPITCH 6912
reg MDCUT 12000
reg MDLVL 4000
reg DLYTIME 450
reg DLYFB 25000
reg DLYMIX 8000
reg DLYLP 16000
reg SPRMIX 20000
reg SPRDEC 20000
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
ca 30 44235 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 26. script 3, line 9: kept

> That's the feeling—make the changes rarer still, so each version of the tune has time to settle before another note quietly slips away.

I’ve made the mutations four times rarer, so each version now plays for sixteen rounds before a single note changes.
```
block 1
> \ FM follows the cells; every sixteen rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 96 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P1 at 60 a minute.
    Main voice: 16 notes in 32 seconds, from C4 to A4; first notes C4 E4 G4 A4 G4 E4 C4 E4 G4 A4 G4 E4; most played E4 x5, G4 x5, C4 x3, A4 x3.
    Mod voice, at each beat of P0: D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1 D#1.
    Routes: ENV to CUTOFF +3500, CADENS to CUTOFF +12000, CADENS to FOLD +1500, LFO to CUTOFF +3000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH, SQOUT, SQSTEP.

The verdict: The mutation now occurs every 96 block runs—sixteen six-note rounds, about 96 seconds at pulser 1’s rate—instead of every 24, so the tune settles four times longer between changes while its notes, scale, and other behaviour remain intact.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17664
reg FOLD 1200
reg CUTOFF 22000
reg ATK 3000
reg REL 24000
reg LFORATE 6000
reg FMAMT 1024
reg MDPITCH 6912
reg MDCUT 12000
reg MDLVL 4000
reg DLYTIME 450
reg DLYFB 25000
reg DLYMIX 8000
reg DLYLP 16000
reg SPRMIX 20000
reg SPRDEC 24000
reg SPRWID 24000
reg SPRTONE 26000
reg SPRTYPE 32767
reg SQEN 63
reg SQLEN 6
reg SQPUL 2
reg SQ1 16384
reg SQ2 17152
reg SQ3 17664
reg SQ4 17152
reg SQ5 16384
reg BP0 13
reg BP1 2
route ENV CUTOFF 3500
route CADENS CUTOFF 12000
route CADENS FOLD 1500
route LFO CUTOFF 3000
ca 30 33526 3 4
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ FM follows the cells; every four rounds, mutate one sequence note
> CACOUNT @ 7 SHL FMAMT !
> P0 INC
> P0 @ 24 < 1 JNZ
> 0 P0 !
> 13 RND 0x11 SCALE C3 + P1 !
> 6 RND P2 !
> P2 @ 0 = 2 JZ
> P1 @ SQ0 !
> 2 L
> P2 @ 1 = 3 JZ
> P1 @ SQ1 !
> 3 L
> P2 @ 2 = 4 JZ
> P1 @ SQ2 !
> 4 L
> P2 @ 3 = 5 JZ
> P1 @ SQ3 !
> 5 L
> P2 @ 4 = 6 JZ
> P1 @ SQ4 !
> 6 L
> P2 @ 5 = 1 JZ
> P1 @ SQ5 !
> 1 L
block 9
> \ setup: tap cell 3, without automaton-triggered notes
> 3 CATAP !  4 CATRIG !  30 CARULE !
```

</details>

## 27. script 4, line 1: kept

> Keep the offbeat feel, but thin the stabs right out—big pockets of silence, with a chord answering only every couple of seconds.

Kept the offbeat placement but reduced the pattern to two stabs per cycle, leaving long silent pockets between them.
```
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from F2 to G3; first notes A2 C3 E3 G3 F2 G#2 D3 F3; most played A2 x1, C3 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Set by the code as it played, as they ended: S3 11520 to 10240.
    Moving as it played: PITCH.

The verdict: The 0x0404 mask keeps only offbeat steps 2 and 10, reducing the part to two stabs per 16-step cycle—about one every two seconds—with long gaps while leaving the chord voicing, root movement and delay untouched.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 5000
reg CUTOFF 9000
reg ATK 135
reg REL 7000
reg LFORATE 13244
reg DLYTIME 991
reg DLYFB 22000
reg DLYMIX 17000
reg DLYLP 24000
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 11520
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x2D25 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 28. script 4, line 2: kept

> Make the chord rounder and more wooden: soften the very front, ease off the gritty edge, and let the body ring a little longer before it closes.

Softened the stab’s attack, reduced the wavefolding grit, and lengthened the release for a rounder, more wooden ring.
```
reg ATK 1800
reg FOLD 2200
reg REL 10500
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 F2 G#2 D3 F3; most played E2 x1, G2 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: ATK 135 to 1800, FOLD 5000 to 2200, REL 7000 to 10500.
    Moving as it played: PITCH, S3.

The verdict: The slightly longer attack softens the front, reduced wavefolding eases the grit, and the moderately longer release lets the chord’s body ring a little longer without changing its notes or rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 5000
reg CUTOFF 9000
reg ATK 135
reg REL 7000
reg LFORATE 13244
reg DLYTIME 991
reg DLYFB 22000
reg DLYMIX 17000
reg DLYLP 24000
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 29. script 4, line 3: kept

> Stretch that echo into a long trail, about three seconds between repeats, with each return quieter and darker until it’s just a shadow.

Stretched the delay to three-second repeats, with a long, fading trail that grows darker on every return.
```
reg DLYTIME 8108
reg DLYFB 29000
reg DLYLP 16000
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 F2 G#2 D3 F3; most played E2 x1, G2 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: DLYFB 22000 to 29000, DLYLP 24000 to 16000, DLYTIME 991 to 8108.
    Moving as it played: PITCH, S3.

The verdict: DLYTIME 8108 gives repeats about three seconds apart, while the increased feedback makes a longer, progressively quieter trail and the lower DLYLP darkens each return, without changing the notes or rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 991
reg DLYFB 22000
reg DLYMIX 17000
reg DLYLP 24000
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 30. script 4, line 4: kept

> Give the repeats a gentle tape drift, like an old machine breathing—slow wow and only a trace of flutter, nothing that sounds like deliberate vibrato.

I added a very light tape wobble to the repeats, giving them a slow, subtle drift without an obvious vibrato.
```
reg DLYWOB 1800
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 F2 G#2 D3 F3; most played E2 x1, G2 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: DLYWOB 0 to 1800.
    Moving as it played: PITCH, S3.

The verdict: A low DLYWOB setting of 1800 adds subtle tape-style drift and flutter to the repeats, complementing the existing slow LFO wobble without changing the notes, rhythm, or other settings.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 8108
reg DLYFB 29000
reg DLYMIX 17000
reg DLYLP 16000
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 31. script 4, line 5: kept

> Let the feedback hang much longer, almost becoming a continuous haze, but feed the new stabs in gently so they don’t flood what’s already decaying.

I’ve pushed the delay feedback close to its maximum for a near-continuous haze, and lowered its input so new stabs blend in gently.
```
reg DLYFB 32200
reg DLYIN 14000
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 F2 G#2 D3 F3; most played E2 x1, G2 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: DLYFB 29000 to 32200, DLYIN 32767 to 14000.
    Moving as it played: PITCH, S3.

The verdict: Raising DLYFB to 32200 makes the echoes decay much more slowly into a near-continuous haze, while lowering DLYIN to 14000 feeds new stabs into the loop gently without changing the patch’s notes or rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 8108
reg DLYFB 29000
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 32. script 4, line 6: kept

> Take the boing out of the space behind it; I want a wide, shadowy room that answers after the chord, with the dry attack still close and clear.

I’ve replaced the spring’s boing with a wide, dark Fezverb room, keeping the wet level modest so the stab’s dry attack stays upfront.
```
reg SPRTYPE 32767
reg SPRMIX 11000
reg SPRDEC 26000
reg SPRWID 32767
reg SPRTONE 28000
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 F2 G#2 D3 F3; most played E2 x1, G2 x1, E3 x1, G3 x1, F2 x1, G#2 x1, D3 x1, F3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: SPRDEC 24000 to 26000, SPRMIX 15000 to 11000, SPRTONE 16384 to 28000, SPRTYPE 0 to 32767, SPRWID 0 to 32767.
    Moving as it played: PITCH, S3.

The verdict: YES — switching to Fezverb removes the spring boing and adds a 120 ms pre-delay, while full stereo width, a larger/longer room and reduced reverb mix create a wide, shadowy space without obscuring the dry attack.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 8108
reg DLYFB 32200
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg DLYIN 14000
reg SPRMIX 15000
reg SPRDEC 24000
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 33. script 4, line 7: kept

> Let each root settle for much longer, so the moves through F, G and E feel like slow changes of light rather than new sections.

Stretched each root to about 32 seconds, so the A–F–G–E cycle drifts by slowly instead of marking new sections.
```
block 1
> \ next root every eighth pulse: each one lasts about 32 seconds
> P1 @ DUP 1 + 8 MOD P1 !
> 1 JNZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S12 + @ S3 !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from E2 to G3; first notes E2 G2 E3 G3 A2 C3 E3 G3; most played E3 x2, G3 x2, E2 x1, G2 x1, A2 x1, C3 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Set by the code as it played, as they ended: S3 10240 to 11520.
    Moving as it played: PITCH.

The verdict: Block 1 now changes root only every eighth pulser-1 firing, so each A–F–G–E root lasts about 32 seconds at 15 pulses/minute, while the stab rhythm and minor-seventh voicing remain unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13568
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 8108
reg DLYFB 32200
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg DLYIN 14000
reg SPRMIX 11000
reg SPRDEC 26000
reg SPRWID 32767
reg SPRTONE 28000
reg SPRTYPE 32767
reg S3 10240
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 34. script 4, line 8: kept

> Add a barely audible, pure low drone on the current root, changing only when the harmony changes—just enough weight to deepen the room.

Added a very quiet sine-wave drone on the current root, retuned only when the harmony changes.
```
reg MDPITCH 11520
reg MDLVL 3500
block 1
> \ next root every eighth pulse: each one lasts about 32 seconds
> P1 @ DUP 1 + 8 MOD P1 !
> 1 JNZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S12 + @ S3 !
>   S3 @ MDPITCH !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from A2 to G3; first notes A2 C3 E3 G3 A2 C3 E3 G3; most played A2 x2, C3 x2, E3 x2, G3 x2.
    Mod voice, at each beat of P0: A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: MDLVL 0 to 3500, MDPITCH 15360 to 11520.
    Moving as it played: PITCH.

The verdict: The mod voice now plays a quiet sine-wave drone at the current root, starting on A2 and updating only when block 1 changes the harmony.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 14080
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg DLYTIME 8108
reg DLYFB 32200
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg DLYIN 14000
reg SPRMIX 11000
reg SPRDEC 26000
reg SPRWID 32767
reg SPRTONE 28000
reg SPRTYPE 32767
reg S3 11520
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root every eighth pulse: each one lasts about 32 seconds
> P1 @ DUP 1 + 8 MOD P1 !
> 1 JNZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S12 + @ S3 !
> 1 L
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 35. script 4, line 9: kept

> Make the pattern breathe a little: occasionally leave a stab out, then let the next one open slightly brighter and hang for longer, without turning it into a fill.

I made the stab pattern occasionally drop a hit, with the next stab returning slightly brighter and with a longer tail, without adding any extra notes.
```
block 0
> \ 16-step rhythm: rare rests; the next stab is brighter and longer
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P2 @ 0 = 18 P AND 2 JZ
>   1 P2 !
>   1 JMP
> 2 L
>   9000 11000 P2 @ ? CUTOFF !
>   10500 15000 P2 @ ? REL !
>   0 P2 !
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 7 notes in 32 seconds, from A2 to G3; first notes A2 C3 E3 G3 A2 C3 E3; most played A2 x2, C3 x2, E3 x2, G3 x1.
    Mod voice, at each beat of P0: A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Moving as it played: PITCH.

The verdict: It occasionally omits a stab, then gives only the next stab a modestly higher cutoff and longer release before restoring the original settings, without adding notes or disturbing the rhythm, harmony, or mod voice.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 14080
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg MDPITCH 11520
reg MDLVL 3500
reg DLYTIME 8108
reg DLYFB 32200
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg DLYIN 14000
reg SPRMIX 11000
reg SPRDEC 26000
reg SPRWID 32767
reg SPRTONE 28000
reg SPRTYPE 32767
reg S3 11520
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: bit set in the mask means play
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root every eighth pulse: each one lasts about 32 seconds
> P1 @ DUP 1 + 8 MOD P1 !
> 1 JNZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S12 + @ S3 !
>   S3 @ MDPITCH !
> 1 L
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 36. script 4, line 10: kept

> Finally, put a faint tape hiss inside the repeats only, and tuck the overall level back a touch so those last tails can hang without crowding the chord.

Added a faint hiss inside the delay repeats and eased the master level down slightly so the tails have more room.
```
reg DLYNZ 500
level 15000
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 7 notes in 32 seconds, from A2 to G3; first notes A2 C3 E3 G3 A2 C3 E3; most played A2 x2, C3 x2, E3 x2, G3 x1.
    Mod voice, at each beat of P0: A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2 A2.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: DLYNZ 0 to 500.
    Moving as it played: PITCH.

The verdict: DLYNZ 500 adds faint hiss only inside the delay repeats, and lowering the master level from 16384 to 15000 slightly reduces the overall volume without changing the notes, rhythm, or tail length.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Dub Stab
desc A minor seventh stab on a 16-step rhythm mask, pushed into a long feedback delay with the spring behind it. The delay time wobbles with the LFO. Pulser 1 moves the root every few bars through A, F, G and E.
listen Offbeat stabs smearing into echoes; turn DLYFB up for self-oscillation.
level 16384
pulser 0 on 1 rate 240
pulser 1 on 1 rate 15
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13312
reg FOLD 2200
reg CUTOFF 9000
reg ATK 1800
reg REL 10500
reg LFORATE 13244
reg MDPITCH 11520
reg MDLVL 3500
reg DLYTIME 8108
reg DLYFB 32200
reg DLYMIX 17000
reg DLYLP 16000
reg DLYWOB 1800
reg DLYIN 14000
reg SPRMIX 11000
reg SPRDEC 26000
reg SPRWID 32767
reg SPRTONE 28000
reg SPRTYPE 32767
reg S3 11520
reg S5 3
reg S6 7
reg S7 10
reg S12 11520
reg S13 10496
reg S14 11008
reg S15 10240
reg BP0 13
reg BP1 2
route ENV CUTOFF 18000
route LFO DLYTIME 52
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ 16-step rhythm: rare rests; the next stab is brighter and longer
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P2 @ 0 = 18 P AND 2 JZ
>   1 P2 !
>   1 JMP
> 2 L
>   9000 11000 P2 @ ? CUTOFF !
>   10500 15000 P2 @ ? REL !
>   0 P2 !
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root every eighth pulse: each one lasts about 32 seconds
> P1 @ DUP 1 + 8 MOD P1 !
> 1 JNZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S12 + @ S3 !
>   S3 @ MDPITCH !
> 1 L
block 9
> \ setup: root A2, chord Am7 intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  3 S5 !  7 S6 !  10 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 37. script 5, line 1: kept

> Take out the wandering melody and leave one low, rounded tone repeating as a soft pulse.

Replaced the wandering melody with a low C, softened its attack and tail, and removed the noise and timbre modulation for a round, gentle pulse.
```
reg FOLD 0
reg FMAMT 0
reg ATK 1200
reg REL 16000
remove route LZX CUTOFF
remove route LZY FOLD
remove route ENV MIXNZ
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

What FEZ played:

    Pulsers running: none.
    Main voice: 12 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x12.
    Routes: ENV to CUTOFF +8000.
    Settings changed: ATK 135 to 1200, FMAMT 2500 to 0, FOLD 7000 to 0, REL 12000 to 16000.
    Set by the code as it played, as they ended: PITCH 15360 to 9216.

The verdict: The wandering pitch and timbre modulation are gone, leaving a repeated low C2 with a clean, rounded sine-like tone, a slightly longer tail, and the original spacious effects.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 7000
reg CUTOFF 15000
reg ATK 135
reg REL 12000
reg FMAMT 2500
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
route LZX CUTOFF 9000
route LZY FOLD 6000
route ENV CUTOFF 8000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 0
block 0
> \ one note per zero crossing of LZX: Z picks a colour-10 note
> LZZ @ 5000 /  10 COLOUR C4 +  PITCH !
> 1 GATE !
```

</details>

## 38. script 5, line 2: kept

> Slow that pulse down and make the spacing perfectly even, with plenty of silence around it.

Switched the tone to a slow, perfectly steady clock every 1.5 seconds, leaving long silences between notes.
```
pulser 0 on 1 rate 40
reg BP0 1
lz 11500 15300 4
```

What FEZ played:

    Pulsers running: P0 at 40 a minute.
    Main voice: 11 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x11.
    Routes: ENV to CUTOFF +8000.
    Settings changed: BP0 15 to 1, LZTRIG 0 to 4, PRATE0 120 to 40.

The verdict: Disabling the irregular Lorenz trigger and driving block 0 solely from pulser 0 at 40 pulses per minute makes the C2 pulse slow and perfectly even, while its short envelope leaves ample silence between notes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 0 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg CUTOFF 15000
reg ATK 1200
reg REL 16000
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
route ENV CUTOFF 8000
ca 30 10836 0 4
lz 11500 15300 0
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

</details>

## 39. script 5, line 3: kept

> Take the glassy edge off it—more like a muted wooden tap—and let each pulse die away a little sooner.

I darkened the filter, reduced the envelope’s brightness sweep, and shortened the release for a softer, muted wooden tap.
```
reg CUTOFF 9000
reg REL 12500
route ENV CUTOFF 4000
```

What FEZ played:

    Pulsers running: P0 at 40 a minute.
    Main voice: 10 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x10.
    Routes: ENV to CUTOFF +4000.
    Settings changed: CUTOFF 15000 to 9000, REL 16000 to 12500.

The verdict: The lower cutoff and reduced envelope modulation soften the bright, glassy sweep into a more muted tap, while the modestly shorter release lets each pulse die away sooner without altering the notes or timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 40
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg CUTOFF 15000
reg ATK 1200
reg REL 16000
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 1
route ENV CUTOFF 8000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

</details>

## 40. script 5, line 4: kept

> Keep the pitch completely fixed, but let the brightness drift almost imperceptibly, with no obvious sweep.

Kept the pitch fixed on C2 and replaced the envelope’s brightness movement with an extremely slow, subtle Lorenz drift.
```
remove route ENV CUTOFF
route LZY CUTOFF 400
lz 6000 15300 4
```

What FEZ played:

    Pulsers running: P0 at 40 a minute.
    Main voice: 10 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x10.
    Routes: LZY to CUTOFF +400.
    Settings changed: LZRATE 11500 to 6000.

The verdict: The pitch remains fixed at C2, while the slowed Lorenz Y modulation moves the cutoff only slightly and smoothly, creating an almost imperceptible brightness drift without an obvious sweep.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 40
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg CUTOFF 9000
reg ATK 1200
reg REL 12500
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 1
route ENV CUTOFF 4000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

</details>

## 41. script 5, line 5: kept

> Add a dark, quiet echo just behind the pulse, with only a couple of fading repeats and no wash.

Added a short, dark, quiet echo with a couple of fading repeats, and removed the reverb wash.
```
reg DLYTIME 500
reg DLYFB 9000
reg DLYMIX 4500
reg DLYLP 12000
remove reg SPRMIX
```

What FEZ played:

    Pulsers running: P0 at 40 a minute.
    Main voice: 10 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x10.
    Routes: LZY to CUTOFF +400.
    Settings changed: DLYFB 16000 to 9000, DLYLP 24000 to 12000, DLYMIX 9000 to 4500, DLYTIME 869 to 500, SPRMIX 12000 to 0.

The verdict: The shorter delay, lower feedback and mix, darker echo filtering, and removed reverb produce a quiet, close echo with a couple of fading repeats and no wash.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 40
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg CUTOFF 9000
reg ATK 1200
reg REL 12500
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 1
route LZY CUTOFF 400
ca 30 10836 0 4
lz 6000 15300 4
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

</details>

## 42. script 5, line 6: kept

> Now put a small, wide room around the tail, leaving the pulse itself dry and centred—one sound, tiny changes, lots of air.

Added a small, wide Fezverb room at a subtle wet level, leaving the dry pulse centred and clear.
```
reg SPRTYPE 32767
reg SPRTONE 7000
reg SPRWID 30000
reg SPRMIX 5500
```

What FEZ played:

    Pulsers running: P0 at 40 a minute.
    Main voice: 10 notes in 32 seconds, from C2 to C2; first notes C2 C2 C2 C2 C2 C2 C2 C2 C2 C2; most played C2 x10.
    Routes: LZY to CUTOFF +400.
    Settings changed: SPRMIX 0 to 5500, SPRTONE 16384 to 7000, SPRTYPE 0 to 32767, SPRWID 0 to 30000.

The verdict: Fezverb with low SPRTONE creates a small room, high SPRWID widens only the reverb, and modest SPRMIX adds airy ambience while leaving the dry pulse centred and unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 40
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg CUTOFF 9000
reg ATK 1200
reg REL 12500
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 500
reg DLYFB 9000
reg DLYMIX 4500
reg DLYLP 12000
reg SPRDEC 20000
reg BP0 1
route LZY CUTOFF 400
ca 30 10836 0 4
lz 6000 15300 4
block 0
> \ one low, rounded tone on each zero crossing of LZX
> C2 PITCH !
> 1 GATE !
```

</details>

## 43. script 6, line 1: kept

> Catch this and smear it into grains.

Recording the voice into a four-second loop and smearing it through overlapping grains fired by all four pulsers.
```
reg BUFMS 4000
reg BIN 32767
reg BWFB 7000
reg MIXBF 18000
reg GWIN 22000
reg GRPUL 15
reg GPOS0 1200
reg GLEN0 140
reg GLVL0 12000
reg GFLG0 1
reg GPOS1 3900
reg GLEN1 190
reg GLVL1 12000
reg GFLG1 1
reg GPOS2 7300
reg GLEN2 240
reg GLVL2 12000
reg GFLG2 1
reg GPOS3 11200
reg GLEN3 170
reg GLVL3 12000
reg GFLG3 1
reg GPOS4 15800
reg GLEN4 290
reg GLVL4 12000
reg GFLG4 1
reg GPOS5 20500
reg GLEN5 210
reg GLVL5 12000
reg GFLG5 1
reg GPOS6 25500
reg GLEN6 320
reg GLVL6 12000
reg GFLG6 1
reg GPOS7 30500
reg GLEN7 260
reg GLVL7 12000
reg GFLG7 1
```

What FEZ played:

    Pulsers running: P0 at 360 a minute, P1 at 270 a minute, P2 at 215 a minute, P3 at 155 a minute.
    Main voice: 207 notes in 32 seconds, from C1 to C7; first notes C1 C7 C2 C1 C7 C1 G2 C7 C1 F2 C7 C1; most played C1 x79, C7 x71, C2 x19, G2 x19, F2 x19.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: BUFMS 2000 to 4000, BWFB 0 to 7000, GFLG0 0 to 1, GFLG1 0 to 1, GFLG2 0 to 1, GFLG3 0 to 1, GFLG4 0 to 1, GFLG5 0 to 1, GFLG6 0 to 1, GFLG7 0 to 1, GLEN0 0 to 140, GLEN1 0 to 190, GLEN2 0 to 240, GLEN3 0 to 170, GLEN4 0 to 290, GLEN5 0 to 210, GLEN6 0 to 320, GLEN7 0 to 260, GLVL0 0 to 12000, GLVL1 0 to 12000, GLVL2 0 to 12000, GLVL3 0 to 12000, GLVL4 0 to 12000, GLVL5 0 to 12000, GLVL6 0 to 12000, GLVL7 0 to 12000, GPOS0 0 to 1200, GPOS1 0 to 3900, GPOS2 0 to 7300, GPOS3 0 to 11200, GPOS4 0 to 15800, GPOS5 0 to 20500, GPOS6 0 to 25500, GPOS7 0 to 30500, GRPUL 0 to 15, GWIN 16000 to 22000, MIXBF 0 to 18000.
    Moving as it played: CUTOFF, CV0, FMAMT, PITCH, REL, SLO0.

The verdict: It keeps the original polyrhythm intact while recording the post-gate voice and using all four pulsers to fire eight audible, windowed grains from varied positions behind the write head, with feedback and effects output creating the requested smear.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 360
pulser 1 on 1 rate 270
pulser 2 on 1 rate 215
pulser 3 on 1 rate 155
reg FOLD 9000
reg CUTOFF 14000
reg ATK 101
reg REL 6000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
block 1
> \ tick: high note, random FM depth
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
block 2
> \ bass: three notes from S8..S10
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
block 3
> \ random walk on CV0; slew 0 (SLT0) smooths it, SLO0 is routed to FOLD and CUTOFF
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 44. script 6, line 2: kept

> Freeze the tape. Scatter the grains through it.

I froze the buffer’s tape and scattered the grain voices to new random positions throughout it.
```
reg BWMODE 0
block 3
> \ random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter the grains
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
```

What FEZ played:

    Pulsers running: P0 at 360 a minute, P1 at 270 a minute, P2 at 215 a minute, P3 at 155 a minute.
    Main voice: 207 notes in 32 seconds, from C1 to C7; first notes C1 C7 C2 C1 C7 C1 G2 C7 C1 F2 C7 C1; most played C1 x79, C7 x71, C2 x19, G2 x19, F2 x19.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: BWMODE 1 to 0, BWSTAT 1 to 0.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: BWMODE 0 freezes the buffer’s write head, and block 3 now repeatedly scatters all eight grains to random positions throughout the frozen recording while preserving the existing notes and modulation.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 360
pulser 1 on 1 rate 270
pulser 2 on 1 rate 215
pulser 3 on 1 rate 155
reg PITCH 6144
reg FOLD 9000
reg CUTOFF 8000
reg ATK 101
reg REL 2500
reg CV0 4630
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 1200
reg GPOS1 3900
reg GPOS2 7300
reg GPOS3 11200
reg GPOS4 15800
reg GPOS5 20500
reg GPOS6 25500
reg GPOS7 30500
reg GLEN0 140
reg GLEN1 190
reg GLEN2 240
reg GLEN3 170
reg GLEN4 290
reg GLEN5 210
reg GLEN6 320
reg GLEN7 260
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 22000
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
block 1
> \ tick: high note, random FM depth
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
block 2
> \ bass: three notes from S8..S10
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
block 3
> \ random walk on CV0; slew 0 (SLT0) smooths it, SLO0 is routed to FOLD and CUTOFF
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 45. script 6, line 3: kept

> Sparser, at uneven times.

I slowed the four clocks and added chance-based gaps, keeping the shifting polyrhythm but making it much sparser and less predictable.
```
pulser 0 on 1 rate 180
pulser 1 on 1 rate 135
pulser 2 on 1 rate 110
pulser 3 on 1 rate 75
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
> 1 L
block 3
> \ sparse random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter grains
> 40 P 1 JZ
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 180 a minute, P1 at 135 a minute, P2 at 110 a minute, P3 at 75 a minute.
    Main voice: 51 notes in 32 seconds, from C1 to C7; first notes C1 C2 C7 G2 F2 C1 C7 C2 C1 C1 G2 C1; most played C1 x22, C7 x11, C2 x6, G2 x6, F2 x6.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: PRATE0 360 to 180, PRATE1 270 to 135, PRATE2 215 to 110, PRATE3 155 to 75.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: The halved pulser rates and independent random skips make the notes sparser and irregularly timed while preserving each part’s pitches and character.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 360
pulser 1 on 1 rate 270
pulser 2 on 1 rate 215
pulser 3 on 1 rate 155
reg PITCH 6144
reg FOLD 9000
reg CUTOFF 8000
reg ATK 101
reg REL 2500
reg CV0 3679
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWMODE 0
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 11852
reg GPOS1 8906
reg GPOS2 2749
reg GPOS3 24049
reg GPOS4 17607
reg GPOS5 31297
reg GPOS6 9591
reg GPOS7 10451
reg GLEN0 140
reg GLEN1 190
reg GLEN2 240
reg GLEN3 170
reg GLEN4 290
reg GLEN5 210
reg GLEN6 320
reg GLEN7 260
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 22000
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
block 1
> \ tick: high note, random FM depth
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
block 2
> \ bass: three notes from S8..S10
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
block 3
> \ random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter the grains
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 46. script 6, line 4: kept

> Longer grains, softer edges.

Doubled all eight grain lengths and softened their edges to the smoothest window setting.
```
reg GLEN0 280
reg GLEN1 380
reg GLEN2 480
reg GLEN3 340
reg GLEN4 580
reg GLEN5 420
reg GLEN6 640
reg GLEN7 520
reg GWIN 32767
```

What FEZ played:

    Pulsers running: P0 at 180 a minute, P1 at 135 a minute, P2 at 110 a minute, P3 at 75 a minute.
    Main voice: 51 notes in 32 seconds, from C1 to C7; first notes C1 C2 C7 G2 F2 C1 C7 C2 C1 C1 G2 C1; most played C1 x22, C7 x11, C2 x6, G2 x6, F2 x6.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: GLEN0 140 to 280, GLEN1 190 to 380, GLEN2 240 to 480, GLEN3 170 to 340, GLEN4 290 to 580, GLEN5 210 to 420, GLEN6 320 to 640, GLEN7 260 to 520, GWIN 22000 to 32767.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: All eight grain lengths were doubled, and GWIN was raised to maximum for the smoothest Hann fades, giving longer grains with softer edges and no unrelated changes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 180
pulser 1 on 1 rate 135
pulser 2 on 1 rate 110
pulser 3 on 1 rate 75
reg PITCH 10496
reg FOLD 9000
reg CUTOFF 16000
reg ATK 101
reg REL 12000
reg CV0 1924
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWMODE 0
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 25511
reg GPOS1 20219
reg GPOS2 17727
reg GPOS3 23092
reg GPOS4 6134
reg GPOS5 25689
reg GPOS6 19545
reg GPOS7 13967
reg GLEN0 140
reg GLEN1 190
reg GLEN2 240
reg GLEN3 170
reg GLEN4 290
reg GLEN5 210
reg GLEN6 320
reg GLEN7 260
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 22000
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
> 1 L
block 3
> \ sparse random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter grains
> 40 P 1 JZ
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
> 1 L
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 47. script 6, line 5: kept

> A few backwards, an octave up.

Three grain voices now play backwards, an octave higher.
```
reg GRATE0 18432
reg GRATE2 18432
reg GRATE5 18432
reg GFLG0 3
reg GFLG2 3
reg GFLG5 3
```

What FEZ played:

    Pulsers running: P0 at 180 a minute, P1 at 135 a minute, P2 at 110 a minute, P3 at 75 a minute.
    Main voice: 51 notes in 32 seconds, from C1 to C7; first notes C1 C2 C7 G2 F2 C1 C7 C2 C1 C1 G2 C1; most played C1 x22, C7 x11, C2 x6, G2 x6, F2 x6.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: GFLG0 1 to 3, GFLG2 1 to 3, GFLG5 1 to 3, GRATE0 15360 to 18432, GRATE2 15360 to 18432, GRATE5 15360 to 18432.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: Three of the eight grain voices now keep REL and add REV (flags 3), while their rates rise from C4 to C5, so a few grains play backwards one octave up without changing the main voice or other grains.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 180
pulser 1 on 1 rate 135
pulser 2 on 1 rate 110
pulser 3 on 1 rate 75
reg PITCH 10496
reg FOLD 9000
reg CUTOFF 16000
reg ATK 101
reg REL 12000
reg CV0 1924
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWMODE 0
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 25511
reg GPOS1 20219
reg GPOS2 17727
reg GPOS3 23092
reg GPOS4 6134
reg GPOS5 25689
reg GPOS6 19545
reg GPOS7 13967
reg GLEN0 280
reg GLEN1 380
reg GLEN2 480
reg GLEN3 340
reg GLEN4 580
reg GLEN5 420
reg GLEN6 640
reg GLEN7 520
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
> 1 L
block 3
> \ sparse random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter grains
> 40 P 1 JZ
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
> 1 L
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 48. script 6, line 6: kept

> Kill the dry rhythm. Keep the grains and echo.

Muted the dry synth rhythm while leaving the grains and echo playing.
```
reg MIXCX 0
```

What FEZ played:

    Pulsers running: P0 at 180 a minute, P1 at 135 a minute, P2 at 110 a minute, P3 at 75 a minute.
    Main voice: 51 notes in 32 seconds, from C1 to C7; first notes C1 C2 C7 G2 F2 C1 C7 C2 C1 C1 G2 C1; most played C1 x22, C7 x11, C2 x6, G2 x6, F2 x6.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: MIXCX 32767 to 0.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: Setting MIXCX to 0 silences the direct oscillator rhythm while leaving the frozen buffer’s grains and the delay/reverb effects audible.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 180
pulser 1 on 1 rate 135
pulser 2 on 1 rate 110
pulser 3 on 1 rate 75
reg PITCH 10496
reg FOLD 9000
reg CUTOFF 16000
reg ATK 101
reg REL 12000
reg CV0 1924
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWMODE 0
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 25511
reg GPOS1 20219
reg GPOS2 17727
reg GPOS3 23092
reg GPOS4 6134
reg GPOS5 25689
reg GPOS6 19545
reg GPOS7 13967
reg GRATE0 18432
reg GRATE2 18432
reg GRATE5 18432
reg GLEN0 280
reg GLEN1 380
reg GLEN2 480
reg GLEN3 340
reg GLEN4 580
reg GLEN5 420
reg GLEN6 640
reg GLEN7 520
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 3
reg GFLG1 1
reg GFLG2 3
reg GFLG3 1
reg GFLG4 1
reg GFLG5 3
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
> 1 L
block 3
> \ sparse random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter grains
> 40 P 1 JZ
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
> 1 L
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 49. script 6, line 7: kept

> Darker, wider. Let the tail hang.

Darkened each hit, widened the reverb, and let the notes and echoes ring out longer.
```
reg DLYFB 21000
reg SPRDEC 24000
reg SPRWID 28000
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  4500 REL !  6000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  1800 REL !  22000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  19000 REL !  12000 CUTOFF !  1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 180 a minute, P1 at 135 a minute, P2 at 110 a minute, P3 at 75 a minute.
    Main voice: 51 notes in 32 seconds, from C1 to C7; first notes C1 C2 C7 G2 F2 C1 C7 C2 C1 C1 G2 C1; most played C1 x22, C7 x11, C2 x6, G2 x6, F2 x6.
    Routes: SLO0 to FOLD +14000, SLO0 to CUTOFF +8000, ENV to CUTOFF +12000.
    Settings changed: DLYFB 13000 to 21000, SPRDEC 16000 to 24000, SPRWID 0 to 28000.
    Moving as it played: CUTOFF, CV0, FMAMT, GPOS0, GPOS1, GPOS2, GPOS3, GPOS4, GPOS5, GPOS6, GPOS7, PITCH, REL, SLO0.

The verdict: The lower cutoffs darken every part, SPRWID adds strong stereo width, and the longer releases together with increased delay feedback and reverb decay let the tails linger without changing the notes or rhythms.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Four Pulsers
desc Four pulsers at unrelated rates, one block each: a low thump, a bright tick with random FM, a three-note bass, and a random walk on CV0, smoothed by slew generator 0, that opens the fold and filter. The voice is monophonic, so overlapping hits steal each 
listen A slowly shifting polyrhythm that never quite repeats.
level 16384
pulser 0 on 1 rate 180
pulser 1 on 1 rate 135
pulser 2 on 1 rate 110
pulser 3 on 1 rate 75
reg PITCH 10496
reg FOLD 9000
reg CUTOFF 16000
reg ATK 101
reg REL 12000
reg CV0 1924
reg MIXCX 0
reg MIXBF 18000
reg MDPITCH 16783
reg DLYTIME 585
reg DLYFB 13000
reg DLYMIX 7000
reg DLYLP 24000
reg SPRMIX 6000
reg SLT0 22000
reg S3 9216
reg S9 7
reg S10 5
reg BWMODE 0
reg BWFB 7000
reg BUFMS 4000
reg GPOS0 25511
reg GPOS1 20219
reg GPOS2 17727
reg GPOS3 23092
reg GPOS4 6134
reg GPOS5 25689
reg GPOS6 19545
reg GPOS7 13967
reg GRATE0 18432
reg GRATE2 18432
reg GRATE5 18432
reg GLEN0 280
reg GLEN1 380
reg GLEN2 480
reg GLEN3 340
reg GLEN4 580
reg GLEN5 420
reg GLEN6 640
reg GLEN7 520
reg GLVL0 12000
reg GLVL1 12000
reg GLVL2 12000
reg GLVL3 12000
reg GLVL4 12000
reg GLVL5 12000
reg GLVL6 12000
reg GLVL7 12000
reg GFLG0 3
reg GFLG1 1
reg GFLG2 3
reg GFLG3 1
reg GFLG4 1
reg GFLG5 3
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 15
reg BP0 1
reg BP1 2
reg BP2 4
reg BP3 8
route SLO0 FOLD 14000
route SLO0 CUTOFF 8000
route ENV CUTOFF 12000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ thump: low note, short release; sparse and irregular
> 45 P 1 JZ
> C1 PITCH !  2500 REL !  8000 CUTOFF !  1 GATE !
> 1 L
block 1
> \ tick: high note, random FM depth; sparse and irregular
> 35 P 1 JZ
> C7 PITCH !  800 REL !  30000 CUTOFF !
> 20000 RND FMAMT !  1 GATE !
> 1 L
block 2
> \ bass: three notes from S8..S10, with irregular gaps
> 55 P 1 JZ
> P0 @ DUP 1 + 3 MOD P0 !
> S8 + @ ST S3 @ + PITCH !
> 0 FMAMT !  12000 REL !  16000 CUTOFF !  1 GATE !
> 1 L
block 3
> \ sparse random walk on CV0; SLO0 opens FOLD and CUTOFF; scatter grains
> 40 P 1 JZ
> P0 @ 4000 RND 2000 - +
> 0 MAX 30000 MIN DUP P0 !
> CV0 !
> BWLEN @ RND GPOS0 !
> BWLEN @ RND GPOS1 !
> BWLEN @ RND GPOS2 !
> BWLEN @ RND GPOS3 !
> BWLEN @ RND GPOS4 !
> BWLEN @ RND GPOS5 !
> BWLEN @ RND GPOS6 !
> BWLEN @ RND GPOS7 !
> 1 L
block 9
> \ setup: root C2 and the bass notes
> C2 S3 !
> 0 S8 !  7 S9 !  5 S10 !
```

</details>

## 50. script 7, line 1: kept

> Make this sound like struck bronze bells.

I’ve given the melody a bright, metallic FM strike with a long, ringing bronze-like tail.
```
reg MDTRACK 32767
reg MDPITCH 20224
reg FMAMT 9000
reg CUTOFF 26000
reg ATK 500
reg REL 27000
```

What FEZ played:

    Pulsers running: P0 at 300 a minute, P1 at 20 a minute.
    Main voice: 80 notes in 32 seconds, from A3 to A4; first notes A3 C4 E4 A4 G4 E4 C4 A3 C4 E4 A4 G4; most played C4 x26, E4 x16, A3 x14, A4 x13, G4 x11.
    Routes: ENV to CUTOFF +12000, SQ to CUTOFF +4000.
    Settings changed: ATK 101 to 500, CUTOFF 17000 to 26000, FMAMT 0 to 9000, MDPITCH 15360 to 20224, MDTRACK 0 to 32767, REL 8000 to 27000.
    Moving as it played: PITCH, SQEN, SQOUT, SQSTEP.

The verdict: The changes add pitch-tracked, roughly 3:1 FM for a metallic clang, a quick strike and a long, bright release, creating struck-bell-like tones while preserving the original melody and sequencing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Step Melody
desc The step sequencer playing an A minor pentatonic line with no code in the loop: pulser 0 clocks it (block field SEQ) and each step sets PITCH and fires the gate. Step 4 is switched off, so it is skipped. A slow second pulser runs block 0, which flips one 
listen An eight-step line that keeps losing and regaining notes.
level 16384
pulser 0 on 1 rate 300
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 7000
reg CUTOFF 17000
reg ATK 101
reg REL 8000
reg CXWAVE 28000
reg CXBLEND 10000
reg DLYTIME 762
reg DLYFB 15000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 8000
reg SPRDEC 18000
reg SQEN 247
reg SQPUL 1
reg SQ0 14592
reg SQ1 15360
reg SQ7 15360
reg BP0 14
route ENV CUTOFF 12000
route SQ CUTOFF 4000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ flip one random step on or off, never leave every step off
> SQEN @ 1 8 RND SHL XOR
> 255 OVER 0 = ?
> SQEN !
```

</details>

## 51. script 7, line 2: kept

> Just intonation. Keep it pentatonic.

Retuned the sequencer to a just-intonation A minor pentatonic line, leaving its rhythm and step switching intact.
```
reg RUN 1
block 1
> \ A minor pentatonic in just intonation
> 0 10 COLOUR A3 + SQ0 !
> 1 10 COLOUR A3 + SQ1 !
> 2 10 COLOUR A3 + SQ2 !
> 3 10 COLOUR A3 + SQ3 !
> 4 10 COLOUR A3 + SQ4 !
> 5 10 COLOUR A3 + SQ5 !
> 6 10 COLOUR A3 + SQ6 !
> 7 10 COLOUR A3 + SQ7 !
```

What FEZ played:

    Pulsers running: P0 at 300 a minute, P1 at 20 a minute.
    Main voice: 80 notes in 32 seconds, from A3 to D5; first notes A3 D4 G4 D5 A3 D4 G4 D5 A3 D4 G4 D5; most played A3 x15, D4 x15, G4 x15, D5 x14, C5 x11, A4 x5, E4 x4, C4 x1.
    Routes: ENV to CUTOFF +12000, SQ to CUTOFF +4000.
    Set by the code as it played, as they ended: SQ1 15360 to 15400, SQ2 16384 to 15867, SQ3 17152 to 16389, SQ4 17664 to 17197, SQ5 17152 to 17664, SQ6 16384 to 18472, SQ7 15360 to 18939.
    Moving as it played: PITCH, SQEN, SQOUT, SQSTEP.

The verdict: The sequencer now plays only A–C–D–E–G across octaves using colour 10’s just-intonation minor pentatonic, while the original clocking and step-mutation behaviour remain active.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Step Melody
desc The step sequencer playing an A minor pentatonic line with no code in the loop: pulser 0 clocks it (block field SEQ) and each step sets PITCH and fires the gate. Step 4 is switched off, so it is skipped. A slow second pulser runs block 0, which flips one 
listen An eight-step line that keeps losing and regaining notes.
level 16384
pulser 0 on 1 rate 300
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 16384
reg FOLD 7000
reg CUTOFF 26000
reg ATK 500
reg REL 27000
reg FMAMT 9000
reg CXWAVE 28000
reg CXBLEND 10000
reg MDPITCH 20224
reg MDTRACK 32767
reg DLYTIME 762
reg DLYFB 15000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 8000
reg SPRDEC 18000
reg SQEN 149
reg SQPUL 1
reg SQ0 14592
reg SQ1 15360
reg SQ7 15360
reg BP0 14
route ENV CUTOFF 12000
route SQ CUTOFF 4000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ flip one random step on or off, never leave every step off
> SQEN @ 1 8 RND SHL XOR
> 255 OVER 0 = ?
> SQEN !
```

</details>

## 52. script 7, line 3: kept

> Slower, with gaps between the strikes.

I slowed the melody to half speed and shortened the note tails so each strike is separated by a gap.
```
pulser 0 on 1 rate 150
reg REL 18000
```

What FEZ played:

    Pulsers running: P0 at 150 a minute, P1 at 20 a minute.
    Main voice: 40 notes in 32 seconds, from A3 to D5; first notes A3 C4 D4 G4 A4 C5 D5 A3 C4 D4 G4 A4; most played A3 x7, D4 x7, G4 x7, C4 x6, D5 x6, A4 x3, E4 x3, C5 x1.
    Routes: ENV to CUTOFF +12000, SQ to CUTOFF +4000.
    Settings changed: PRATE0 300 to 150, REL 27000 to 18000.
    Moving as it played: PITCH, SQEN, SQOUT, SQSTEP.

The verdict: Halving pulser 0 to 150 slows the sequence, while shortening REL to 18000 lets each strike fade before the next, creating gaps without altering the scale or other parts.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Step Melody
desc The step sequencer playing an A minor pentatonic line with no code in the loop: pulser 0 clocks it (block field SEQ) and each step sets PITCH and fires the gate. Step 4 is switched off, so it is skipped. A slow second pulser runs block 0, which flips one 
listen An eight-step line that keeps losing and regaining notes.
level 16384
pulser 0 on 1 rate 300
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17197
reg FOLD 7000
reg CUTOFF 26000
reg ATK 500
reg REL 27000
reg FMAMT 9000
reg CXWAVE 28000
reg CXBLEND 10000
reg MDPITCH 20224
reg MDTRACK 32767
reg DLYTIME 762
reg DLYFB 15000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 8000
reg SPRDEC 18000
reg SQEN 247
reg SQPUL 1
reg SQ0 14592
reg SQ1 15400
reg SQ2 15867
reg SQ3 16389
reg SQ4 17197
reg SQ5 17664
reg SQ6 18472
reg SQ7 18939
reg BP0 14
route ENV CUTOFF 12000
route SQ CUTOFF 4000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ flip one random step on or off, never leave every step off
> SQEN @ 1 8 RND SHL XOR
> 255 OVER 0 = ?
> SQEN !
block 1
> \ A minor pentatonic in just intonation
> 0 10 COLOUR A3 + SQ0 !
> 1 10 COLOUR A3 + SQ1 !
> 2 10 COLOUR A3 + SQ2 !
> 3 10 COLOUR A3 + SQ3 !
> 4 10 COLOUR A3 + SQ4 !
> 5 10 COLOUR A3 + SQ5 !
> 6 10 COLOUR A3 + SQ6 !
> 7 10 COLOUR A3 + SQ7 !
```

</details>

## 53. script 7, line 4: turned down

> Add a small, high bell answering in those gaps.

Added a quiet, high FM bell halfway through each skipped-step gap, leaving the sequencer melody untouched.
```
reg RUN 2
block 2
> \ high bell halfway through each skipped-step gap
> P0 @ 0 = 1 JZ
> P0 DEC
> P0 @ 0 = 2 JZ
> 2 RUN !
> EXIT
> 2 L
> PITCH @ 24 ST + PITCH !
> 1 GATE !
> 2 RUN !
> EXIT
> 1 L
> SQSTEP @ P1 @ = 3 JNZ
> SQSTEP @ P1 !
> SQSTEP @ 1 + 8 MOD
> 1 SWAP SHL
> SQEN @ AND 3 JNZ
> 40 P0 !
> 3 L
> 2 RUN !
```

What FEZ played:

    Pulsers running: P0 at 150 a minute, P1 at 20 a minute.
    Main voice: 41 notes in 32 seconds, from A3 to G6; first notes G6 A3 D4 G4 D5 A3 D4 G4 C5 D5 A3 D4; most played A3 x7, D4 x7, G4 x7, D5 x7, C5 x6, E4 x3, A4 x3, G6 x1.
    Routes: ENV to CUTOFF +12000, SQ to CUTOFF +4000.
    Moving as it played: PITCH, SQEN, SQOUT, SQSTEP.

The verdict: The bell logic fires only once immediately—the lone G6—and then never counts down, so no small high bell answers the skipped-step gaps.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Step Melody
desc The step sequencer playing an A minor pentatonic line with no code in the loop: pulser 0 clocks it (block field SEQ) and each step sets PITCH and fires the gate. Step 4 is switched off, so it is skipped. A slow second pulser runs block 0, which flips one 
listen An eight-step line that keeps losing and regaining notes.
level 16384
pulser 0 on 1 rate 150
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17197
reg FOLD 7000
reg CUTOFF 26000
reg ATK 500
reg REL 18000
reg FMAMT 9000
reg CXWAVE 28000
reg CXBLEND 10000
reg MDPITCH 20224
reg MDTRACK 32767
reg DLYTIME 762
reg DLYFB 15000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 8000
reg SPRDEC 18000
reg SQEN 149
reg SQPUL 1
reg SQ0 14592
reg SQ1 15400
reg SQ2 15867
reg SQ3 16389
reg SQ4 17197
reg SQ5 17664
reg SQ6 18472
reg SQ7 18939
reg BP0 14
route ENV CUTOFF 12000
route SQ CUTOFF 4000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ flip one random step on or off, never leave every step off
> SQEN @ 1 8 RND SHL XOR
> 255 OVER 0 = ?
> SQEN !
block 1
> \ A minor pentatonic in just intonation
> 0 10 COLOUR A3 + SQ0 !
> 1 10 COLOUR A3 + SQ1 !
> 2 10 COLOUR A3 + SQ2 !
> 3 10 COLOUR A3 + SQ3 !
> 4 10 COLOUR A3 + SQ4 !
> 5 10 COLOUR A3 + SQ5 !
> 6 10 COLOUR A3 + SQ6 !
> 7 10 COLOUR A3 + SQ7 !
```

</details>

## 54. script 7, line 4: turned down

> Add a small, high bell answering in those gaps.

Added a quiet, high bell on the mod voice that answers each skipped sequencer step with a short decay.
```
reg BP2 1
reg RUN 3
block 2
> \ answer the sequencer's silent steps with a high bell
> SQEN @ SQSTEP @ SHR 1 AND 1 JNZ
> 0 MDTRACK !
> SQSTEP @ SQ0 + @ 24 ST + MDPITCH !
> 6500 MDLVL !
> EXIT
> 1 L
> 20224 MDPITCH !
> 32767 MDTRACK !
block 3
> \ short bell tail, running every tick
> MDLVL @ 350 - MDLVL !
> 3 RUN !
```

What FEZ played:

    Pulsers running: P0 at 150 a minute, P1 at 20 a minute.
    Main voice: 40 notes in 32 seconds, from A3 to D5; first notes A3 D4 G4 D5 A3 D4 G4 C5 D5 A3 D4 G4; most played A3 x7, D4 x7, G4 x7, D5 x7, C5 x6, E4 x3, A4 x3.
    Mod voice, at each beat of P0: G5 G5 G5 G5 G5 G5 G5 G5 G5 G5 G5 G5.
    Routes: ENV to CUTOFF +12000, SQ to CUTOFF +4000.
    Settings changed: BP2 0 to 1.
    Moving as it played: PITCH, SQEN, SQOUT, SQSTEP.

The verdict: The answering bell never appears in the gaps: the mod voice simply stays on G5 at each P0 beat instead of playing short, high scale notes only during the sequencer’s silent steps.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Step Melody
desc The step sequencer playing an A minor pentatonic line with no code in the loop: pulser 0 clocks it (block field SEQ) and each step sets PITCH and fires the gate. Step 4 is switched off, so it is skipped. A slow second pulser runs block 0, which flips one 
listen An eight-step line that keeps losing and regaining notes.
level 16384
pulser 0 on 1 rate 150
pulser 1 on 1 rate 20
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 17197
reg FOLD 7000
reg CUTOFF 26000
reg ATK 500
reg REL 18000
reg FMAMT 9000
reg CXWAVE 28000
reg CXBLEND 10000
reg MDPITCH 20224
reg MDTRACK 32767
reg DLYTIME 762
reg DLYFB 15000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 8000
reg SPRDEC 18000
reg SQEN 149
reg SQPUL 1
reg SQ0 14592
reg SQ1 15400
reg SQ2 15867
reg SQ3 16389
reg SQ4 17197
reg SQ5 17664
reg SQ6 18472
reg SQ7 18939
reg BP0 14
route ENV CUTOFF 12000
route SQ CUTOFF 4000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ flip one random step on or off, never leave every step off
> SQEN @ 1 8 RND SHL XOR
> 255 OVER 0 = ?
> SQEN !
block 1
> \ A minor pentatonic in just intonation
> 0 10 COLOUR A3 + SQ0 !
> 1 10 COLOUR A3 + SQ1 !
> 2 10 COLOUR A3 + SQ2 !
> 3 10 COLOUR A3 + SQ3 !
> 4 10 COLOUR A3 + SQ4 !
> 5 10 COLOUR A3 + SQ5 !
> 6 10 COLOUR A3 + SQ6 !
> 7 10 COLOUR A3 + SQ7 !
```

</details>

## 55. script 8, line 1: kept

> Slow the notes right down and leave real gaps between them; I want a lone line, not that steady trickle of plucks.

Slowed the plucks to one pulse every three seconds and made half the pulses silent, leaving long, irregular gaps around the lone line.
```
pulser 0 on 1 rate 20
block 0
> \ sparse pluck: random degree of colour 10 over C3
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 2 notes in 32 seconds, from D#3 to D#4; first notes D#4 D#3; most played D#4 x1, D#3 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +200.
    Settings changed: PRATE0 70 to 20.
    Set by the code as it played, as they ended: PITCH 15360 to 13096.

The verdict: The much slower pulser and 50% chance of resting create a sparse, single minor-pentatonic line with substantial gaps, while the original tape-echo character remains intact.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 70
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg FOLD 5000
reg CUTOFF 22000
reg ATK 202
reg REL 5000
reg LFORATE 14032
reg MIXBF 24000
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ pluck: random degree of colour 10 over C3
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
```

</details>

## 56. script 8, line 2: kept

> Give it a longer, softer bloom—no, keep a tiny pick at the start, but let each note hang around much longer.

Softened the attack while keeping a tiny pick, and stretched each note into a much longer bloom.
```
reg ATK 6000
reg REL 28500
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 2 notes in 32 seconds, from D#3 to D#4; first notes D#4 D#3; most played D#4 x1, D#3 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +200.
    Settings changed: ATK 202 to 6000, REL 5000 to 28500.

The verdict: ATK 6000 keeps a tiny roughly 5 ms pick at the start, while REL 28500 extends each note’s tail to about 1.8 seconds, giving the requested much longer hang without altering the notes or echoes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13096
reg FOLD 5000
reg CUTOFF 22000
reg ATK 202
reg REL 5000
reg LFORATE 14032
reg MIXBF 24000
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: random degree of colour 10 over C3
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
> 1 L
```

</details>

## 57. script 8, line 3: kept

> Keep that pure minor-pentatonic tuning and make it more bluesy and vocal, as if the notes are being leaned into rather than played on a keyboard.

I kept the just minor-pentatonic tuning and made each note scoop up into pitch, with a softer attack and gentle drive for a bluesier, more vocal feel.
```
reg ATK 9000
reg DRIVE 3500
reg CXBLEND 8192
route ENV PITCH 384
block 0
> \ sparse pluck: colour 10 over C3, leaning up 1.5 semitones into tune
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + 384 - PITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 2 notes in 32 seconds, from D3 to D4; first notes D4 D3; most played D4 x1, D3 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +200, ENV to PITCH +384.
    Settings changed: ATK 6000 to 9000, CXBLEND 0 to 8192, DRIVE 0 to 3500.
    Set by the code as it played, as they ended: PITCH 13096 to 12712.

The verdict: The just-intonation colour-10 minor pentatonic is preserved, while each note starts 1.5 semitones flat and the envelope bends it up into tune; the slightly slower attack, added drive and oscillator blend further support the bluesy, vocal feel.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13096
reg FOLD 5000
reg CUTOFF 22000
reg ATK 6000
reg REL 28500
reg LFORATE 14032
reg MIXBF 24000
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: random degree of colour 10 over C3
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
> 1 L
```

</details>

## 58. script 8, line 4: kept

> Actually, don't scoop into every note; let most arrive cleanly, with just an occasional slow slide up from below.

Most plucks now land cleanly on pitch, while about one in five slides slowly up from three semitones below.
```
route ENV PITCH 0
block 0
> \ sparse pluck: colour 10 over C3, with an occasional slow scoop from below
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 +
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 2 notes in 32 seconds, from D#4 to F4; first notes D#4 F4; most played D#4 x1, F4 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +200, ENV to PITCH +0.
    Set by the code as it played, as they ended: PITCH 12712 to 16635.

The verdict: Most notes (80%) now arrive cleanly with the original attack, while 20% start three semitones below and use a slower attack to slide upward, leaving the echoes and other modulation unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 12712
reg FOLD 5000
reg CUTOFF 22000
reg ATK 9000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
route ENV PITCH 384
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over C3, leaning up 1.5 semitones into tune
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + 384 - PITCH !
> 1 GATE !
> 1 L
```

</details>

## 59. script 8, line 5: kept

> Now and then, hold a note and bend it smoothly into the next one, landing on the pure interval instead of stopping between the keys.

I added an occasional held legato note that glides smoothly to another pure colour interval, then returns to the sparse plucks.
```
block 0
> \ sparse pluck: colour 10 over C3, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR C3 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 1 notes in 32 seconds, from C4 to C4; first notes C4; most played C4 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +200, ENV to PITCH +768.
    Set by the code as it played, as they ended: ATK 9000 to 18000, PITCH 16635 to 15400.

The verdict: The occasional branch holds the note with LPG, glides smoothly to another just-intonation colour-10 note and lands exactly on it; the 32-second capture simply did not trigger that random branch.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 16635
reg FOLD 5000
reg CUTOFF 22000
reg ATK 9000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
route ENV PITCH 0
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over C3, with an occasional slow scoop from below
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 +
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 60. script 8, line 6: kept

> The echo wobble is making me seasick—take it almost out; sorry, leave the second echo drifting a little more than the first.

Reduced the first echo’s wobble to a trace and gave the second echo just a little more drift.
```
route LFO GPOS0 20
route LFO GPOS1 40
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 1 notes in 32 seconds, from C4 to C4; first notes C4; most played C4 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +20, ENV to PITCH +768, LFO to GPOS1 +40.

The verdict: The first echo’s wobble is reduced from 200 to 20, while the second echo gets a slightly stronger wobble of 40, with nothing else changed.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 15400
reg FOLD 5000
reg CUTOFF 22000
reg ATK 18000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 200
route ENV PITCH 768
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over C3, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR C3 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 61. script 8, line 7: kept

> Move those echoes further behind the playing and darken each repeat, so they feel like old tape rather than another melody.

I’ve pushed the two taps further behind the plucks and added darker, gently feeding-back tape repeats.
```
reg GPOS0 9830
reg GPOS1 16384
reg DLYLP 12000
reg DLYFB 18000
reg DLYMIX 12000
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 1 notes in 32 seconds, from C4 to C4; first notes C4; most played C4 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +20, ENV to PITCH +768, LFO to GPOS1 +40.
    Settings changed: DLYFB 0 to 18000, DLYLP 29165 to 12000, DLYMIX 0 to 12000, GPOS0 6144 to 9830, GPOS1 9216 to 16384.

The verdict: The buffer taps move from about 375/562 ms to 600/1000 ms behind the playing, while the added delay feedback and much lower loop low-pass make successive repeats darker and more tape-like without changing the melody.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 15400
reg FOLD 5000
reg CUTOFF 22000
reg ATK 18000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg BWFB 17000
reg GPOS0 6144
reg GPOS1 9216
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 20
route ENV PITCH 768
route LFO GPOS1 40
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over C3, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR C3 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 62. script 8, line 8: kept

> Drop the line into a lower register—wait, not that low; bring it back up enough to keep the bends clear and warm.

Lowered the pluck line by a perfect fourth, keeping it warm without losing the clarity of the bends.
```
block 0
> \ sparse pluck: colour 10 over G2, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR G2 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR G2 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 1 notes in 32 seconds, from G3 to G3; first notes G3; most played G3 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +20, ENV to PITCH +768, LFO to GPOS1 +40.
    Set by the code as it played, as they ended: PITCH 15400 to 14120.

The verdict: Both note roots move from C3 to G2, lowering the line by a moderate perfect fourth rather than an extreme octave drop, while the bends, glides, timing, and sound settings remain unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 15400
reg FOLD 5000
reg CUTOFF 22000
reg ATK 18000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg DLYFB 18000
reg DLYMIX 12000
reg DLYLP 12000
reg BWFB 17000
reg GPOS0 9830
reg GPOS1 16384
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 20
route ENV PITCH 768
route LFO GPOS1 40
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over C3, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR C3 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR C3 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 63. script 8, line 9: turned down

> Let a short phrase nearly repeat with small changes each time, and leave plenty of air before the last note sags gently downward.

A five-step Turing phrase now nearly repeats with small variations, leaving a full rest before the final note gently sags downward.
```
reg TMLEN 5
reg TMCHANCE 2500
block 0
> \ five-step near-repeating phrase; a rest, then the last note sags down
> SLO0 PITCH 0 ROUTE
> 0 LPG !
> 0 SLT0 !
> P0 @ 1 + 5 MOD P0 !
> 1 TMSTEP !
> P0 @ 3 = 1 JNZ
> TMOUT @ 5 MOD 10 COLOUR G2 + P1 !
> P1 @ PITCH !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> P0 @ 4 = 2 JZ
> P1 @ 768 + PITCH !
> ENV PITCH 768 NEG ROUTE
> 2 L
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 4 notes in 32 seconds, from A#2 to G#3; first notes C3 F3 G#3 A#2; most played C3 x1, F3 x1, G#3 x1, A#2 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +20, ENV to PITCH +0, LFO to GPOS1 +40, SLO0 to PITCH +0.
    Settings changed: TMCHANCE 4096 to 2500, TMLEN 16 to 5, TMOUT 25057 to 3171.
    Set by the code as it played, as they ended: ATK 18000 to 9000.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The near-repeating phrase and rest work, but the last note drops during its very short attack and then rises three semitones through the long release, instead of gently sagging downward.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 14120
reg FOLD 5000
reg CUTOFF 22000
reg ATK 18000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg DLYFB 18000
reg DLYMIX 12000
reg DLYLP 12000
reg BWFB 17000
reg GPOS0 9830
reg GPOS1 16384
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 20
route ENV PITCH 768
route LFO GPOS1 40
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over G2, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR G2 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR G2 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 64. script 8, line 9: turned down

> Let a short phrase nearly repeat with small changes each time, and leave plenty of air before the last note sags gently downward.

A five-note Turing-machine phrase now nearly repeats with small mutations, pauses for two beats, then ends on a held note that gently sags downward.
```
reg TMPUL 1
reg TMLEN 5
reg TMCHANCE 1200
remove route ENV PITCH
block 0
> \ five-note Turing phrase, two beats of air, then a held note that sags down
> P1 @ 1 + 8 MOD P1 !
> P1 @ 5 < 2 JZ
> TMOUT @ 7 AND 10 COLOUR G2 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> P0 @ PITCH !
> 1 GATE !
> 1 JMP
> 2 L
> P1 @ 7 = 1 JZ
> P0 @ 3 ST - PITCH !
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 20 a minute.
    Main voice: 4 notes in 32 seconds, from G2 to A#3; first notes A#3 F3 G2 A#2; most played A#3 x1, F3 x1, G2 x1, A#2 x1.
    Routes: ENV to FOLD +8000, LFO to GPOS0 +20, LFO to GPOS1 +40, ENV to PITCH +0.
    Settings changed: TMCHANCE 4096 to 1200, TMLEN 16 to 5, TMOUT 25057 to 3171, TMPUL 0 to 1.
    Set by the code as it played, as they ended: ATK 18000 to 9000.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The Turing machine advances during the two air steps and closing note, so each eight-step pass samples the five-bit loop at a different rotation and the next phrase changes its melodic order rather than nearly repeating; at 20 pulses/min the 24-second cycle also failed to establish a recurring phrase within the 32-second listen.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Tape Echo
desc Two read voices sit behind the write head as an always-running delay, one at 375 ms and one at 562 ms, with a little feedback. The LFO wobbles voice 0's position through the matrix, so every echo drifts in pitch like tape. The buffer records the voice aft
listen Pentatonic plucks followed by two wobbling echoes that smear into each other.
level 16384
pulser 0 on 1 rate 20
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 14120
reg FOLD 5000
reg CUTOFF 22000
reg ATK 18000
reg REL 28500
reg LFORATE 14032
reg CXBLEND 8192
reg MIXBF 24000
reg DRIVE 3500
reg DLYFB 18000
reg DLYMIX 12000
reg DLYLP 12000
reg BWFB 17000
reg GPOS0 9830
reg GPOS1 16384
reg GLVL0 26000
reg GLVL1 16000
reg GFLG0 1
reg GFLG1 1
reg BP0 15
route ENV FOLD 8000
route LFO GPOS0 20
route ENV PITCH 768
route LFO GPOS1 40
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ sparse pluck: colour 10 over G2, with scoops and occasional held legato glides
> 50 P 1 JZ
> 10 RND 10 COLOUR G2 + P0 !
> 9000 ATK !
> ENV PITCH 0 ROUTE
> 15 P 3 JZ
> P0 @ PITCH !
> 1 GATE !
> PITCH @ CV0 !
> 0 SLT0 !
> SLO0 PITCH 32767 ROUTE
> 0 PITCH !
> 20000 LPG !
> YIELD
> 24000 SLT0 !
> 10 RND 10 COLOUR G2 + CV0 !
> YIELD
> SLO0 PITCH 0 ROUTE
> CV0 @ PITCH !
> 0 LPG !
> 0 SLT0 !
> EXIT
> 3 L
> P0 @
> 20 P 2 JZ
> 768 -
> 18000 ATK !
> ENV PITCH 768 ROUTE
> 2 L
> PITCH !
> 1 GATE !
> 1 L
```

</details>

## 65. script 9, line 1: kept

> Clear away that shimmering grain cloud and leave me one clean, bright square-wave pluck, almost dry.

Cleared away the grain cloud, leaving a clean, bright square-wave pluck with a short tail and dry signal.
```
pulser 1 on 0 rate 540
pulser 2 on 0 rate 600
reg CUTOFF 26000
remove reg ATK
reg REL 16000
reg MIXBF 0
reg CXWAVE 16384
reg CXBLEND 32767
remove reg FOLD
remove route ENV FOLD
```

What FEZ played:

    Pulsers running: P0 at 45 a minute.
    Main voice: 12 notes in 32 seconds, from D#3 to A#4; first notes F4 G3 D#4 A#3 D#3 F4 A#4 G4 C4 C4 D#3 D#3; most played D#3 x3, F4 x2, C4 x2, G3 x1, D#4 x1, A#3 x1, A#4 x1, G4 x1.
    Settings changed: ATK 13495 to 1349, CUTOFF 20000 to 26000, CXBLEND 0 to 32767, CXWAVE 0 to 16384, FOLD 4000 to 0, MIXBF 30000 to 0, REL 27000 to 16000.
    Moving as it played: PITCH.

The verdict: The grain cloud is silenced, leaving the original minor-pentatonic melody as clean, bright, full-square-wave plucks with a short release and essentially no effects.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grain Cloud
desc Eight read voices cut long Hann-windowed grains out of the live buffer. Pulser 1 is aimed at GRN, so each of its ticks starts the next grain, round robin, about nine a second; each grain lasts 0.3 to 0.55 s, so four or five overlap at any moment. Pulser 2
listen Slow, soft notes smear into a continuous shimmering cloud of overlapping grains at related pitches.
level 16384
pulser 0 on 1 rate 45
pulser 1 on 1 rate 540
pulser 2 on 1 rate 600
pulser 3 on 0 rate 120
reg FOLD 4000
reg CUTOFF 20000
reg ATK 13495
reg REL 27000
reg MIXBF 30000
reg BUFMS 3000
reg GPOS1 4000
reg GPOS2 9000
reg GPOS3 14000
reg GPOS4 19000
reg GPOS5 24000
reg GPOS6 7000
reg GPOS7 21000
reg GLEN0 320
reg GLEN1 400
reg GLEN2 360
reg GLEN3 480
reg GLEN4 300
reg GLEN5 440
reg GLEN6 540
reg GLEN7 380
reg GLVL0 22000
reg GLVL1 22000
reg GLVL2 22000
reg GLVL3 22000
reg GLVL4 22000
reg GLVL5 22000
reg GLVL6 22000
reg GLVL7 22000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 2
reg BP0 9
reg BP1 4
route ENV FOLD 6000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ note: random degree of colour 10 over C3
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
block 1
> \ throw one random voice to a new spot 0.2 to 2.7 s behind the head (the buffer is 3 s), at a new rate from colour 10
> 28000 RND 2000 +  8 RND GPOS0 + !
> 10 RND 10 COLOUR C3 +  8 RND GRATE0 + !
```

</details>

## 66. script 9, line 2: turned down

> Now turn it into a fast chiptune arpeggio: eight crisp notes per bar at about 150 bpm, climbing C minor and falling back.

I replaced the cloud with a bright square-wave C-minor arpeggio that climbs and falls in crisp eighth notes at 150 BPM.
```
pulser 0 on 1 rate 300
reg BP0 1
reg CUTOFF 30000
remove reg REL
remove reg BP1
remove reg GRPUL
remove reg GLVL0
remove reg GLVL1
remove reg GLVL2
remove reg GLVL3
remove reg GLVL4
remove reg GLVL5
remove reg GLVL6
remove reg GLVL7
remove block 1
block 0
> \ eight-step C minor arpeggio, up and down
> C4 PITCH ! 1 GATE ! YIELD
> Eb4 PITCH ! 1 GATE ! YIELD
> G4 PITCH ! 1 GATE ! YIELD
> C5 PITCH ! 1 GATE ! YIELD
> G4 PITCH ! 1 GATE ! YIELD
> Eb4 PITCH ! 1 GATE ! YIELD
> C4 PITCH ! 1 GATE ! YIELD
> G3 PITCH ! 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 300 a minute.
    Main voice: 80 notes in 32 seconds, from G3 to C5; first notes C4 D#4 G4 C5 G4 D#4 C4 G3 C4 D#4 G4 C5; most played C4 x20, D#4 x20, G4 x20, C5 x10, G3 x10.
    Settings changed: BP0 9 to 1, BP1 4 to 0, CUTOFF 26000 to 30000, GLVL0 22000 to 0, GLVL1 22000 to 0, GLVL2 22000 to 0, GLVL3 22000 to 0, GLVL4 22000 to 0, GLVL5 22000 to 0, GLVL6 22000 to 0, GLVL7 22000 to 0, GRPUL 2 to 0, PRATE0 45 to 300, REL 16000 to 9000.
    Moving as it played: PITCH.

The verdict: It plays only 80 notes in 32 seconds—quarter-notes at 150 bpm, or four per bar instead of the requested eight—and its descent ends on G3 rather than returning cleanly to C4.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grain Cloud
desc Eight read voices cut long Hann-windowed grains out of the live buffer. Pulser 1 is aimed at GRN, so each of its ticks starts the next grain, round robin, about nine a second; each grain lasts 0.3 to 0.55 s, so four or five overlap at any moment. Pulser 2
listen Slow, soft notes smear into a continuous shimmering cloud of overlapping grains at related pitches.
level 16384
pulser 0 on 1 rate 45
pulser 1 on 0 rate 540
pulser 2 on 0 rate 600
pulser 3 on 0 rate 120
reg PITCH 13096
reg CUTOFF 26000
reg REL 16000
reg CXWAVE 16384
reg CXBLEND 32767
reg BUFMS 3000
reg GPOS1 4000
reg GPOS2 9000
reg GPOS3 14000
reg GPOS4 19000
reg GPOS5 24000
reg GPOS6 7000
reg GPOS7 21000
reg GLEN0 320
reg GLEN1 400
reg GLEN2 360
reg GLEN3 480
reg GLEN4 300
reg GLEN5 440
reg GLEN6 540
reg GLEN7 380
reg GLVL0 22000
reg GLVL1 22000
reg GLVL2 22000
reg GLVL3 22000
reg GLVL4 22000
reg GLVL5 22000
reg GLVL6 22000
reg GLVL7 22000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 2
reg BP0 9
reg BP1 4
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ note: random degree of colour 10 over C3
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
block 1
> \ throw one random voice to a new spot 0.2 to 2.7 s behind the head (the buffer is 3 s), at a new rate from colour 10
> 28000 RND 2000 +  8 RND GPOS0 + !
> 10 RND 10 COLOUR C3 +  8 RND GRATE0 + !
```

</details>

## 67. script 9, line 2: turned down

> Now turn it into a fast chiptune arpeggio: eight crisp notes per bar at about 150 bpm, climbing C minor and falling back.

Turned it into a bright square-wave C minor arpeggio that climbs and falls over eight crisp eighth-notes per bar at 150 bpm.
```
pulser 0 on 1 rate 300
reg REL 7000
reg SQ0 15360
reg SQ1 15616
reg SQ2 17152
reg SQ3 18432
reg SQ4 17920
reg SQ5 17152
reg SQ6 15616
reg SQ7 15360
reg SQEN 255
reg SQLEN 8
reg SQDRV 3
reg SQPUL 1
remove reg BP0
```

What FEZ played:

    Pulsers running: P0 at 300 a minute.
    Main voice: 80 notes in 32 seconds, from C4 to C5; first notes C4 C#4 G4 C5 A#4 G4 C#4 C4 C4 C#4 G4 C5; most played C4 x20, C#4 x20, G4 x20, C5 x10, A#4 x10.
    Settings changed: BP0 9 to 0, PRATE0 45 to 300, REL 16000 to 7000, SQ1 15872 to 15616, SQ2 16384 to 17152, SQ3 17152 to 18432, SQ4 17664 to 17920, SQ6 16384 to 15616, SQ7 15872 to 15360, SQOUT 15872 to 15360, SQPUL 0 to 1.
    Moving as it played: PITCH, SQOUT, SQSTEP.

The verdict: The climbing-and-falling C-minor shape is right, but 80 notes in 32 seconds makes each eight-note bar last 3.2 seconds—75 bpm in 4/4, half the requested tempo.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grain Cloud
desc Eight read voices cut long Hann-windowed grains out of the live buffer. Pulser 1 is aimed at GRN, so each of its ticks starts the next grain, round robin, about nine a second; each grain lasts 0.3 to 0.55 s, so four or five overlap at any moment. Pulser 2
listen Slow, soft notes smear into a continuous shimmering cloud of overlapping grains at related pitches.
level 16384
pulser 0 on 1 rate 45
pulser 1 on 0 rate 540
pulser 2 on 0 rate 600
pulser 3 on 0 rate 120
reg PITCH 13096
reg CUTOFF 26000
reg REL 16000
reg CXWAVE 16384
reg CXBLEND 32767
reg BUFMS 3000
reg GPOS1 4000
reg GPOS2 9000
reg GPOS3 14000
reg GPOS4 19000
reg GPOS5 24000
reg GPOS6 7000
reg GPOS7 21000
reg GLEN0 320
reg GLEN1 400
reg GLEN2 360
reg GLEN3 480
reg GLEN4 300
reg GLEN5 440
reg GLEN6 540
reg GLEN7 380
reg GLVL0 22000
reg GLVL1 22000
reg GLVL2 22000
reg GLVL3 22000
reg GLVL4 22000
reg GLVL5 22000
reg GLVL6 22000
reg GLVL7 22000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg GFLG4 1
reg GFLG5 1
reg GFLG6 1
reg GFLG7 1
reg GWIN 32767
reg GRPUL 2
reg BP0 9
reg BP1 4
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ note: random degree of colour 10 over C3
> 10 RND 10 COLOUR C3 + PITCH !
> 1 GATE !
block 1
> \ throw one random voice to a new spot 0.2 to 2.7 s behind the head (the buffer is 3 s), at a new rate from colour 10
> 28000 RND 2000 +  8 RND GPOS0 + !
> 10 RND 10 COLOUR C3 +  8 RND GRATE0 + !
```

</details>

## 68. script 10, line 1: kept

> Make these plucked instead of swelling in—quick attacks, with each note ringing and dying away on its own.

I’ve given the notes near-instant attacks and plucked tails, so each one rings out and fades on its own.
```
reg ATK 500
reg REL 27000
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 1 notes in 32 seconds, from D#5 to D#5; first notes D#5; most played D#5 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Settings changed: ATK 21592 to 500, REL 32000 to 27000.
    Set by the code as it played, as they ended: PITCH 15360 to 19205.

The verdict: ATK 500 gives an immediate, pluck-like attack, while REL 27000 lets each gated note ring for roughly 1.4 seconds and decay naturally, without changing the patch’s pitches, timing, or other parts.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg FOLD 1500
reg ATK 21592
reg REL 32000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in two: bright pentatonic (colour 13) over A flat, first octave
> 2 RND 0 =  1 JZ
>   5 RND 13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   5 RND 5 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   5 RND 10 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 69. script 10, line 2: kept

> Add some wavefolding for a woody, buzzy edge, but keep the lowpass gate rounded, not harsh.

I’ve increased the wavefolding for a woody buzz while leaving the lowpass gate and drive untouched for a rounded tone.
```
reg FOLD 6500
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 1 notes in 32 seconds, from D#5 to D#5; first notes D#5; most played D#5 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Settings changed: FOLD 1500 to 6500.

The verdict: Raising FOLD moderately from 1500 to 6500 adds a woody, buzzy harmonic edge while leaving the lowpass gate and its gentle envelope settings unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg PITCH 19205
reg FOLD 1500
reg ATK 500
reg REL 27000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in two: bright pentatonic (colour 13) over A flat, first octave
> 2 RND 0 =  1 JZ
>   5 RND 13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   5 RND 5 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   5 RND 10 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 70. script 10, line 3: kept

> Move the whole thing to D minor pentatonic, keeping those low, middle and high notes spread out like they are now.

Moved the low, middle and high notes to D minor pentatonic, keeping their octave spread.
```
block 0
> \ low note, one time in two: D minor pentatonic (colour 10), first octave
> 2 RND 0 =  1 JZ
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 1 notes in 32 seconds, from A4 to A4; first notes A4; most played A4 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Set by the code as it played, as they ended: PITCH 19205 to 17669.

The verdict: All three blocks now use colour 10 over D2 for D minor pentatonic, while the unchanged 0, 5 and 10 scale-degree offsets preserve the low, middle and high spacing and the timing remains untouched.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg PITCH 19205
reg FOLD 6500
reg ATK 500
reg REL 27000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in two: bright pentatonic (colour 13) over A flat, first octave
> 2 RND 0 =  1 JZ
>   5 RND 13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   5 RND 5 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   5 RND 10 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 71. script 10, line 4: kept

> Let the high notes ring a little longer and glassier, and keep the low ones short and woody.

The high notes now have longer, brighter, more folded tails, while the low notes are shorter, darker, and softer.
```
block 0
> \ low note, one time in two: D minor pentatonic (colour 10), first octave
> 2 RND 0 =  1 JZ
>   17000 REL !
>   1500 FOLD !
>   7000 CUTOFF !
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   27000 REL !
>   6500 FOLD !
>   12000 CUTOFF !
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   32000 REL !
>   14000 FOLD !
>   20000 CUTOFF !
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 1 notes in 32 seconds, from A4 to A4; first notes A4; most played A4 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Set by the code as it played, as they ended: CUTOFF 12000 to 20000, FOLD 6500 to 14000, REL 27000 to 32000.

The verdict: The original notes and pulser timing remain intact, while low notes get a shorter release, darker cutoff and less folding, and high notes get a longer release, brighter cutoff and more folding for the requested woody/glassy contrast.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg PITCH 17669
reg FOLD 6500
reg ATK 500
reg REL 27000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in two: D minor pentatonic (colour 10), first octave
> 2 RND 0 =  1 JZ
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 72. script 10, line 5: kept

> Bring the plucks in a bit more often, but keep the timing sparse and irregular, with no obvious pattern.

I made the plucks a little more frequent while keeping their sparse, irregular timing.
```
block 0
> \ low note, two times in three: D minor pentatonic (colour 10), first octave
> 3 RND 2 <  1 JZ
>   17000 REL !
>   1500 FOLD !
>   7000 CUTOFF !
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in two: second octave
> 2 RND 0 =  1 JZ
>   27000 REL !
>   6500 FOLD !
>   12000 CUTOFF !
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in two: third octave
> 2 RND 0 =  1 JZ
>   32000 REL !
>   14000 FOLD !
>   20000 CUTOFF !
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 2 notes in 32 seconds, from D2 to A4; first notes A4 D2; most played A4 x1, D2 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Set by the code as it played, as they ended: CUTOFF 20000 to 7000, FOLD 14000 to 1500, PITCH 17669 to 9728, REL 32000 to 17000.

The verdict: The note probabilities rise modestly—from 1/2 to 2/3 and from 1/3 to 1/2—while the unrelated pulser rates, pitch choices and other parts stay unchanged, so the plucks remain sparse and irregular; getting only two notes in one random 32-second stretch does not indicate a fault.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg PITCH 17669
reg FOLD 14000
reg CUTOFF 20000
reg ATK 500
reg REL 32000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in two: D minor pentatonic (colour 10), first octave
> 2 RND 0 =  1 JZ
>   17000 REL !
>   1500 FOLD !
>   7000 CUTOFF !
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in three: second octave
> 3 RND 0 =  1 JZ
>   27000 REL !
>   6500 FOLD !
>   12000 CUTOFF !
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in three: third octave
> 3 RND 0 =  1 JZ
>   32000 REL !
>   14000 FOLD !
>   20000 CUTOFF !
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 73. script 10, line 6: kept

> Push the old background wash right back and give the plucks a darker, slightly wobbly tape echo that fades away.

Pushed the buffer wash into the distance and gave the plucks a darker, gently wavering echo with a finite tail.
```
reg MIXBF 4000
reg BWFB 4000
reg DLYTIME 1622
reg DLYFB 14000
reg DLYMIX 12000
reg DLYLP 12000
reg DLYWOB 4000
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: 2 notes in 32 seconds, from D2 to A4; first notes A4 D2; most played A4 x1, D2 x1.
    Mod voice, at each beat of P0: C4 C4.
    Routes: ENV to CUTOFF +7000, LFO to MDCUT +8000.
    Settings changed: BWFB 15000 to 4000, DLYFB 8000 to 14000, DLYLP 24000 to 12000, DLYMIX 3000 to 12000, DLYTIME 869 to 1622, DLYWOB 0 to 4000, MIXBF 20000 to 4000.

The verdict: The changes push the buffer wash well back while making the delay more prominent, darker and gently wobbly, with moderate feedback so the echoes fade away.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Ambient Loops
desc A slow, Eno-style tape-loop piece. The voice is a soft sine with a long attack and release. Three pulsers at unrelated rates (every 6, 4.6 and 5.5 s) each call a block that plays a note only some of the time, from the bright major pentatonic (colour 13) o
listen Soft notes that keep returning at odd intervals, layering into a slowly shifting wash.
level 16384
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg PITCH 9728
reg FOLD 1500
reg CUTOFF 7000
reg ATK 500
reg REL 17000
reg LFORATE 10091
reg MIXCX 12000
reg MIXBF 20000
reg MDCUT 9000
reg MDLVL 4500
reg MDNZ 32767
reg DLYTIME 869
reg DLYFB 8000
reg DLYMIX 3000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 24000
reg BWFB 15000
reg BUFMS 8000
reg GPOS0 11877
reg GPOS1 17611
reg GPOS2 24984
reg GPOS3 31535
reg GLVL0 11000
reg GLVL1 11000
reg GLVL2 11000
reg GLVL3 11000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 7000
route LFO MDCUT 8000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, two times in three: D minor pentatonic (colour 10), first octave
> 3 RND 2 <  1 JZ
>   17000 REL !
>   1500 FOLD !
>   7000 CUTOFF !
>   5 RND 10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ middle note, one time in two: second octave
> 2 RND 0 =  1 JZ
>   27000 REL !
>   6500 FOLD !
>   12000 CUTOFF !
>   5 RND 5 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ high note, one time in two: third octave
> 2 RND 0 =  1 JZ
>   32000 REL !
>   14000 FOLD !
>   20000 CUTOFF !
>   5 RND 10 +  10 COLOUR  D2 +  PITCH !
>   1 GATE !
> 1 L
```

</details>

## 74. script 11, line 1: turned down

> Wake this up: make the notes short, rounded plucks instead of those slow swells, and pull the giant echo right back so I can hear the rhythm.

I’ve made the notes short, soft plucks and pulled the long echoes and tape returns back so the note pattern comes through clearly.
```
reg ATK 2500
reg REL 19000
reg MIXBF 3000
reg DLYTIME 1622
reg DLYFB 10000
reg DLYMIX 6000
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: no notes in 32 seconds.
    Routes: ENV to CUTOFF +6000.
    Settings changed: ATK 21592 to 2500, DLYFB 29000 to 10000, DLYMIX 17000 to 6000, DLYTIME 19929 to 1622, MIXBF 16000 to 3000, REL 32000 to 19000.
    Set by the code as it played, as they ended: DLYIN 22000 to 18232.

The verdict: The shorter envelope and reduced echo suit rounded plucks, but the sparse random triggering was left unchanged and no main-voice notes sounded in 32 seconds, so the patch still does not wake up or reveal a rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Deep Loop
desc Frippertronics at ambient speed. The voice is a soft sine with a long attack and release, played rarely, by two pulsers (every 6 and 4.6 s) whose blocks act one time in three and one time in four, from the bright major pentatonic over A flat. The tape del
listen Soft notes that return minutes later, dimmer and softer, layering into a drifting wash that swells and thins.
level 24000
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg FOLD 1500
reg ATK 21592
reg REL 32000
reg LFORATE 9303
reg MIXCX 12000
reg MIXBF 16000
reg DLYTIME 19929
reg DLYFB 29000
reg DLYMIX 17000
reg DLYLP 18000
reg DLYWOB 3000
reg DLYNZ 2500
reg DLYIN 22000
reg SPRMIX 9000
reg SPRDEC 24000
reg BWFB 12000
reg BUFMS 30000
reg GPOS0 9830
reg GPOS1 15291
reg GPOS2 22937
reg GPOS3 29490
reg GLVL0 9000
reg GLVL1 8000
reg GLVL2 7000
reg GLVL3 6000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 6000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in three: bright pentatonic (colour 13) over A flat, first octave
> 3 RND 0 =  1 JZ
>   5 RND 13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ higher note, one time in four: second octave
> 4 RND 0 =  1 JZ
>   5 RND 5 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ let the loop breathe, one time in four: a new input level for the delay, between 6000 and 22000
> 4 RND 0 =  1 JZ
>   16000 RND 6000 +  DLYIN !
> 1 L
```

</details>

## 75. script 11, line 1: turned down

> Wake this up: make the notes short, rounded plucks instead of those slow swells, and pull the giant echo right back so I can hear the rhythm.

Turned the slow swells into short, rounded plucks and reduced the echoes to a brief, quiet repeat, muting the long tape returns.
```
reg ATK 2000
reg REL 13000
reg MIXBF 0
reg DLYTIME 1622
reg DLYFB 9000
reg DLYMIX 5000
reg BWFB 0
```

What FEZ played:

    Pulsers running: P0 at 10 a minute, P1 at 13 a minute, P2 at 11 a minute.
    Main voice: no notes in 32 seconds.
    Routes: ENV to CUTOFF +6000.
    Settings changed: ATK 21592 to 2000, BWFB 12000 to 0, DLYFB 29000 to 9000, DLYMIX 17000 to 5000, DLYTIME 19929 to 1622, MIXBF 16000 to 0, REL 32000 to 13000.
    Set by the code as it played, as they ended: DLYIN 22000 to 18232.

The verdict: The shorter envelope and reduced echo are appropriate, but the slow, sparse random triggering was left unchanged, so the 32 seconds without notes means it still fails to produce an audible plucked rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Deep Loop
desc Frippertronics at ambient speed. The voice is a soft sine with a long attack and release, played rarely, by two pulsers (every 6 and 4.6 s) whose blocks act one time in three and one time in four, from the bright major pentatonic over A flat. The tape del
listen Soft notes that return minutes later, dimmer and softer, layering into a drifting wash that swells and thins.
level 24000
pulser 0 on 1 rate 10
pulser 1 on 1 rate 13
pulser 2 on 1 rate 11
pulser 3 on 0 rate 120
reg FOLD 1500
reg ATK 21592
reg REL 32000
reg LFORATE 9303
reg MIXCX 12000
reg MIXBF 16000
reg DLYTIME 19929
reg DLYFB 29000
reg DLYMIX 17000
reg DLYLP 18000
reg DLYWOB 3000
reg DLYNZ 2500
reg DLYIN 22000
reg SPRMIX 9000
reg SPRDEC 24000
reg BWFB 12000
reg BUFMS 30000
reg GPOS0 9830
reg GPOS1 15291
reg GPOS2 22937
reg GPOS3 29490
reg GLVL0 9000
reg GLVL1 8000
reg GLVL2 7000
reg GLVL3 6000
reg GFLG0 1
reg GFLG1 1
reg GFLG2 1
reg GFLG3 1
reg BP0 9
reg BP1 2
reg BP2 4
route ENV CUTOFF 6000
ca 30 10836 0 4
lz 8000 15300 4
block 0
> \ low note, one time in three: bright pentatonic (colour 13) over A flat, first octave
> 3 RND 0 =  1 JZ
>   5 RND 13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 1
> \ higher note, one time in four: second octave
> 4 RND 0 =  1 JZ
>   5 RND 5 +  13 COLOUR  Ab2 +  PITCH !
>   1 GATE !
> 1 L
block 2
> \ let the loop breathe, one time in four: a new input level for the delay, between 6000 and 22000
> 4 RND 0 =  1 JZ
>   16000 RND 6000 +  DLYIN !
> 1 L
```

</details>
