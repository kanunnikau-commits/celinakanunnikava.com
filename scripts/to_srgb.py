"""Runs on GitHub before the build. Converts images with a non-sRGB colour profile
(Adobe RGB, iPhone Display P3, CMYK scans) to sRGB, so colours survive resizing.
It only changes the temporary copy used for the build, never your repository."""
import io, pathlib
from PIL import Image, ImageCms

srgb = ImageCms.createProfile("sRGB")
for path in pathlib.Path("assets").rglob("*"):
    if path.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
        continue
    with Image.open(path) as im:
        icc = im.info.get("icc_profile")
        if not icc and im.mode != "CMYK":
            continue
        if icc:
            profile = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            if "sRGB" in ImageCms.getProfileDescription(profile) and im.mode != "CMYK":
                continue
            mode = "RGBA" if im.mode in ("RGBA", "LA", "PA") else "RGB"
            out = ImageCms.profileToProfile(im, profile, srgb, outputMode=mode)
        else:
            out = im.convert("RGB")
        extra = {"exif": im.info["exif"]} if "exif" in im.info else {}
        fmt = im.format
    out.info.pop("icc_profile", None)
    out.save(path, "JPEG" if fmt == "MPO" else fmt, quality=95, **extra)
    print("converted to sRGB:", path)
