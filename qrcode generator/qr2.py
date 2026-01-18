import qrcode
from PIL import Image
import qrcode.constants

qr=qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=10,border=4,)
qr.add_data("ttps://www.youtube.com/playlist?list=PLu0W_9lII9agwh1XjRt242xIpHhPT2llg")
qr.make(fit=True)
img=qr.make_image(fill_color="red",back_color="white")
img.save("qr code generator/cwh2.png")


