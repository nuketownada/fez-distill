# Review of run-2026-12-15b

Every answer the verdict saw, kept or turned down. For each: is it what the player asked for? Mark it right, wrong or unsure on the line provided; a wrong one marked kept is the verdict letting a mistake through. What FEZ played is described as the code describes it now, which for runs before 15 Dec 2026 is more than the verdict saw (it was not shown what the code set as it played).

## 1. script 12, line 1: kept

> Keep that dark drone, but clear away the scratchy, scattered bits so there’s just one low, steady sound.

I muted the grain cloud and stopped the scattered Lorenz-triggered notes, leaving only the low, steady drone.
```
remove reg MIXBF
lz 3904 15291 4
```

What FEZ played:

    Pulsers running: P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Settings changed: LZTRIG 1 to 4, MIXBF 2559 to 0.

The verdict: Removing MIXBF silences the scratchy buffer and grain layers, while disabling LZTRIG stops the scattered notes, leaving the low mod-voice drone playing steadily.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 0 rate 60
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 12000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 13311
reg MIXBF 2559
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 8000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 19904
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 7
reg BP1 2
reg BP2 8
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 1
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
```

</details>

## 2. script 12, line 2: kept

> Hold the same note with no more random notes dropping in; I want it to feel endless.

I’ve held the current note open indefinitely and stopped the random notes and grain jumps.
```
reg LPG 32767
reg BP0 4
reg BP1 0
```

What FEZ played:

    Pulsers running: P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Settings changed: BP0 7 to 4, BP1 2 to 0, LPG 0 to 32767.

The verdict: Full LPG holds the current note open indefinitely, while the random-note and grain-jump blocks are no longer triggered, leaving the drone and effects running without new random notes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 0 rate 60
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 12000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 13311
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 8000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 19904
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 7
reg BP1 2
reg BP2 8
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
```

</details>

## 3. script 12, line 3: kept

> Make it much more muffled to begin with, like it’s behind a heavy closed door.

I’ve darkened the drone, softened its harmonics, and dulled the echoes so it starts heavily muffled, as if behind a closed door.
```
reg CUTOFF 3500
reg FOLD 3500
reg MDCUT 2500
reg NZTONE 5000
reg DLYLP 8000
```

What FEZ played:

    Pulsers running: P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Settings changed: CUTOFF 12000 to 3500, DLYLP 19904 to 8000, FOLD 12000 to 3500, MDCUT 8000 to 2500, NZTONE 13311 to 5000.

The verdict: The lower voice and mod-voice cutoffs, darker noise and delay repeats, and reduced wavefolding all make the opening substantially more muffled without changing the patch’s notes or timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 0 rate 60
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 12000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 13311
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 8000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 19904
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
```

</details>

## 4. script 12, line 4: kept

> Now let that door open really slowly, taking about half a minute before the sound gets bright.

I’m opening the drone’s filters gradually, so it darkly blooms into brightness over about thirty seconds.
```
pulser 0 on 1 rate 120
reg BP4 1
block 4
> \ open the drone over about 30 seconds, then hold it bright
> CUTOFF @ 410 + 28000 MIN CUTOFF !
> MDCUT @ 425 + 28000 MIN MDCUT !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Settings changed: BP4 0 to 1, PRATE0 60 to 120.
    Moving as it played: CUTOFF, MDCUT.

The verdict: Block 4 runs twice a second, raising CUTOFF and MDCUT from their current values to 28000 in exactly 60 runs—about 30 seconds—then holding them there, while leaving the rest of the patch unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 0 rate 60
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 3500
reg CUTOFF 3500
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 5000
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 2500
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 8000
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
```

</details>

## 5. script 12, line 5: kept

> Keep the deep weight underneath as it brightens—I don’t want it to turn thin or sharp.

I softened the brightness ceiling and kept the drone’s filter darker, so it opens up without losing its deep weight or turning sharp.
```
block 4
> \ open the drone gradually, keeping the low weight full and smooth
> CUTOFF @ 410 + 24000 MIN CUTOFF !
> MDCUT @ 425 + 19000 MIN MDCUT !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Moving as it played: CUTOFF, MDCUT.

The verdict: The drone still brightens gradually, while the lower cutoff ceilings keep the C2 mod voice deep and full and prevent the texture from becoming thin or sharp.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 3500
reg CUTOFF 16620
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 5000
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 16100
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 8000
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg BP4 1
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
block 4
> \ open the drone over about 30 seconds, then hold it bright
> CUTOFF @ 410 + 28000 MIN CUTOFF !
> MDCUT @ 425 + 28000 MIN MDCUT !
```

</details>

## 6. script 12, line 6: kept

> Put it in a huge, soft room, with a long tail but no echo I can count.

I’ve moved it into a huge, soft Fezverb room with a long tail, and removed the countable tape echo.
```
reg SPRTYPE 32767
reg SPRDEC 30000
reg SPRMIX 20000
reg SPRTONE 30000
reg DLYMIX 0
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Settings changed: DLYMIX 24576 to 0, SPRDEC 16000 to 30000, SPRMIX 15360 to 20000, SPRTONE 28672 to 30000, SPRTYPE 0 to 32767.

The verdict: Fezverb with a large room size, long decay and increased wet level creates the huge, soft tail, while DLYMIX 0 removes the countable tape echoes without otherwise changing the patch.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 3500
reg CUTOFF 24000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 5000
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 19000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYMIX 24576
reg DLYLP 8000
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 15360
reg SPRWID 26624
reg SPRTONE 28672
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg BP4 1
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
block 4
> \ open the drone gradually, keeping the low weight full and smooth
> CUTOFF @ 410 + 24000 MIN CUTOFF !
> MDCUT @ 425 + 19000 MIN MDCUT !
```

</details>

## 7. script 12, line 7: kept

> Make the brightening drift a little rather than moving perfectly evenly, so it feels alive.

Made the brightening ebb and flow gently with the LFO instead of rising at a perfectly even rate.
```
block 4
> \ open the drone gradually, with a gentle LFO drift in the brightening
> CUTOFF @ 410 LFO @ 512 / + + 24000 MIN CUTOFF !
> MDCUT @ 425 LFO @ 512 / + + 19000 MIN MDCUT !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.

