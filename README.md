<div align="center">
  <img src="logo.svg" alt="Tachometer with a sound wave" width="108" height="108">
  <h1>Car Engine Sound Library</h1>
  <p>55 distinct sounds and five alternate edits for racing games, driving simulators and interactive audio.<br>WAV · FLAC · MP3 &nbsp; / &nbsp; Commercial use allowed</p>
  <p><strong><a href="https://theworker02.github.io/car-engine-sound-library/">Listen and download individual sounds</a></strong> &nbsp; · &nbsp; <strong><a href="https://github.com/theworker02/car-engine-sound-library/releases/latest/download/starter-wav.zip">Download six starter WAVs</a></strong></p>
</div>

## Choose a download

No account, Git installation or audio plug-in required. Extract the ZIP and import the files you want from `audio/`.

| Pack | Contents | Download |
| --- | --- | ---: |
| **New in 1.1** | [Listen to the 15 additions](https://theworker02.github.io/car-engine-sound-library/#new) · Corvette blips, turbo pulls, K20A exhaust and more | [WAV · 30 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/new-wav.zip) |
| **Game starter** | Cammed V8 startup, idle and rev, plus a failed start, tire skid and electric motor | [WAV · 9 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/starter-wav.zip) |
| **WAV** | All 60 tracks as uncompressed PCM for editing and importing | [203 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/wav.zip) |
| **FLAC** | All 60 tracks with the same samples as the WAVs, compressed losslessly | [125 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/flac.zip) |
| **MP3** | All 60 tracks for quick listening and prototypes | [21 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/mp3.zip) |
| **Complete library** | All 180 audio files, offline player, catalog, credits and checksums | [349 MB](https://github.com/theworker02/car-engine-sound-library/releases/latest/download/car-engine-sounds.zip) |

For one sound, open the [player](https://theworker02.github.io/car-engine-sound-library/), filter by category or license, and choose **WAV**, **FLAC** or **MP3** under the playback controls. For offline use, extract the complete library and open `index.html` in a browser.

## Build a vehicle sound set

Start with the three Cammed V8 clips. They share a source recording, so the engine keeps its character as the player starts the car, waits and accelerates.

| Game event | Suggested clip | Playback |
| --- | --- | --- |
| Ignition | [V8 startup](https://theworker02.github.io/car-engine-sound-library/#cammed-v8-startup) | Play once. Crossfade the settled tail into idle. |
| Stationary | [V8 idle](https://theworker02.github.io/car-engine-sound-library/#cammed-v8-idle) | Choose a stable section and crossfade its endpoints before looping. |
| Throttle input | [V8 rev](https://theworker02.github.io/car-engine-sound-library/#cammed-v8-rev) | Trigger on a throttle tap. Avoid restarting it every frame. |
| Failed ignition | [Starter crank](https://theworker02.github.io/car-engine-sound-library/#failed-crank) | Stop on key release or transition to startup. |
| Wheel slip | [Tire screech](https://theworker02.github.io/car-engine-sound-library/#skid-01) | Scale volume with slip and fade out when traction returns. |
| Electric drive | [Motor whine](https://theworker02.github.io/car-engine-sound-library/#motor-whine) | Follow the recorded rise and coast-down for a scripted acceleration. |

For repeated blips, try the [Renault 19](https://theworker02.github.io/car-engine-sound-library/#renault-19). For a heavier exhaust, try the [WRX](https://theworker02.github.io/car-engine-sound-library/#wrx) or [Ford 460](https://theworker02.github.io/car-engine-sound-library/#ford-460). The collection includes 55 distinct selections and five alternate edits. No seamless loop points or calibrated RPM layers are supplied.

## Import into a game

Use WAV first. In **Unity**, drag the files into `Assets/` and assign a clip to an Audio Source. In **Godot**, place the files under `res://` and assign a stream to an AudioStreamPlayer3D. In **Unreal Engine**, import the WAVs into the Content Browser and preview the Sound Waves. Check the mix at low volume first. Levels and channel counts vary.

Files use 44.1 or 48 kHz. Some recordings came from Freesound MP3 previews. Their WAV and FLAC versions preserve the decoded audio without recovering detail lost in the original compression. See [recording notes and credits](CREDITS.md) for source quality, microphone placement and edits.

## Use and attribution

Both licenses allow commercial games. Check the label next to each sound in the [player](https://theworker02.github.io/car-engine-sound-library/) or the `license` field in [catalog.json](catalog.json).

| Material | License | What to include in your game |
| --- | --- | --- |
| 50 tracks from third-party recordings | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | No attribution required. Optional credits are in the catalog. |
| Cammed V8, seven Vital performances, player, logo and documentation | [MIT](LICENSE) | Include the copyright and permission notice. Copy `LICENSE` into your game’s third-party notices. |

Vehicle names identify recordings or describe sound designs. They do not imply manufacturer endorsement.

## Verify your files

Each pack includes `SHA256SUMS` and a catalog. In the complete library or a Git checkout, run `python verify.py` with Python 3 to check the audio files. [Release history and archive checksums](https://github.com/theworker02/car-engine-sound-library/releases) are available on GitHub.
