import io
import requests
from PIL import Image, ImageDraw

# 1. Buat kanvas 256x256 latar hijau toska (#0F766E)
size = 256
img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Kotak dasar membulat hijau emerald
draw.rounded_rectangle([12, 12, 244, 244], radius=44, fill="#0F766E")

# Kartu tiket putih di tengah
draw.rounded_rectangle([54, 38, 202, 218], radius=18, fill="#FFFFFF")

# Lekukan tiket kiri & kanan + garis potong perforasi
draw.ellipse([42, 114, 66, 138], fill="#0F766E")
draw.ellipse([190, 114, 214, 138], fill="#0F766E")
draw.line([74, 126, 182, 126], fill="#5EEAD4", width=4)

# Ikon 3 orang mengantre di bagian bawah tiket
people = [(94, 154, "#0D9488"), (128, 150, "#0F766E"), (162, 154, "#14B8A6")]
for cx, cy, color in people:
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=color)
    draw.pieslice([cx - 18, cy + 12, cx + 18, cy + 44], start=180, end=360, fill=color)

# 2. Unduh Logo SMKN 1 Purwoasri dari Google Drive & tempel di bagian atas tiket
url = "https://drive.google.com/uc?export=download&id=1KZZymSyz_c9hLLoV2Rcx5_VrabMre6Db"
resp = requests.get(url, timeout=30)
logo = Image.open(io.BytesIO(resp.content)).convert("RGBA")
logo = logo.resize((64, 64), Image.Resampling.LANCZOS)
img.paste(logo, (96, 50), logo)

# 3. Simpan sebagai file ikon Windows (.ico) multi-ukuran
img.save("icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print("icon.ico berhasil dibuat!")
