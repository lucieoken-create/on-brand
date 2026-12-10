# {{Brand}} library

The assets a studio can offer, and where each one may go. Studios read this through `scripts/embed_library.py`, so every menu in a studio comes from here. Add a row when the brand gets a new approved asset; take one out when it retires. Paths are relative to this file.

`kind` is logo, photo, pattern, ascii, icon or audio (music for the video studio: an MP3 under about 2.5 MB, with its licence in `use`). `on` lists the color pairings (by their id in the studio's `BRAND.pairs`) the item may sit on; leave it empty for all. `use` is shown under the menu, so write it for the person picking: where it goes, and where it never does.

| id | file | name | kind | on | use |
| --- | --- | --- | --- | --- | --- |
| {{logo}} | {{../assets/logo-dark.svg}} | {{Logo}} | logo | {{light}} | {{Once per piece, bottom right.}} |
| {{logo-light}} | {{../assets/logo-light.svg}} | {{Logo, light}} | logo | {{dark}} | {{Once per piece, bottom right, on dark backgrounds.}} |
| {{photo-1}} | {{photos/shop-front.jpg}} | {{Shop front}} | photo | | {{Covers and closing parts. Never cropped tighter than the door.}} |

## Not in the library on purpose

{{Assets that exist but shouldn't be picked, and why: an old logo, a photo without a release, a pattern that only works in print.}}