The verdict: The LFO now varies each brightening step by only about ±15%, so the cutoff ramps gently waver in speed without reversing direction, changing their limits, or affecting the notes and other parts.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 3500
reg CUTOFF 24000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 5000
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 19000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYLP 8000
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 20000
reg SPRDEC 30000
reg SPRWID 26624
reg SPRTONE 30000
reg SPRTYPE 32767
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg BP4 1
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
block 4
> \ open the drone gradually, keeping the low weight full and smooth
> CUTOFF @ 410 + 24000 MIN CUTOFF !
> MDCUT @ 425 + 19000 MIN MDCUT !
```

</details>

## 8. script 12, line 8: kept

> That’s it—let it sink back into darkness and open again in one slow, endless breath.

The drone now sinks into darkness and opens again in one slow, seamless breath.
```
reg CUTOFF 12000
reg MDCUT 12000
reg LFORATE 7000
route LFO CUTOFF 10000
route LFO MDCUT 7000
remove block 4
```

What FEZ played:

    Pulsers running: P0 at 120 a minute, P3 at 10 a minute.
    Main voice: no notes in 32 seconds.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LFO to CUTOFF +10000, LFO to MDCUT +7000.
    Settings changed: CUTOFF 24000 to 12000, LFORATE 26802 to 7000, MDCUT 19000 to 12000.

The verdict: The much slower LFO now makes both filters darken and reopen together in a continuous, gentle cycle, while the C2 drone, grain cloud and chaotic note behaviour remain intact.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Grainkrell
desc A dark, slowly moving texture. The buffer records the raw mixer, before the gate (BWSRC 3): a saw-like complex wave and noise that never stop, so the 5.6 s tape always holds a drone. Three continuous voices loop it backwards at three pitches (as recorded,
listen A drone first; the first note arrives only when the attractor first crosses zero, about half a minute in, and later ones at chaotic times, each one shifting the grain cloud. On the KEYS tab, hold white keys to swell notes in the same colour.
level 29696
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 1 rate 10
reg FOLD 3500
reg CUTOFF 24000
reg ATK 20000
reg REL 24000
reg CXWAVE 30000
reg CXBLEND 18
reg LPG 32767
reg MIXCX 17920
reg MIXNZ 18944
reg NZTONE 5000
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 19000
reg MDLVL 16000
reg DLYTIME 28124
reg DLYFB 30384
reg DLYLP 8000
reg DLYWOB 8704
reg DLYNZ 3072
reg DLYIN 13311
reg SPRMIX 20000
reg SPRDEC 30000
reg SPRWID 26624
reg SPRTONE 30000
reg SPRTYPE 32767
reg BWSRC 3
reg BUFMS 5600
reg GPOS0 5407
reg GPOS1 9101
reg GPOS2 9480
reg GPOS3 2411
reg GPOS4 1024
reg GPOS5 5349
reg GPOS6 9526
reg GPOS7 6389
reg GRATE1 14080
reg GRATE2 12288
reg GLEN3 300
reg GLEN4 250
reg GLEN5 350
reg GLEN6 300
reg GLEN7 250
reg GLVL0 13312
reg GLVL1 14848
reg GLVL2 22016
reg GLVL3 6144
reg GLVL4 8192
reg GLVL5 5632
reg GLVL6 3072
reg GLVL7 4608
reg GFLG0 10
reg GFLG1 10
reg GFLG2 10
reg GFLG3 8
reg GFLG4 8
reg GFLG5 8
reg GFLG6 8
reg GFLG7 8
reg GWIN 11392
reg BP0 4
reg BP2 8
reg BP4 1
reg KBMODE 1
reg KBTYPE 1
reg KBCOL 10
reg KBROOT 12800
ca 30 36653 0 4
lz 3904 15291 4
block 0
> \ a note at each zero crossing of the Lorenz X (LZTRIG fires pulser 1): colour 10, minor pentatonic, over D3
> LZX @ CXBLEND !     \ the attractor sets the timbre
> 8 RND 10 COLOUR D3 + PITCH !
> 1 GATE !
block 1
> \ at the same moment, every grain jumps to a new place in the first 1.7 s of the tape
> 10000 RND GPOS0 !
> 10000 RND GPOS1 !
> 10000 RND GPOS2 !
> 10000 RND GPOS3 !
> 10000 RND GPOS4 !
> 10000 RND GPOS5 !
> 10000 RND GPOS6 !
> 10000 RND GPOS7 !
block 2
> \ every 6 s (pulser 3): record over the tape again, from the head
> 1 BWTRIG !
block 3
> \ setup, run once at load: start the five looping grains (voices 3 to 7)
> 248 GTRIG !
block 4
> \ open the drone gradually, with a gentle LFO drift in the brightening
> CUTOFF @ 410 LFO @ 512 / + + 24000 MIN CUTOFF !
> MDCUT @ 425 LFO @ 512 / + + 19000 MIN MDCUT !
```

</details>

## 9. script 13, line 1: kept

> Can you make this sound like a tiny music box—soft, glassy notes, all with the same gentle bell sound instead of a new voice every time?

I replaced the random timbres with one soft, high FM bell voice and removed the drone for a tiny music-box sound.
```
remove block 0
pulser 1 on 0 rate 60
reg CUTOFF 27000
reg ATK 300
reg REL 27000
reg FMAMT 7000
reg CXWAVE 0
reg CXBLEND 4096
reg FOLD 0
reg DRIVE 0
reg MDPITCH 20224
reg MDTRACK 32767
reg MDLVL 0
reg DLYMIX 10000
reg SPRMIX 10000
block 1
> \ soft music-box notes with one gentle bell timbre
> 10 RND 12 COLOUR C5 + PITCH !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 32 notes in 32 seconds, from C5 to G#6; first notes F6 G5 E6 G#5 E5 F6 G#6 G6 C6 C6 E5 E5; most played E5 x6, F6 x5, G5 x4, E6 x4, G#5 x3, C6 x3, C5 x3, G#6 x2, G6 x2.
    Settings changed: ATK 23346 to 300, CUTOFF 7952 to 27000, CXBLEND 11851 to 4096, CXWAVE 26007 to 0, DLYMIX 16384 to 10000, DRIVE 27667 to 0, FMAMT 6257 to 7000, MDLVL 18000 to 0, MDPITCH 9216 to 20224, MDTRACK 0 to 32767, REL 23874 to 27000, SPRMIX 16384 to 10000.
    Moving as it played: PITCH.

The verdict: The random-timbre loop is removed, and the higher notes now share a fixed FM bell timbre with a quick attack, long release and gentler effects, giving the consistent soft, glassy music-box sound requested.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Random Tone
desc A new random voice every two seconds. Pulser 1 (60 a minute) runs block 0, which writes a random value into each of eight voice registers, one after another, by looping over a counter in S0 and reading the register list from the FOLD address up, then rand
listen Every note has a different timbre, some bright, some dull, some fat with drive, over a low drone and a smeared echo.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 1 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13563
reg CUTOFF 7952
reg ATK 23346
reg REL 23874
reg LFORATE 29675
reg LFOWAVE 16991
reg FMAMT 6257
reg CXWAVE 26007
reg CXBLEND 11851
reg CV1 32767
reg DRIVE 27667
reg MDPITCH 9216
reg MDWAVE 30000
reg MDCUT 12694
reg MDLVL 18000
reg DLYTIME 2048
reg DLYFB 16384
reg DLYMIX 16384
reg DLYLP 32767
reg SPRMIX 16384
reg SPRDEC 32767
reg SPRTYPE 32767
reg S1 102
reg S2 32767
reg S4 32767
reg S9 32767
reg BP0 14
reg BP1 1
ca 30 10836 0 4
lz 8000 15291 4
block 0
> \ loop to write random values to all the voice parameters.
> 8 S0 !
> 1 L
> S0 @ DUP 2 JZ
> FOLD + 
> 32767 RND SWAP !
> S0 DEC 1 JMP
> 2 L
> \ tweak the mix drive too
> 32767 RND DRIVE !
> DROP
block 1
> 10 RND 12 COLOUR C3 + PITCH !
> 1 GATE !
> \ setup delays.
> 32767 SPRTYPE !
> 16384 DUP DUP DUP SPRMIX ! DLYMIX ! DLYFB ! 3 SHR DLYTIME !
> \ drone voice
> C2 MDPITCH !
> 18000 MDLVL !
> 30000 MDWAVE !
> 2000 12000 RND + MDCUT !
```

</details>

## 10. script 13, line 2: kept

> Slow it down and give it a short, sweet tune that goes round and round, with little rests so I can hear each note.

