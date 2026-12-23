# Adding example photos

## Export from Canon DPP

Open each G7 X Mark III RAW file in Digital Photo Professional and export it
**twice**, changing only the Picture Style:

| Picture Style | File name |
| --- | --- |
| Neutral | `IMG_1234_n.JPG` |
| Standard | `IMG_1234_s.JPG` |

Use sRGB, full size and the highest JPEG quality (16-bit TIFF also works). Keep
every other setting the same for both: white balance, brightness, sharpness and
lens corrections, with Auto Lighting Optimizer off. If a photo is too dark,
raise its brightness in DPP for both exports.
Check the sharpness again after changing the Picture Style: it can differ between
Neutral and Standard, and a softer Neutral makes every look seem blurred.

Do not export the looks themselves from DPP. It shows only an approximation of
them; the script applies the exact LUTs.

## Add photos

1. Copy both exports into `examples/source`.
2. In Terminal, from the project folder, run:

   ```sh
   .venv/bin/python scripts/update_photos.py
   ```

3. Open `index.html` to check the page.

The script reduces each new photo, renders it in every look, and updates the
website and the photo credits. It ends with `Done` when everything passed its
checks.

## Name them

New photos get a placeholder title such as "Photo 9549". To change it, edit
`examples/photos.json` and run the same command again. Each photo is one line:

```json
{"photo": "IMG_9549", "title": "Fishing nets and floats", "role": "gallery", "crop": 1.0}
```

| Setting | What it does |
| --- | --- |
| `title` | The name shown on the page. |
| `crop` | `1.0` keeps the whole photo. `0.72` keeps the centre. |
| `role` | `main` opens first on the page and `colour` comes second. Use each once; all others are `gallery`. |

The order of the lines is the order on the page, after the main and colour
photos.

## Remove a photo

Delete its exports and its small JPEG from `examples/source`
(`IMG_9549_n.JPG`, `IMG_9549_s.JPG` and `img-9549.jpg`), then run the command
again. If you delete only the exports, the photo stays on the page.

## Publish

The public page changes only after you commit and push:

```sh
git add -A
git commit -m "Update example photos"
git push
```

Git ignores the RAW files and full-size exports, so they are never uploaded.
The published JPEGs carry no camera, date or location data.

## If a photo is skipped

The script says why:

- **Its Standard export is missing.** Both exports are needed.
- **It was taken with another camera.** The examples are G7 X Mark III only.
- **It cannot be read.** Export it from DPP again.

Files not named like `IMG_1234_n` are ignored, so sample files from other people
stay out.
