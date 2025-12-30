import qrcode
from django.shortcuts import render
from .forms import QRCodeForm
from io import BytesIO
import base64

def generate_qr(request):
    qr_image_base64 = None

    if request.method == 'POST':
        form = QRCodeForm(request.POST)

        if form.is_valid():
            text = form.cleaned_data['text']
            qr_color = request.POST.get('qr_color', '#000000')
            qr_size = int(request.POST.get('qr_size', 300))
            transparent = request.POST.get('transparent')

            qr = qrcode.QRCode(
                version=None,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )

            qr.add_data(text)
            qr.make(fit=True)

            back_color = "transparent" if transparent else "white"

            img = qr.make_image(
                fill_color=qr_color,
                back_color=back_color
            ).convert("RGBA")

            img = img.resize((qr_size, qr_size))

            buffer = BytesIO()
            img.save(buffer, format="PNG")

            qr_image_base64 = base64.b64encode(buffer.getvalue()).decode()

    else:
        form = QRCodeForm()

    return render(request, 'index.html', {
        'form': form,
        'qr_image_base64': qr_image_base64
    })
