import qrcode

def generar_qr(link, nombre_archivo=input("Ingrese el nombre del archivo para guardar el QR (pon .png al final): ")):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(link)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(nombre_archivo)
    print(f"QR generado: {nombre_archivo}")

qr=input("Ingrese el link para generar el QR: ")
generar_qr(qr)