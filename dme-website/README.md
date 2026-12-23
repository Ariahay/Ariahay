# All Time Healthcare website

A static site: `index.html` plus the pictures in `img/`. It needs no build step and works on any web host.

## Before going live

1. Open `index.html`, find `Edit your business details here`, and fill in the phone, fax, email, address and hours.
2. Change `isSample: true` to `isSample: false` in the same place.
3. Have the coverage wording reviewed (healthcare attorney or compliance consultant).

Products, sizes, tips and coverage notes are in the `ITEMS` list just below the business details.

The request form prepares a message for the visitor to text, email or copy. It does not send or store anything.

## Pictures

The product pictures and rooms are 3D renders made for this site. Their source is in `picture-source/` (Blender's `bpy` Python module, version 5.2.6, then `post.py` to export to WebP).
