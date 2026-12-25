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

The store rents equipment only through Medicare (13 monthly payments, then the patient owns it), and picks it up when it is no longer needed. The common questions, the search notes, the "Paying yourself" cards (`BUYONLY`), the Repairs page and the doctors' list all say so; keep them in step.

## Cart

Every product has an "Add to cart" button, and the cart button at the top of every page opens the cart. The cart only lists what the visitor wants and how many: nothing is charged, and the items go into the request form. It is kept in the visitor's own browser (`ath-cart`) until they send the request or remove the items.

A product that comes in kinds and sizes has a `kinds` line in `ITEMS`, such as `kinds:{Briefs:SIZES,'Pull-ups':SIZES,Liners:0}` (0 means no sizes). `SIZES` is the list of sizes, just above `ITEMS`. A `units` line, such as `units:['Pack','Box']`, adds the pack or box choice, with the usual one first; the number in the cart then counts packs or boxes. `loose` names a kind that is counted one at a time instead, such as the barrier cream. New kinds, sizes and units also need their Spanish words in `ES`, and the product's `opt` line (in both languages) should say the same sizes.

## Repairs

The Repairs page (`#repairs`) uses `FIXPAY` for the insurance notes and `fixready` and `fixstop` in `LISTS` for its two lists. The insurance notes follow Medicare's equipment guide and Nevada Medicaid's rules; have them reviewed with the rest of the coverage wording.

## Request form

Visitors choose "Equipment or supplies", "A repair" or "A rental pickup". Until `sendTo` is filled in, the form prepares a message for the visitor to email or copy (or text, when `takesTexts` is on). It does not send or store anything.

To have requests go straight to the store, follow [request-inbox/README.md](request-inbox/README.md). It needs a Google Workspace account with Google's HIPAA agreement accepted, and the site at its own web address.

## Pictures

All product pictures and the turning views are computer-made, lifelike room scenes, not photos of the exact models in the store. The note in the footer says so; keep it while these pictures are in use. Delivery picture (`home-door`): [Pexels](https://www.pexels.com/license/) photo 6170463, box labels removed.

The scenes are made with `picture-source/real.py` (Blender's `bpy` Python module, version 5.2.6):

    python real.py walker,commode 900 40 out          product pictures, 900 pixels wide
    python real.py home wheelchair,liftchair 1300 40 out   home page pictures
    python real.py repair 1100 44 out                 the Repairs page picture
    python real.py spin scooter 560 32 out            24 views all the way around, plus the empty room
    python join.py out joined scooter                 joins the 24 views into one file

Use the files ending in `-photo.png`. `join.py` puts the 24 views 6 across and 4 down into `spin-<name>.webp` and saves the first view as `turn-<name>.webp`; copy both into `img/`. It uses the empty room picture (`<name>_room`) to keep the floor and wall still while the product turns. `img/home-wheelchair-900.webp` is the same home page picture at 900 pixels, for phones; remake it whenever `home-wheelchair.webp` changes. `run.py`, `spin.py` and `post.py` made the older plain-background pictures.

If you go back to stock photos, check whether the license needs a credit line on the site. Do not add makers' catalog photos without written permission.

## Using real product photos

`picture-source/photo.py` cuts a product out of its background and exports it in the site's format, replacing the picture of the same name:

    python photo.py still photo.jpg wheelchair
    python photo.py spin walk-around.mp4 wheelchair

Take photos in front of a plain, light background (a white wall and floor or a sheet) with good light. Thin metal parts get lost on dark or busy backgrounds.
For a turning picture, walk slowly all the way around the product while filming, at a steady height and distance.
