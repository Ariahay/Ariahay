# All Time Healthcare website

A static site: `index.html` plus the pictures in `img/`. It needs no build step and works on any web host.

## Editing

Open `index.html` and find `Edit your business details here` for the phone, fax, email, address and hours.
`hours` is the English line and `hoursEs` the Spanish one; if the hours change, also update `openingHours` further down (search engines read it).
Set `takesTexts: true` only if the phone number can receive texts.

Before going live, have the coverage wording reviewed (healthcare attorney or compliance consultant).

## Privacy notice

The Notice of Privacy Practices (`#privacy`) follows the HHS model notice for health care providers, in English and Spanish. It shows a "Draft" label until `privacyDate` and `privacyDateEs` are filled in.
Have it reviewed first. It must match the notice handed out in the store and what the business really does. A federal rule published November 19, 2026 changes notice content, with a compliance date of July 19, 2027.

## Spanish

The whole site is in English and Spanish. It opens in Spanish when the visitor's browser is set to Spanish, and the button at the top switches languages. A link ending in `?lang=es` opens it in Spanish.
The Spanish wording is in the `ES` and `ES_ITEMS` lists in `index.html`. When English wording changes, change the matching line there too.

## Products

Products, sizes, tips and coverage notes are in the `ITEMS` list just below the business details.

The request form prepares a message for the visitor to email or copy (or text, when `takesTexts` is on). It does not send or store anything.

## Pictures

Most product pictures are real photos of similar items, not the exact models in the store. The photo credits in the footer are required by the licenses, so keep them while these photos are in use.

| Source | License | Used for |
| --- | --- | --- |
| [Pexels](https://www.pexels.com/license/) 8415561, 6129583, 20164641, 13393794, 12081340, 12081338, 20164977, 33101000, 7140013, 6170463 | Pexels license | wheelchair (also `home-wheelchair`), transport, power, scooter, bed, trapeze, rollator, cane, armsling, `home-door` (box labels removed) |
| [Amazon Berkeley Objects](https://amazon-berkeley-objects.s3.amazonaws.com/index.html): images by Amazon.com; dataset by Matthieu Guillaumin, Thomas Dideriksen, Kenan Deng, Himanshu Arora, Jasmine Collins and Jitendra Malik | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | liftchair, `home-liftchair`, airmattress, cushions, baby, briefs, underpads, skincare |
| The Living Room on Flickr, [4861775529](https://www.flickr.com/photos/thelivingroominkenmore/4861775529) and [4913942488](https://www.flickr.com/photos/thelivingroominkenmore/4913942488) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) | showerchair, tubbench, raisedseat |

Photos were cropped, combined, brightened or had their backgrounds removed. Do not add makers' catalog photos without written permission.

Still computer-made: walker, patientlift, nebulizer, commode, and the turning views (`spin-*.webp`, `turn-*.webp`). Their source is in `picture-source/` (Blender's `bpy` Python module, version 5.2.6, then `post.py` to export to WebP). `post.py` writes every product name into `img/`, so do not run it over the real photos.

`picture-source/real.py` makes lifelike room pictures of all 23 products, as an option to compare with the photos. The site does not use them yet.

A photo that fills its tile must be listed in `SCENE` in `index.html`. Products cut out on a clear background are not listed there.

## Using real product photos

`picture-source/photo.py` cuts a product out of its background and exports it in the site's format, replacing the picture of the same name (take that name out of `SCENE` in `index.html`):

    python photo.py still photo.jpg wheelchair
    python photo.py spin walk-around.mp4 wheelchair

Take photos in front of a plain, light background (a white wall and floor or a sheet) with good light. Thin metal parts get lost on dark or busy backgrounds.
For a turning picture, walk slowly all the way around the product while filming, at a steady height and distance.
