import qrcode as qr

img = qr.make("https://www.youtube.com/playlist?list=PLu0W_9lII9agwh1XjRt242xIpHhPT2llg")
img.save("qr code generator/cwh.png")

