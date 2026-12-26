# celinakanunnikava.com

Hugo site, published to GitHub Pages automatically after every change on `main`.

## Setup (once)

Keep the droplet running until step 5 is done.

### 1. Get the original images from the droplet
Copy `artworks-filelist.txt` to the droplet, then:

    find / -type d -path '*sites/default/files/artworks' 2>/dev/null    # shows the folder
    cd /THAT/FOLDER
    tar -czf /root/artworks.tar.gz -T /root/artworks-filelist.txt
    find . -maxdepth 1 -size +25M                                        # too big for web upload

On your computer: `scp root@DROPLET_IP:/root/artworks.tar.gz .` and unpack it.
If `tar` reports a missing file, note its name; the site skips it.

### 2. Create the repository
On github.com create a **public** repository (free Pages needs that; your original
images will be downloadable from it). Then in **Settings > Pages > Source** choose
**GitHub Actions**.

### 3. Upload the project
With git, inside the unzipped `art-site` folder:

    git init -b main
    git add .
    git commit -m "New website"
    git remote add origin https://github.com/YOURNAME/REPO.git
    git push -u origin main

In the browser instead: **Add file > Upload files** takes at most 100 files at a time,
so drag `static` in one go and everything else in a second. Hidden folders are easily
missed: check that `.github/workflows/publish.yml` exists. If not, use
**Add file > Create new file**, type that path and paste the file's contents.

### 4. Upload the originals
Open `assets/artworks` in the repository, **Add file > Upload files**, drag all the
images from step 1, **Commit changes**. Wait for the green tick under **Actions**.
The site is now at `https://YOURNAME.github.io/REPO/`. Check every gallery.
The Actions log lists any image still missing ("not uploaded yet").

### 5. Switch the domain
1. **Settings > Pages > Custom domain**: `celinakanunnikava.com`, Save.
2. At your DNS provider (probably Cloudflare; set records to **DNS only**, grey cloud),
   replace the records pointing at the droplet. Leave mail (MX/TXT) records alone.
   - `A` for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `CNAME` for `www`: `YOURNAME.github.io`
3. When the certificate is ready, tick **Enforce HTTPS**.
4. **Actions > Publish website > Run workflow**, so links use the new address.

### 6. Retire the droplet
Take a final backup (database and `sites/default/files`), then **destroy** the droplet.
A powered-off droplet is still billed.

## Adding paintings

1. Name the file as the caption, English and Polish separated by ` -- `:

       Silence, 100x120cm, acrylic on canvas, 2027 -- Cisza, 100x120cm, akryl na płótnie, 2027.jpg

   Without ` -- ` both languages get the same caption.
2. Open `assets/new/abstraction` (or `architecture`, `portraits`, `other`, or
   `paintings` for the Paintings page only).
3. **Add file > Upload files**, drop the images, **Commit changes**. Live in a few minutes.

- Abstraction, architecture and portraits also appear on the Paintings page.
- New uploads come first, newest year first (the year is read from the file name).
- JPG, PNG or WEBP, under 25 MB. No `/ : " ? *` in names; keep them reasonably short.
- An iPhone HEIC file makes the publish fail (GitHub emails you). The live site stays
  as it was; delete the file and upload a JPG.

## Changing things
- Caption: edit `data/captions.yaml` (for new uploads, add an entry with the exact file name).
- Remove a painting: delete its image file.
- Order or gallery of an old painting: `data/galleries.yaml` (`_pl` lists are the Polish order).
- Bio and contact text: `content/biod.*.html`, `content/contact.*.html`. The e-mail
  address is scrambled against spam bots, so ask for help before changing it.
