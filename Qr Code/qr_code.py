#1. Import the qrcode library
#2. Make an empty Dictionary to store each qr code's url, file name and color
#3. Make an empty dictionary for storing the qr code data.
#4. Ask the user for inputs and fill the lists.
#5. Start a loop and give the specifications for the qr code like size, border etc.
#6. Provide the url to the add_data method in the qrcode lib.
#7. Provide the color of the qr code to the make_image method in the qrcode lib.
#8. Provice the file name to the save method in qrcode lib.


import qrcode
from PIL import ImageColor

url_data = []

while True:
    try:
        no_of_qr = int(input("How many qr codes do you want to generate: "))
        if no_of_qr > 0:
            break
        print("Please give a number greater than zero.")
    except ValueError:
        print("Please enter a number, like 2.")


for i in range(1, no_of_qr+1):
    Url = input(f"Enter Url No. {i}: ").strip()
    file = input(f"Enter the file name for Qr Code. {i}: ").strip()

    if not file.lower().endswith((".png", ".jpg", ".jpeg")):
            file += ".png"


    while True:
        color = input(f"Which color do you prefer for Qr Code. {i} ")
        try:
             ImageColor.getrgb(color)
             break
        except ValueError:
             print("Sorry, I don't recognise that color. Try again!.")
    
    url_data.append({"url": Url, "file": file, "color": color})



for url in url_data:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=5
    )

    qr.add_data(url["url"])
    qr.make(fit=True)

    img = qr.make_image(fill_color=url["color"], back_color="white")
    img.save(url["file"])