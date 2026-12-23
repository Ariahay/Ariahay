# All Time Healthcare website

A static site: `index.html` plus the pictures in `img/`. It needs no build step and works on any web host.

## Editing

Open `index.html` and find `Edit your business details here` for the phone, fax, email, address and hours.
`hours` is the English line and `hoursEs` the Spanish one; if the hours change, also update `openingHours` further down (search engines read it).
Set `takesTexts: true` only if the phone number can receive texts.

Before going live, have the coverage wording reviewed (healthcare attorney or compliance consultant).

## Spanish

The whole site is in English and Spanish. It opens in Spanish when the visitor's browser is set to Spanish, and the button at the top switches languages. A link ending in `?lang=es` opens it in Spanish.
The Spanish wording is in the `ES` and `ES_ITEMS` lists in `index.html`. When English wording changes, change the matching line there too.

## Products

Products, sizes, tips and coverage notes are in the `ITEMS` list just below the business details.

The request form prepares a message for the visitor to email or copy (or text, when `takesTexts` is on). It does not send or store anything.

## Pictures

The product pictures and rooms are 3D renders made for this site. Their source is in `picture-source/` (Blender's `bpy` Python module, version 5.2.6, then `post.py` to export to WebP).