Slowed the pulse and replaced the random notes with a gentle eight-step melody, two rests, and shorter note tails.
```
pulser 0 on 1 rate 90
reg REL 19000
block 1
> \ short sweet looping tune, with rests
> C5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> YIELD
> A5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> YIELD
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 17 notes in 32 seconds, from C5 to A5; first notes C5 E5 G5 A5 G5 E5 C5 E5 G5 A5 G5 E5; most played G5 x6, E5 x5, C5 x3, A5 x3.
    Settings changed: PRATE0 120 to 90, REL 27000 to 19000.
    Moving as it played: PITCH.

The verdict: The slower 90/min pulser and shorter release space the notes out, while block 1 repeats a sweet six-note C-major phrase with two rest steps and leaves unrelated settings unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Random Tone
desc A new random voice every two seconds. Pulser 1 (60 a minute) runs block 0, which writes a random value into each of eight voice registers, one after another, by looping over a counter in S0 and reading the register list from the FOLD address up, then rand
listen Every note has a different timbre, some bright, some dull, some fat with drive, over a low drone and a smeared echo.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 23587
reg CUTOFF 27000
reg ATK 300
reg REL 27000
reg LFORATE 29675
reg LFOWAVE 16991
reg FMAMT 7000
reg CXBLEND 4096
reg CV1 32767
reg MDPITCH 20224
reg MDWAVE 30000
reg MDCUT 12694
reg MDTRACK 32767
reg DLYTIME 2048
reg DLYFB 16384
reg DLYMIX 10000
reg DLYLP 32767
reg SPRMIX 10000
reg SPRDEC 32767
reg SPRTYPE 32767
reg S1 102
reg S2 32767
reg S4 32767
reg S9 32767
reg BP0 14
reg BP1 1
ca 30 10836 0 4
lz 8000 15291 4
block 1
> \ soft music-box notes with one gentle bell timbre
> 10 RND 12 COLOUR C5 + PITCH !
> 1 GATE !
```

</details>

## 11. script 13, line 3: kept

> Keep the tune close and small, but put it in a big empty room, with the echoes trailing off behind it.

Kept the tune close and small, while adding a wide, empty hall and longer, darker echo trails behind it.
```
reg DLYFB 24576
reg DLYMIX 12000
reg DLYLP 18000
reg SPRMIX 18000
reg SPRWID 32767
reg SPRTONE 26000
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 17 notes in 32 seconds, from C5 to A5; first notes C5 E5 G5 A5 G5 E5 C5 E5 G5 A5 G5 E5; most played G5 x6, E5 x5, C5 x3, A5 x3.
    Settings changed: DLYFB 16384 to 24576, DLYLP 32767 to 18000, DLYMIX 10000 to 12000, SPRMIX 10000 to 18000, SPRTONE 16384 to 26000, SPRWID 0 to 32767.
    Moving as it played: PITCH.

The verdict: The melody is untouched, while the larger, wider Fezverb and increased reverb mix create a spacious room, and the higher delay feedback with darker repeats makes the echoes trail off behind it.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Random Tone
desc A new random voice every two seconds. Pulser 1 (60 a minute) runs block 0, which writes a random value into each of eight voice registers, one after another, by looping over a counter in S0 and reading the register list from the FOLD address up, then rand
listen Every note has a different timbre, some bright, some dull, some fat with drive, over a low drone and a smeared echo.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 20224
reg CUTOFF 27000
reg ATK 300
reg REL 19000
reg LFORATE 29675
reg LFOWAVE 16991
reg FMAMT 7000
reg CXBLEND 4096
reg CV1 32767
reg MDPITCH 20224
reg MDWAVE 30000
reg MDCUT 12694
reg MDTRACK 32767
reg DLYTIME 2048
reg DLYFB 16384
reg DLYMIX 10000
reg DLYLP 32767
reg SPRMIX 10000
reg SPRDEC 32767
reg SPRTYPE 32767
reg S1 102
reg S2 32767
reg S4 32767
reg S9 32767
reg BP0 14
reg BP1 1
ca 30 10836 0 4
lz 8000 15291 4
block 1
> \ short sweet looping tune, with rests
> C5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> YIELD
> A5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> YIELD
```

</details>

## 12. script 13, line 4: kept

> Now make the echoes wobble a little, as if the music box is old and the mechanism isn't quite steady.

Added a gentle wow-and-flutter wobble to the echoes, like an ageing music-box mechanism.
```
reg DLYWOB 3500
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 17 notes in 32 seconds, from C5 to A5; first notes C5 E5 G5 A5 G5 E5 C5 E5 G5 A5 G5 E5; most played G5 x6, E5 x5, C5 x3, A5 x3.
    Settings changed: DLYWOB 0 to 3500.
    Moving as it played: PITCH.

The verdict: DLYWOB 3500 adds a subtle wow-and-flutter pitch wobble to the echoes, like an unsteady old mechanism, without changing the melody or other settings.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Random Tone
desc A new random voice every two seconds. Pulser 1 (60 a minute) runs block 0, which writes a random value into each of eight voice registers, one after another, by looping over a counter in S0 and reading the register list from the FOLD address up, then rand
listen Every note has a different timbre, some bright, some dull, some fat with drive, over a low drone and a smeared echo.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 20224
reg CUTOFF 27000
reg ATK 300
reg REL 19000
reg LFORATE 29675
reg LFOWAVE 16991
reg FMAMT 7000
reg CXBLEND 4096
reg CV1 32767
reg MDPITCH 20224
reg MDWAVE 30000
reg MDCUT 12694
reg MDTRACK 32767
reg DLYTIME 2048
reg DLYFB 24576
reg DLYMIX 12000
reg DLYLP 18000
reg SPRMIX 18000
reg SPRDEC 32767
reg SPRWID 32767
reg SPRTONE 26000
reg SPRTYPE 32767
reg S1 102
reg S2 32767
reg S4 32767
reg S9 32767
reg BP0 14
reg BP1 1
ca 30 10836 0 4
lz 8000 15291 4
block 1
> \ short sweet looping tune, with rests
> C5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> YIELD
> A5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> YIELD
```

</details>

## 13. script 13, line 5: kept

> Let the tune nearly repeat, but every few rounds have it forget one or two notes and put slightly sadder ones in their place.

The tune now repeats intact for three rounds, then forgets one or two notes every fourth round, flattening E or A for a sadder colour.
```
block 1
> \ sweet tune; every fourth round, one or two notes turn minor
> P0 INC
> P0 @ 4 MOD 0 = 1 JZ
> 1 3 RND + P1 !
> 2 JMP
> 1 L
> 0 P1 !
> 2 L
> C5 PITCH ! 1 GATE ! YIELD
> E5 Eb5 P1 @ 1 AND ? PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> YIELD
> A5 Ab5 P1 @ 2 AND ? PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> YIELD
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 17 notes in 32 seconds, from C5 to A5; first notes C5 E5 G5 A5 G5 E5 C5 E5 G5 A5 G5 E5; most played G5 x6, E5 x5, C5 x3, A5 x3.
    Moving as it played: PITCH.

The verdict: YES — The original melody, rests and timing remain intact, and every fourth round randomly replaces E5 and/or A5 with Eb5/Ab5, giving one or two slightly sadder notes while the other rounds repeat unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Random Tone
desc A new random voice every two seconds. Pulser 1 (60 a minute) runs block 0, which writes a random value into each of eight voice registers, one after another, by looping over a counter in S0 and reading the register list from the FOLD address up, then rand
listen Every note has a different timbre, some bright, some dull, some fat with drive, over a low drone and a smeared echo.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 60
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 20224
reg CUTOFF 27000
reg ATK 300
reg REL 19000
reg LFORATE 29675
reg LFOWAVE 16991
reg FMAMT 7000
reg CXBLEND 4096
reg CV1 32767
reg MDPITCH 20224
reg MDWAVE 30000
reg MDCUT 12694
reg MDTRACK 32767
reg DLYTIME 2048
reg DLYFB 24576
reg DLYMIX 12000
reg DLYLP 18000
reg DLYWOB 3500
reg SPRMIX 18000
reg SPRDEC 32767
reg SPRWID 32767
reg SPRTONE 26000
reg SPRTYPE 32767
reg S1 102
reg S2 32767
reg S4 32767
reg S9 32767
reg BP0 14
reg BP1 1
ca 30 10836 0 4
lz 8000 15291 4
block 1
> \ short sweet looping tune, with rests
> C5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> YIELD
> A5 PITCH ! 1 GATE ! YIELD
> G5 PITCH ! 1 GATE ! YIELD
> E5 PITCH ! 1 GATE ! YIELD
> YIELD
```

