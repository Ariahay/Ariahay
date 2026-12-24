# All Time Healthcare Instagram commercial

`all-time-healthcare-instagram.mp4` is the finished ad: 27.6 seconds, upright (1080 x 1920), with narration and music.

## The story

Mom texts that the doctor says she can come home. The family gets the house ready: a hospital bed, a lift chair, a walker, a wheelchair and everyday supplies roll in. The store checks her coverage, helps with the paperwork and delivers. Home is ready when she is.

Narration:

> Mom's coming home. Let's get the house ready. A hospital bed. A lift chair. A walker. A wheelchair. And everyday supplies. We'll check her coverage, help with the doctor's paperwork, and deliver to your home. So home is ready, when she is. All Time Healthcare, in Las Vegas. Call 702-733-3030. Se habla español.

## Good to know

- The phone number, hours, delivery area and "We accept Medicare, Medicaid and private pay" come from the website. If any of them change, the ad needs to change too.
- The pictures and the voices are computer-made. Nobody was filmed, and the products are not photos of the exact models in the store.
- When posting from the Instagram app, turn on "Add AI label" on the last screen before Share. Instagram [requires a label](https://help.instagram.com/761121959519495) on realistic computer-made video and voices, and in December 2026 it was [reported](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) that posts without one will no longer be recommended to new people.
- The music and sound effects were made for this ad, so there is no song to license.
- All words stay clear of the parts of the screen that Instagram covers with its own buttons.
- Have the coverage wording reviewed together with the website's before paying to promote the ad.

## Making changes

The scripts are in `make/`. They use the website's 3D models and logo (`dme-website/picture-source` and `dme-website/img/logo.svg`), which are on the branch `claude/sweet-fermat-nweuan`. Copy that `dme-website` folder next to this one first.

| To change | Edit | Then run |
| --- | --- | --- |
| Words on screen, colors, end card | `make/cut.py` | step 5 |
| When things happen | `make/plan.py` | steps 3 to 5 |
| Narration | `make/voice.py`, `make/spanish.py` | steps 2, 4 and 5 |
| Music and sounds | `make/music.py` | steps 3 to 5 |
| Rooms, products, light, camera | `make/shots.py`, `make/moves.py` | steps 1 and 5 |

You need Python 3.13 with `bpy==5.2.6 numpy pillow` for step 1, and `kokoro-onnx soundfile scipy mido opencv-python-headless pillow` for the rest, plus `ffmpeg`, `fluidsynth` and the `fluid-soundfont-gm` package. Put these in `make/`:

- `fonts/`: `Outfit.ttf`, `AtkinsonHyperlegibleNext.ttf`, `Kalam-Bold.ttf` and `Caveat.ttf`, from Google Fonts
- `kokoro/`: `kokoro-v1.0.onnx` and `voices-v1.0.bin`, from the kokoro-onnx releases on GitHub

```bash
cd make
FILM_FONTS=fonts python film.py ../../dme-website/picture-source renders still:phone still:empty still:bed still:chair still:walker still:wchair still:supplies still:checklist still:front still:ready still:bedside move:bed move:chair move:walker move:wchair move:supplies plate:bed plate:chair plate:walker plate:wchair plate:supplies steps dim evening     # 1: pictures, about an hour
mkdir -p vo gfx; python voice.py kokoro vo af_heart 0.95; python spanish.py kokoro vo                       # 2: narration
python music.py /usr/share/sounds/sf2/FluidR3_GM.sf2 audio                                                  # 3: music and sounds
python mix.py vo audio audio/mix.wav                                                                        # 4: sound mix
node logo.js ../../dme-website/img/logo.svg gfx                                                             # 5: logo parts, then the film
python cut.py renders fonts gfx check movie audio/mix.wav ../all-time-healthcare-instagram.mp4
```

`film.py` skips pictures that already exist, so delete a picture to make it again. `python cut.py renders fonts gfx check frames 30,284,470` saves single pictures to look at.

`check.py`, `levels.py` and `hear.py` test the finished film: its format and cuts, how loud each sound is, and whether a speech recognizer understands every word.

## Credits

All of these allow commercial use.

- Narrator voices: Kokoro (Apache 2.0)
- Instrument sounds: FluidR3 GM by Frank Wen (MIT)
- Fonts: Outfit, Atkinson Hyperlegible Next, Kalam and Caveat (SIL Open Font License)
