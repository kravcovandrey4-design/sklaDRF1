# -*- coding: utf-8 -*-
"""Генерация og-image (1200x630), favicon PNG и apple-touch-icon для сайта."""
from PIL import Image, ImageDraw, ImageFont

INK = (11, 15, 22)
INK2 = (24, 32, 44)
ACCENT = (255, 138, 26)
ACCENT2 = (255, 192, 70)
WHITE = (255, 255, 255)
MUTED = (196, 203, 214)

BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
REG = r"C:\Windows\Fonts\segoeui.ttf"

OUT = r"C:\нейро089\sklad-site"


def font(path, size):
    return ImageFont.truetype(path, size)


def radial_glow(img, center, radius, color, strength=1.0):
    """Мягкое свечение через наложение радиального градиента."""
    w, h = img.size
    glow = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(glow)
    steps = 60
    for i in range(steps, 0, -1):
        r = int(radius * i / steps)
        a = (1 - i / steps) ** 2 * strength
        col = tuple(int(INK[c] + (color[c] - INK[c]) * a) for c in range(3))
        d.ellipse([center[0] - r, center[1] - r, center[0] + r, center[1] + r], fill=col)
    return glow


def make_og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), INK)
    img = radial_glow(img, (1010, 60), 760, (92, 52, 14), 1.0)
    d = ImageDraw.Draw(img)

    # сетка
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=(17, 22, 31))
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=(17, 22, 31))

    # логотип
    d.rounded_rectangle([70, 60, 122, 112], radius=14, fill=(30, 38, 50), outline=(90, 60, 24), width=2)
    d.polygon([(96, 74), (78, 83), (96, 92), (114, 83)], fill=ACCENT2)
    d.line([(78, 94), (96, 103), (114, 94)], fill=ACCENT, width=3)
    d.text((138, 68), "Складская", font=font(BOLD, 30), fill=WHITE)
    d.text((138, 100), "Логистика", font=font(BOLD, 30), fill=ACCENT2)
    d.text((139, 138), "ПОДБОР ПЕРСОНАЛА НА СКЛАДЫ", font=font(REG, 15), fill=(120, 130, 145))

    # заголовок
    d.text((70, 205), "Работа на складе", font=font(BOLD, 76), fill=WHITE)
    d.text((70, 292), "от 4 500 ₽ за смену", font=font(BOLD, 76), fill=ACCENT)

    # подзаголовок
    sub = "60+ складов · 40 городов России · выплаты каждую неделю"
    d.text((72, 400), sub, font=font(REG, 30), fill=MUTED)

    # плашки
    chips = ["Без опыта", "Любой график", "Жильё и питание", "Работа с ТСД"]
    x = 70
    for c in chips:
        tw = d.textlength(c, font=font(BOLD, 21))
        d.rounded_rectangle([x, 470, x + tw + 40, 512], radius=21, fill=(26, 33, 44), outline=(70, 50, 24), width=1)
        d.text((x + 20, 480), c, font=font(BOLD, 21), fill=(255, 210, 150))
        x += tw + 56

    # подвал
    d.line([(70, 552), (1130, 552)], fill=(28, 36, 48), width=1)
    d.text((70, 572), "Telegram @Ckladr", font=font(BOLD, 24), fill=WHITE)
    d.text((1030, 574), "для соискателей", font=font(REG, 20), fill=(120, 130, 145))

    img.save(rf"{OUT}\og-image.png", "PNG", optimize=True)
    print("og-image.png:", img.size)


def make_icons():
    # 512
    S = 512
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S, S], radius=112, fill=INK)
    d.polygon([(256, 140), (140, 200), (256, 260), (372, 200)], fill=ACCENT2)
    d.line([(140, 240), (256, 300), (372, 240)], fill=ACCENT, width=26, joint="curve")
    d.line([(140, 320), (256, 380), (372, 320)], fill=(214, 110, 20), width=26, joint="curve")
    img.save(rf"{OUT}\favicon-512.png", "PNG", optimize=True)

    img.resize((180, 180), Image.LANCZOS).save(rf"{OUT}\apple-touch-icon.png", "PNG", optimize=True)
    img.resize((32, 32), Image.LANCZOS).save(rf"{OUT}\favicon-32.png", "PNG", optimize=True)
    img.resize((64, 64), Image.LANCZOS).save(rf"{OUT}\favicon.png", "PNG", optimize=True)
    print("icons done")


if __name__ == "__main__":
    make_og()
    make_icons()