</details>

## 14. script 14, line 1: kept

> Start with one tiny burst of noise: a dry, papery click with a hard edge and a fast, darkening tail, and no audible oscillator tone underneath it.

Played one dry, papery noise click with a hard attack and a short tail that darkens as it fades, with the oscillator muted.
```
block 0
> \ one dry papery noise click; no oscillator tone
> 0 MIXCX !
> 32767 MIXNZ !
> 28000 NZTONE !
> 26000 CUTOFF !
> 1349 ATK !
> 10500 REL !
> 1 GATE !
reg RUN 0
```

What FEZ played:

    Pulsers running: none.
    Main voice: 1 notes in 32 seconds, from C4 to C4; first notes C4; most played C4 x1.
    Set by the code as it played, as they ended: CUTOFF 12000 to 26000, MIXCX 32767 to 0, MIXNZ 0 to 32767, NZTONE 32767 to 28000, REL 9000 to 10500.

The verdict: The single gated noise burst has no oscillator in the mix, a 1 ms attack, a very short release that darkens as the lowpass gate closes, and no delay or reverb, so it produces one dry, papery click as requested.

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

## 15. script 14, line 2: turned down

> Now scatter those clicks into a sparse, lopsided rhythm with plenty of silence, so it feels like scattered debris rather than a beat.

Set the clicks running with long silences and unpredictable, widely scattered bursts rather than a regular beat.
```
pulser 0 on 1 rate 240
block 0
> \ sparse scattered papery noise clicks; no oscillator tone
> 0 MIXCX !
> 32767 MIXNZ !
> 28000 NZTONE !
> 26000 CUTOFF !
> 1349 ATK !
> 10500 REL !
> 15 P 1 JZ
> 1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute.
    Main voice: no notes in 32 seconds.
    Settings changed: PRATE0 120 to 240.

The verdict: Pulser 0 was switched on but never wired to block 0 (for example, with `1 BP0 !`), so the click code never runs and the result is silence rather than sparse, scattered clicks.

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
reg CUTOFF 26000
reg REL 10500
reg MIXCX 0
reg MIXNZ 32767
reg NZTONE 28000
ca 30 10836 0 4
lz 8000 15291 4
block 0
> \ one dry papery noise click; no oscillator tone
> 0 MIXCX !
> 32767 MIXNZ !
> 28000 NZTONE !
> 26000 CUTOFF !
> 1349 ATK !
> 10500 REL !
> 1 GATE !
```

</details>

## 16. script 14, line 2: turned down

> Now scatter those clicks into a sparse, lopsided rhythm with plenty of silence, so it feels like scattered debris rather than a beat.

I set the papery clicks running in a sparse, lopsided 16-step pattern, with clustered hits and long silent gaps.
```
pulser 0 on 1 rate 180
reg S0 2307
block 0
> \ sparse lopsided dry noise clicks; no oscillator tone
> 0 MIXCX !
> 32767 MIXNZ !
> 28000 NZTONE !
> 26000 CUTOFF !
> 1349 ATK !
> 10500 REL !
> S0 @ 1 AND 1 JZ
> 1 GATE !
> 1 L
> S0 @ 1 ROR S0 !
```

What FEZ played:

    Pulsers running: P0 at 180 a minute.
    Main voice: no notes in 32 seconds.
    Settings changed: PRATE0 120 to 180, S0 0 to 2307.

The verdict: Pulser 0 is running but was never wired to block 0 (`BP0` is still 0), so the rhythm code never executes and no clicks play; the patch needs `1 BP0 !`.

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
reg CUTOFF 26000
reg REL 10500
reg MIXCX 0
reg MIXNZ 32767
reg NZTONE 28000
ca 30 10836 0 4
lz 8000 15291 4
block 0
> \ one dry papery noise click; no oscillator tone
> 0 MIXCX !
> 32767 MIXNZ !
> 28000 NZTONE !
> 26000 CUTOFF !
> 1349 ATK !
> 10500 REL !
> 1 GATE !
```

</details>

## 17. script 15, line 1: turned down

> Thin this out: keep the glassy pings, but lose the constant grain spray so I can hear a short minor-pentatonic call with real silence around it.

Removed the constant grain spray, kept one glassy grain per pentatonic note, and spaced the short calls with silent gaps and shorter echoes.
```
reg DLYFB 7000
reg SPRDEC 14000
block 0
> \ pulser 0: step the automaton for a short call, then leave a long silence; no grain spray
> CTR @ 64 MOD 12 < 1 JZ
> 1 CASTEP !
> 1 L
block 1
> \ a cell is born (pulser 1): a minor-pentatonic note and one glassy grain from a new place
> CTR @ S0 @ AND 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
> 8 GTRIG !
```

What FEZ played:

    Pulsers running: P0 at 290 a minute, P3 at 20 a minute.
    Main voice: 5 notes in 32 seconds, from C3 to F3; first notes C3 D#3 F3 F3 C3; most played C3 x2, F3 x2, D#3 x1.
    Mod voice, at each beat of P0: C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2 C2.
    Routes: LZX to NZTONE +8224, LFO to MDLVL +16223.
    Settings changed: DLYFB 20672 to 7000, SPRDEC 24192 to 14000.
    Set by the code as it played, as they ended: S0 7 to 10.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3, PITCH.

The verdict: The grain spray is gone and the calls use minor pentatonic, but the always-running C2 mod voice still sounds through the LFO→MDLVL route, so the gaps between calls are not real silence.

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

## 18. script 15, line 1: turned down

> Thin this out: keep the glassy pings, but lose the constant grain spray so I can hear a short minor-pentatonic call with real silence around it.

I removed the constant grain spray and underlying mod-voice swell, slowed the note pattern, and kept one glassy grain ping with each sparse minor-pentatonic note.
```
pulser 0 on 1 rate 80
remove route LFO MDLVL
block 0
> \ every tick (pulser 0): step the cellular automaton, leaving space between notes
> 1 CASTEP !
block 1
> \ a cell is born (pulser 1): a note from colour 10 above C3 or F3, with one glassy grain ping
> CTR @ S0 @ AND 10 COLOUR S1 @ + PITCH !
> 1 GATE !
> BWLEN @ RND GPOS3 !
> 8 GTRIG !
```

What FEZ played:

    Pulsers running: P0 at 80 a minute, P3 at 20 a minute.
    Main voice: 4 notes in 32 seconds, from C3 to F3; first notes F3 F3 C3 C3; most played F3 x2, C3 x2.
    Routes: LZX to NZTONE +8224.
    Settings changed: PRATE0 290 to 80.
    Set by the code as it played, as they ended: PITCH 14085 to 12288, S0 7 to 12.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, GPOS3.

The verdict: The constant grain spray is gone, but the result is only four isolated C3/F3 root notes in 32 seconds, so the slowed automaton and random note mask fail to produce the requested short minor-pentatonic call.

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

## 19. script 16, line 1: kept

> Stop the bassline. Leave a low drone.

Stopped the bass line and held C2 open as a low drone.
```
reg BP0 0
reg PITCH 8192
reg LPG 32767
```

What FEZ played:

    Pulsers running: P0 at 450 a minute, P1 at 20 a minute.
    Main voice: no notes in 32 seconds.
    Routes: ENV to CUTOFF +20000, ENV to FOLD +12000.
    Settings changed: BP0 13 to 0, LPG 0 to 32767, PITCH 15360 to 8192.
    Set by the code as it played, as they ended: S11 0 to 7, S12 3 to 6, S14 0 to 11.

The verdict: Disconnecting block 0 stops the bassline, and LPG 32767 holds the voice open as a continuous low C2 drone; the remaining pulser only mutates the now-unused bass pattern.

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

## 20. script 16, line 2: turned down

> Softer and darker. Let it drift.

Softened the bass, darkened its filter, and added a slow Lorenz drift to the cutoff.
```
reg FOLD 12000
reg MIXCX 23000
route LZX CUTOFF 3500
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C2 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 14 SHL 6500 + CUTOFF !
> 13 SHL 6000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 450 a minute, P1 at 20 a minute.
    Main voice: no notes in 32 seconds.
    Routes: ENV to CUTOFF +20000, ENV to FOLD +12000, LZX to CUTOFF +3500.
    Settings changed: FOLD 18000 to 12000, MIXCX 32767 to 23000.

