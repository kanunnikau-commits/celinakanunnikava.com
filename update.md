# Website manual

Everything is done on github.com, in your website repository.
After you save ("Commit changes"), the site updates itself. Wait for the green tick
under **Actions**, then reload the page with **Ctrl+Shift+R**.

## 1. Changing text (Bio, Contact)

1. Open the `content` folder and pick the file:

   | Page    | English           | Polish            |
   |---------|-------------------|-------------------|
   | Bio     | `biod.en.html`    | `biod.pl.html`    |
   | Contact | `contact.en.html` | `contact.pl.html` |

2. Click the pencil icon (**Edit this file**).
3. **Do not touch the block at the top**, from `{` to the closing `}` on its own line.
   Your text is below it.
4. Edit the text, then click **Commit changes**.

A paragraph is written like this, and `<br />` starts a new line inside it:

    <p>2027 – Exhibition name, Gallery, City<br />
    2026 – Another exhibition, Gallery, City</p>

**Changing the e-mail address:** on the Contact pages, replace the whole line below the
top block with this (put your address in both places), in both languages:

    <p style="text-align:center; margin:10px auto;"><a href="mailto:you@example.com" style="color:#555;">you@example.com</a></p>

An address written this way is easier for spam bots to collect.

## 2. Uploading new images

1. Name the file as the caption, English first, then ` -- `, then Polish:

       Silence, 100x120cm, acrylic on canvas, 2027 -- Cisza, 100x120cm, akryl na płótnie, 2027.jpg

2. Open `assets/new`, then the gallery: `abstraction`, `architecture`, `portraits`,
   `other` or `paintings`.
3. Click **Add file > Upload files**, drag the image in, click **Commit changes**.

Good to know:
- JPG, PNG or WEBP, under 25 MB. iPhone HEIC files must be saved as JPG first.
- Do not use `/ : " ? *` in the file name.
- Abstraction, architecture and portraits also appear on the Paintings page.
- New images appear first in the gallery.
- To remove a painting, open its file and choose **Delete file** (in the `...` menu).

## If something goes wrong

A red cross under **Actions** means the update failed. The website stays as it was.
Open the failed run to read the error message.
