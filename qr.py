# Usage: python qr.py [URL]  -> qr.png (print-size) and qr.svg, simplest possible code
import sys, qrcode, qrcode.image.svg
URL = sys.argv[1] if len(sys.argv) > 1 else "https://warwolf21.github.io/gg-issimoketinai/"
def make(factory=None):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L, border=4, box_size=40,
                      image_factory=factory)
    q.add_data(URL); q.make(fit=True); return q
q = make(); q.make_image(fill_color="black", back_color="white").save("qr.png")
make(qrcode.image.svg.SvgPathImage).make_image().save("qr.svg")
print("version", q.version, "modules", q.modules_count, "->", URL)