The verdict: The main voice has gone silent—no notes in 32 seconds—so the edit removes the acid line rather than making it softer and darker, although the LZX-to-CUTOFF route does add drift.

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
reg PITCH 8192
reg FOLD 18000
reg ATK 202
reg REL 6000
reg LPG 32767
reg DLYTIME 345
reg DLYFB 12000
reg DLYMIX 5000
reg DLYLP 24000
reg S10 12
reg S11 7
reg S12 6
reg S13 7
reg S14 11
reg S15 10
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

## 21. script 16, line 2: turned down

> Softer and darker. Let it drift.

Softened the attack and folding, darkened the bass and accents, and added a slow filter drift.
```
reg FOLD 9000
reg ATK 1800
reg LFORATE 11000
route ENV CUTOFF 12000
route ENV FOLD 6000
route LFO CUTOFF 1600
block 0
> \ step counter in P0; the pattern is in S8..S15 (semitones)
> P0 @ DUP 1 + 8 MOD P0 !
> DUP S8 + @ ST C2 + PITCH !
> \ accent mask 0x92: shift it right by the step, keep bit 0
> 0x92 SWAP SHR 1 AND
> DUP 13 SHL 9000 + CUTOFF !
> 13 SHL 6000 + REL !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 450 a minute, P1 at 20 a minute.
    Main voice: no notes in 32 seconds.
    Routes: ENV to CUTOFF +12000, ENV to FOLD +6000, LFO to CUTOFF +1600.
    Settings changed: ATK 202 to 1800, FOLD 18000 to 9000, LFORATE 26802 to 11000.

The verdict: The main voice played no notes for 32 seconds, so the Acid Line stopped rather than becoming softer, darker and gently drifting.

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
reg PITCH 8192
reg FOLD 18000
reg ATK 202
reg REL 6000
reg LPG 32767
reg DLYTIME 345
reg DLYFB 12000
reg DLYMIX 5000
reg DLYLP 24000
reg S10 12
reg S11 7
reg S12 6
reg S13 7
reg S14 11
reg S15 10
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

## 22. script 17, line 1: kept

> Half that speed.

Slowed the automaton’s clock to half speed.
```
pulser 0 on 1 rate 120
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 6 notes in 32 seconds, from C3 to F4; first notes C3 F4 G3 A3 G3 G3; most played G3 x3, C3 x1, F4 x1, A3 x1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +9000.
    Settings changed: PRATE0 240 to 120.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: Pulser 0, which drives the automaton and therefore the note rate, was correctly halved from 240 to 120 pulses per minute, with everything else unchanged.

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

## 23. script 17, line 2: kept

> Make it a low C minor pentatonic melody.

Lowered the melody to C2 and changed its scale to C minor pentatonic.
```
block 1
> \ born cell: low C minor pentatonic pitch from the row, FM depth from the cell count
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 10 SHL FMAMT !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 9 notes in 32 seconds, from C2 to F3; first notes G2 C2 C2 C2 G2 A#2 D#2 C3 F3; most played C2 x3, G2 x2, A#2 x1, D#2 x1, C3 x1, F3 x1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +9000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: The melody now uses colour 10 (minor pentatonic) rooted at C2, and every reported note from C2 to F3 belongs to C minor pentatonic, with the rest of the patch unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 14085
reg FOLD 8000
reg CUTOFF 22000
reg ATK 67
reg REL 5000
reg FMAMT 13312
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
ca 30 998 3 1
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

## 24. script 17, line 3: kept

> Less splash. Softer, rounder notes.

I reduced the splash, softened the FM and wavefolding, and eased the attack for rounder notes.
```
route ENV MIXNZ 3500
reg FOLD 4000
reg ATK 2200
block 1
> \ born cell: low C minor pentatonic pitch from the row, gentler FM depth from the cell count
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 7 notes in 32 seconds, from C2 to F3; first notes F3 G2 A#2 C2 D#3 F3 F2; most played F3 x2, G2 x1, A#2 x1, C2 x1, D#3 x1, F2 x1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500.
    Settings changed: ATK 67 to 2200, FOLD 8000 to 4000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: The changes reduce the noise splash, lengthen the attack, and lower the folding and FM depth for softer, rounder notes while leaving the pitches and automaton timing intact.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 13563
reg FOLD 8000
reg CUTOFF 22000
reg ATK 67
reg REL 5000
reg FMAMT 7168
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
ca 30 55094 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: low C minor pentatonic pitch from the row, FM depth from the cell count
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 10 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 25. script 17, line 4: kept

> Let a few notes ring longer than the others.

I made one note in five ring much longer, while the rest keep their short droplet tails.
```
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 5000 27000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 11 notes in 32 seconds, from C2 to F3; first notes F3 F3 A#2 C2 D#2 D#2 C2 C3 D#3 A#2 C2; most played C2 x3, F3 x2, A#2 x2, D#2 x2, C3 x1, D#3 x1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500.
    Set by the code as it played, as they ended: REL 5000 to 27000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: Each note now has a 20% chance of using REL 27000 instead of 5000 before its gate fires, so a few notes ring much longer while the rest of the patch is unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 10491
reg FOLD 4000
reg CUTOFF 22000
reg ATK 2200
reg REL 5000
reg FMAMT 4608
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
route ENV MIXNZ 3500
ca 30 3634 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: low C minor pentatonic pitch from the row, gentler FM depth from the cell count
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 26. script 17, line 5: kept

> Add a quiet echo, darker each time it returns.

I softened the echo and lowered its feedback filter so each return is quieter and darker.
```
reg DLYMIX 3500
reg DLYLP 14000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 8 notes in 32 seconds, from C2 to D#3; first notes A#2 G2 C2 C2 D#3 D#2 D#2 F2; most played C2 x2, D#2 x2, A#2 x1, G2 x1, D#3 x1, F2 x1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500.
    Settings changed: DLYLP 24000 to 14000, DLYMIX 8000 to 3500.
    Set by the code as it played, as they ended: REL 27000 to 5000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: Lowering DLYMIX makes the existing echo quieter, and reducing DLYLP filters more treble on each feedback pass, so every return is darker without changing the notes or rhythm.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 9216
reg FOLD 4000
reg CUTOFF 22000
reg ATK 2200
reg REL 27000
reg FMAMT 4096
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
route ENV MIXNZ 3500
ca 30 12077 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 5000 27000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 27. script 17, line 6: kept

> A faint drone underneath, a fifth below.

I added a faint sine drone on G1, a fifth below the droplets’ C2 root.
```
reg MDPITCH 7936
reg MDLVL 5000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 5 notes in 32 seconds, from C2 to A#2; first notes C2 A#2 G2 C2 A#2; most played C2 x2, A#2 x2, G2 x1.
    Mod voice, at each beat of P0: G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500.
    Settings changed: MDLVL 0 to 5000, MDPITCH 12296 to 7936.
    Set by the code as it played, as they ended: REL 5000 to 27000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: MDLVL 5000 adds a faint, continuous mod-voice drone at G1 (7936), a perfect fifth below the melody’s C2 root, while leaving the existing pattern unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 10491
reg FOLD 4000
reg CUTOFF 22000
reg ATK 2200
reg REL 5000
reg FMAMT 4608
reg MDPITCH 12296
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 3500
reg DLYLP 14000
reg SPRMIX 20000
reg SPRDEC 20000
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 3500
ca 30 65066 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 5000 27000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 28. script 17, line 7: kept

> Let the brightness wander slowly.

Added a slow LFO sweep so the filter brightness gently wanders.
```
reg LFORATE 5000
route LFO CUTOFF 6000
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 8 notes in 32 seconds, from D#2 to F3; first notes F2 C3 A#2 G2 D#2 D#2 F3 F2; most played F2 x2, D#2 x2, C3 x1, A#2 x1, G2 x1, F3 x1.
    Mod voice, at each beat of P0: G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500, LFO to CUTOFF +6000.
    Settings changed: LFORATE 26802 to 5000.
    Set by the code as it played, as they ended: REL 27000 to 5000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: The slow LFO now gently moves CUTOFF up and down, making the brightness wander without changing the patch’s notes, rhythm, or other behaviour.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 11821
reg FOLD 4000
reg CUTOFF 22000
reg ATK 2200
reg REL 27000
reg FMAMT 4608
reg MDPITCH 7936
reg MDLVL 5000
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 3500
reg DLYLP 14000
reg SPRMIX 20000
reg SPRDEC 20000
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 3500
ca 30 63558 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 5000 27000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 29. script 17, line 8: kept

> Now sparser, with a wider room and longer tails.

I slowed the droplets, lengthened the note and echo tails, and opened the reverb almost fully wide.
```
pulser 0 on 1 rate 80
reg DLYFB 19000
reg SPRDEC 26000
reg SPRWID 30000
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 9000 30000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 80 a minute.
    Main voice: 6 notes in 32 seconds, from C2 to A#2; first notes C2 C2 A#2 D#2 A#2 F2; most played C2 x2, A#2 x2, D#2 x1, F2 x1.
    Mod voice, at each beat of P0: G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1 G1.
    Routes: ENV to CUTOFF +8000, CADENS to CUTOFF +12000, CADENS to FOLD +6000, ENV to MIXNZ +3500, LFO to CUTOFF +6000.
    Settings changed: DLYFB 14000 to 19000, PRATE0 120 to 80, SPRDEC 20000 to 26000, SPRWID 0 to 30000.
    Moving as it played: CABIT, CACOUNT, CADENS, CAROW, FMAMT, PITCH.

The verdict: The slower automaton clock makes the drops sparser, while the longer release, delay feedback and reverb decay extend the tails and the much higher SPRWID widens the room without changing the patch’s musical behaviour.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Rule 30 Rain
desc The cellular automaton plays the instrument. Pulser 0 steps it; whenever its tap cell is born, the device fires pulser 1, which reads the row as a pitch and sets FM depth from the cell count. If the row dies, block 0 reseeds it.
listen Irregular droplets in colour 13, brighter when the automaton is crowded. The envelope also opens the noise input of the mixer, so each drop starts with a little splash.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 10491
reg FOLD 4000
reg CUTOFF 22000
reg ATK 2200
reg REL 5000
reg LFORATE 5000
reg FMAMT 5120
reg MDPITCH 7936
reg MDLVL 5000
reg DLYTIME 450
reg DLYFB 14000
reg DLYMIX 3500
reg DLYLP 14000
reg SPRMIX 20000
reg SPRDEC 20000
reg BP0 13
reg BP1 2
route ENV CUTOFF 8000
route CADENS CUTOFF 12000
route CADENS FOLD 6000
route ENV MIXNZ 3500
route LFO CUTOFF 6000
ca 30 62367 3 1
lz 8000 15300 4
block 0
> \ clock: reseed if the row died, then one generation
> CACOUNT @ 1 JNZ  0x0100 CAROW !  1 L
> 1 CASTEP !
block 1
> \ born cell: row picks the pitch, cell count sets FM; a few notes ring longer
> 5000 27000 20 P ? REL !
> CAROW @ 7 AND 10 COLOUR C2 + PITCH !
> CACOUNT @ 9 SHL FMAMT !
> 1 GATE !
block 9
> \ setup: tap cell 3 fires pulser 1
> 3 CATAP !  1 CATRIG !  30 CARULE !
```

</details>

## 30. script 18, line 1: kept

> Take the urgency out of those offbeat stabs—make them a single spare melody, but keep that long, smeary echo behind it.

I thinned the offbeat rhythm to two notes per cycle and reshaped the line into a sparse four-note melody, leaving the long, smeary delay untouched.
```
block 0
> \ spare 16-step melody: two notes per cycle, one voice
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   P0 @ DUP 1 + 4 MOD P0 !
>   S4 + @ ST S3 @ + PITCH !
>   1 GATE !
> 1 L
reg S5 7
reg S6 3
reg S7 0
block 9
> \ setup: root A2, melody intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  7 S5 !  3 S6 !  0 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from F2 to E3; first notes A2 E3 C3 A2 F2 C3 A#2 G2; most played A2 x2, C3 x2, E3 x1, F2 x1, A#2 x1, G2 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: S5 3 to 7, S6 7 to 3, S7 10 to 0.
    Set by the code as it played, as they ended: S3 11520 to 10240.
    Moving as it played: PITCH.

The verdict: The sparser two-note mask and reordered intervals turn the stabs into a quiet, monophonic melody, while the long feedback delay, LFO wobble and spring reverb remain unchanged.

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

## 31. script 18, line 2: kept

> Actually, don't sequence the melody at all; let the Lorenz attractor steer it so it wanders without ever quite repeating.

Replaced the sequenced melody with wandering Lorenz-driven minor-pentatonic notes, keeping the offbeat rhythm and changing roots.
```
block 0
> \ offbeat stabs; Lorenz X steers notes without a repeating sequence
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   LZX @ 4096 / 0x12 SCALE S3 @ + PITCH !
>   1 GATE !
> 1 L
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from A1 to G2; first notes A1 A1 D2 D2 C2 A#1 G2 F2; most played A1 x2, D2 x2, C2 x1, A#1 x1, G2 x1, F2 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Moving as it played: PITCH, S3.

The verdict: The old melodic step sequence is gone: LZX now chooses minor-pentatonic notes around the existing moving root, while the offbeat stab rhythm and effects remain intact, giving a non-repeating, wandering melody.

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
reg PITCH 11008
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
reg S5 7
reg S6 3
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
> \ spare 16-step melody: two notes per cycle, one voice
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
> \ setup: root A2, melody intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  7 S5 !  3 S6 !  0 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 32. script 18, line 3: turned down

> Keep every note in A minor... wait, A minor pentatonic—that's the sound I mean, with nothing sour creeping in.

Kept the melodic movement, but every stab now snaps to A minor pentatonic so no outside notes slip through.
```
reg QON 1
reg QSCALE 18
reg QROOT 10240
```

What FEZ played:

    Pulsers running: P0 at 240 a minute, P1 at 15 a minute.
    Main voice: 8 notes in 32 seconds, from A1 to G2; first notes A1 A1 D2 D2 C2 A#1 G2 F2; most played A1 x2, D2 x2, C2 x1, A#1 x1, G2 x1, F2 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Settings changed: QON 0 to 1, QROOT 15360 to 10240, QSCALE 0 to 18.
    Moving as it played: PITCH, S3.

The verdict: The minor-pentatonic quantiser is rooted at E2 (`QROOT 10240`) instead of A2 (`11520`), so it does not keep every note in A minor pentatonic, with A♯ and F still sounding off-scale.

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
reg PITCH 10496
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
reg S5 7
reg S6 3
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
> \ offbeat stabs; Lorenz X steers notes without a repeating sequence
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   LZX @ 4096 / 0x12 SCALE S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, melody intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  7 S5 !  3 S6 !  0 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 33. script 18, line 3: turned down

> Keep every note in A minor... wait, A minor pentatonic—that's the sound I mean, with nothing sour creeping in.

Locked every stab to A minor pentatonic by stopping the root progression on A.
```
pulser 1 on 0 rate 15
```

What FEZ played:

    Pulsers running: P0 at 240 a minute.
    Main voice: 8 notes in 32 seconds, from A1 to E2; first notes A1 A1 A1 A1 B1 A1 E2 D2; most played A1 x5, B1 x1, E2 x1, D2 x1.
    Routes: ENV to CUTOFF +18000, LFO to DLYTIME +52.
    Moving as it played: PITCH.

The verdict: Disabling pulser 1 merely freezes the saved root S3 at E2, so the melody is in E minor pentatonic—including the out-of-request B1—rather than A minor pentatonic; S3 must be reset to A2.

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
reg PITCH 10496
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
reg S5 7
reg S6 3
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
> \ offbeat stabs; Lorenz X steers notes without a repeating sequence
> P1 @ DUP 1 + 16 MOD P1 !
> 0x0404 SWAP SHR 1 AND  1 JZ
>   LZX @ 4096 / 0x12 SCALE S3 @ + PITCH !
>   1 GATE !
> 1 L
block 1
> \ next root from S12..S15 into the base pitch S3
> P0 @ DUP 1 + 4 MOD P0 !
> S12 + @ S3 !
block 9
> \ setup: root A2, melody intervals in S4..S7, roots in S12..S15
> A2 S3 !
> 0 S4 !  7 S5 !  3 S6 !  0 S7 !
> A2 S12 !  F2 S13 !  G2 S14 !  E2 S15 !
```

</details>

## 34. script 19, line 1: kept

> Keep that gentle glassy sound, but replace the endless wandering with an eight-note phrase that repeats, letting only an occasional note change each time round.

The glassy timbre stays, but the melody now repeats an eight-note phrase with only an occasional note changed by the Turing machine.
```
pulser 0 on 1 rate 120
reg TMPUL 1
reg TMLEN 8
reg TMCHANCE 1200
reg TMBITS 90
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR C4 + PITCH !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 120 a minute.
    Main voice: 32 notes in 32 seconds, from D#4 to F5; first notes F4 A#4 D#4 F4 C5 G4 D#5 C5 F4 A#4 D#4 F4; most played C5 x7, G4 x6, F5 x6, D#5 x5, F4 x4, A#4 x2, D#4 x2.
    Routes: LZX to CUTOFF +9000, LZY to FOLD +6000, ENV to CUTOFF +8000, ENV to MIXNZ +5000.
    Settings changed: LZTRIG 0 to 4, TMBITS 23235 to 90, TMCHANCE 4096 to 1200, TMLEN 16 to 8, TMOUT 25057 to 11565, TMPUL 0 to 1.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The eight-note C-minor-pentatonic phrase repeats as requested, with only occasional Turing-machine mutations, while the original timbre, modulation routes and effects remain intact.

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

## 35. script 19, line 2: kept

> That’s too hurried—slow it to about two notes a second. Actually, a little slower than that, so the spaces between the notes feel deliberate.

Slowed the melody to one and a half notes a second, giving the phrases more deliberate breathing room.
```
pulser 0 on 1 rate 90
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from D#4 to F5; first notes D#5 C5 G4 D#5 C5 G4 F5 F5 D#5 C5 G4 D#5; most played C5 x7, D#5 x6, G4 x5, F5 x2, F4 x2, A#4 x1, D#4 x1.
    Routes: LZX to CUTOFF +9000, LZY to FOLD +6000, ENV to CUTOFF +8000, ENV to MIXNZ +5000.
    Settings changed: PRATE0 120 to 90.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: Lowering pulser 0 from 120 to 90 pulses per minute slows the melody from two triggers per second to a more deliberate 1.5, while leaving the notes, timbre, and modulation unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 120
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 19707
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
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 222
route LZX CUTOFF 9000
route LZY FOLD 6000
route ENV CUTOFF 8000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR C4 + PITCH !
> 1 GATE !
```

</details>

## 36. script 19, line 3: kept

> Make the notes sound like soft struck bells with a longer fade—no, less clangy than bells; keep them rounded and delicate, like glass.

I softened the attack, greatly reduced the FM clang and wavefolding, and lengthened the release for rounded, delicate glass-like tones.
```
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg FOLD 1200
route LZY FOLD 1800
route ENV CUTOFF 5000
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from D#4 to F5; first notes F4 A#4 D#4 F4 C5 G4 D#5 C5 F4 A#4 D#4 F4; most played C5 x5, F4 x4, G4 x4, F5 x4, D#5 x3, A#4 x2, D#4 x2.
    Routes: LZX to CUTOFF +9000, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: ATK 135 to 2200, FMAMT 2500 to 450, FOLD 7000 to 1200, REL 12000 to 27000.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The slightly softened attack, much longer release, and reduced FM, wavefolding, and envelope-driven brightness make the notes rounder, more delicate, and longer-fading without changing the melody or timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 18432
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
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 90
route LZX CUTOFF 9000
route LZY FOLD 6000
route ENV CUTOFF 8000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR C4 + PITCH !
> 1 GATE !
```

</details>

## 37. script 19, line 4: kept

> Take away that constant brightness wobble; it’s distracting me from the changing notes. Wait—leave a faint trace of it, but keep the tone mostly still.

I’ve reduced the Lorenz filter wobble to a faint trace, leaving the tone mostly still.
```
route LZX CUTOFF 1500
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from D#4 to F5; first notes D#5 C5 G4 D#5 C5 G4 F5 F5 D#5 C5 G4 D#5; most played C5 x7, D#5 x6, G4 x5, F5 x2, F4 x2, A#4 x1, D#4 x1.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: Reducing only the LZX→CUTOFF route from 9000 to 1500 keeps a faint trace of the brightness wobble while making the tone mostly still, without changing the melody or its per-note envelope modulation.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 19707
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 222
route LZX CUTOFF 9000
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR C4 + PITCH !
> 1 GATE !
```

</details>

## 38. script 19, line 5: kept

> Move the whole phrase down an octave—no, that’s too low; bring it back up halfway and keep it there.

Transposed the whole phrase down six semitones, halfway toward the lower octave, and left it there.
```
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from A3 to B4; first notes B3 E4 A3 B3 F#4 C#4 A4 F#4 B3 E4 A3 B3; most played F#4 x5, B3 x4, C#4 x4, B4 x4, A4 x3, E4 x2, A3 x2.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: Changing only the root from C4 to F#3 transposes the whole phrase down six semitones—an octave down, then halfway back up—while preserving its scale, pattern, and timing.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 18432
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 90
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR C4 + PITCH !
> 1 GATE !
```

</details>

## 39. script 19, line 6: kept

> Add a long echo behind the phrase, with each repeat softer and darker than the last—not a huge wash, though; keep the original notes clearly in front.

Added a one-second echo with several softer, progressively darker repeats, keeping the wet level modest so the phrase stays upfront.
```
reg DLYTIME 2731
reg DLYFB 23000
reg DLYMIX 6500
reg DLYLP 15000
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from A3 to B4; first notes A4 F#4 C#4 A4 F#4 C#4 B4 B4 A4 F#4 C#4 A4; most played F#4 x7, A4 x6, C#4 x5, B4 x2, B3 x2, E4 x1, A3 x1.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: DLYFB 16000 to 23000, DLYLP 24000 to 15000, DLYMIX 9000 to 6500, DLYTIME 869 to 2731.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The one-second delay now has a longer, naturally decaying feedback trail, progressively darker repeats from the lower loop filter, and a reduced wet mix that keeps the original phrase clear and unchanged in front.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 18171
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 869
reg DLYFB 16000
reg DLYMIX 9000
reg DLYLP 24000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 222
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

</details>

## 40. script 19, line 7: kept

> Give that echo a little tape wobble—actually, much less than that; I want it to sound aged, not seasick.

I added just a touch of tape wow to the echo, enough to age it without making the pitch seasick.
```
reg DLYWOB 900
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from A3 to B4; first notes B3 E4 A3 B3 F#4 C#4 A4 F#4 B3 E4 A3 B3; most played F#4 x5, B3 x4, C#4 x4, B4 x4, A4 x3, E4 x2, A3 x2.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: DLYWOB 0 to 900.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: DLYWOB 900 adds a very subtle tape-style pitch waver to the echo—enough to suggest age without sounding seasick—while leaving everything else unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 16896
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 2731
reg DLYFB 23000
reg DLYMIX 6500
reg DLYLP 15000
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 90
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

</details>

## 41. script 19, line 8: kept

> Underneath it, add a barely audible drone on the same root—no pulse and no slow sweep, just one steady breath of tone with a little noise mixed in.

Added a very quiet, steady F♯ drone beneath the melody, with a little noise blended in.
```
reg MDPITCH 13824
reg MDLVL 3500
reg MDNZ 4500
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from A3 to B4; first notes A4 F#4 C#4 A4 F#4 C#4 B4 B4 A4 F#4 C#4 A4; most played F#4 x7, A4 x6, C#4 x5, B4 x2, B3 x2, E4 x1, A3 x1.
    Mod voice, at each beat of P0: F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: MDLVL 0 to 3500, MDNZ 0 to 4500, MDPITCH 3321 to 13824.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: The mod voice now sustains a quiet, ungated F#3—the melody’s root, below the played notes—with a little noise mixed in and no pulser or modulation route driving a sweep.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 18171
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 3321
reg DLYTIME 2731
reg DLYFB 23000
reg DLYMIX 6500
reg DLYLP 15000
reg DLYWOB 900
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 222
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

</details>

## 42. script 19, line 9: kept

> Open up a wide, spacious room around everything—sorry, half as much reverb as that; I still need to hear the moment a single note mutates.

I’ve put everything in a wide room, with a long but restrained reverb tail so each mutated note stays clear.
```
reg SPRTYPE 32767
reg SPRWID 32767
reg SPRDEC 24000
reg SPRMIX 8000
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from A3 to B4; first notes B3 E4 A3 B3 F#4 C#4 A4 F#4 B3 E4 A3 B3; most played F#4 x5, B3 x4, C#4 x4, B4 x4, A4 x3, E4 x2, A3 x2.
    Mod voice, at each beat of P0: F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: SPRDEC 20000 to 24000, SPRMIX 12000 to 8000, SPRTYPE 0 to 32767, SPRWID 0 to 32767.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: Fezverb, full stereo width and a longer decay create a wide, spacious room, while the reduced wet mix keeps individual note mutations clear and leaves the melody and timing unchanged.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 16896
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 13824
reg MDLVL 3500
reg MDNZ 4500
reg DLYTIME 2731
reg DLYFB 23000
reg DLYMIX 6500
reg DLYLP 15000
reg DLYWOB 900
reg SPRMIX 12000
reg SPRDEC 20000
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 90
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

</details>

## 43. script 19, line 10: kept

> Now lock the phrase for a while—no, don’t lock it completely; just make the mutations much rarer, so I can recognise it for several passes before anything turns.

Made the mutations much rarer without locking the phrase, so it should stay recognisable for many passes before turning.
```
reg TMCHANCE 180
```

What FEZ played:

    Pulsers running: P0 at 90 a minute.
    Main voice: 24 notes in 32 seconds, from C#4 to B4; first notes A4 F#4 C#4 A4 F#4 C#4 B4 B4 A4 F#4 C#4 A4; most played A4 x6, F#4 x6, C#4 x6, B4 x6.
    Mod voice, at each beat of P0: F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3 F#3.
    Routes: LZX to CUTOFF +1500, LZY to FOLD +1800, ENV to CUTOFF +5000, ENV to MIXNZ +5000.
    Settings changed: TMCHANCE 1200 to 180.
    Moving as it played: PITCH, TMBITS, TMOUT.

The verdict: Lowering TMCHANCE from 1200 to 180 preserves the eight-note phrase while making mutations much rarer rather than stopping them completely, and the observed repetitions confirm it stays recognisable across several passes.

Your view: right / wrong / unsure

<details><summary>The patch before</summary>

```
FEZ PATCH 7
name Lorenz Walk
desc The Lorenz attractor plays itself. Every time X crosses zero it fires pulser 0, which reads Z as a note index in colour 10 and plays it. X and Y are also routed to the filter and the folder, so the timbre wanders along the same orbit, and the envelope ope
listen A never-repeating melody that stays in one scale, with slow brightness drift.
level 16384
pulser 0 on 1 rate 90
pulser 1 on 0 rate 120
pulser 2 on 0 rate 120
pulser 3 on 0 rate 120
reg PITCH 18171
reg FOLD 1200
reg CUTOFF 15000
reg ATK 2200
reg REL 27000
reg FMAMT 450
reg NZTONE 12000
reg MDPITCH 13824
reg MDLVL 3500
reg MDNZ 4500
reg DLYTIME 2731
reg DLYFB 23000
reg DLYMIX 6500
reg DLYLP 15000
reg DLYWOB 900
reg SPRMIX 8000
reg SPRDEC 24000
reg SPRWID 32767
reg SPRTYPE 32767
reg BP0 15
reg TMPUL 1
reg TMCHANCE 1200
reg TMLEN 8
reg TMBITS 222
route LZX CUTOFF 1500
route LZY FOLD 1800
route ENV CUTOFF 5000
route ENV MIXNZ 5000
ca 30 10836 0 4
lz 11500 15300 4
block 0
> \ eight-note colour-10 phrase, with rare Turing-machine mutations
> TMOUT @ 7 AND 10 COLOUR F#3 + PITCH !
> 1 GATE !
```

</details>
