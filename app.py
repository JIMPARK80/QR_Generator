from flask import Flask, render_template, request, send_file, jsonify
from flask_cors import CORS
import qrcode
from PIL import Image
import io
import base64

app = Flask(__name__)
CORS(app)

def generate_qr_with_logo(text, logo_file=None):
    """QR 코드 생성 및 중앙에 로고 추가"""
    # QR 코드 생성
    qr = qrcode.QRCode(
        version=5,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )
    qr.add_data(text)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill="black", back_color="white").convert("RGB")
    
    # 로고 추가 (사용자가 업로드한 경우)
    if logo_file:
        logo = Image.open(io.BytesIO(logo_file.read()))
        if logo.mode not in ("RGB", "RGBA"):
            logo = logo.convert("RGB")
        
        # 로고 크기 조정 (QR 코드 대비 1.5배 커지도록)
        qr_width, qr_height = qr_img.size
        logo_size = int((qr_width // 5) * 1.5)  # 1.5배 확대
        logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
        
        # QR 코드 중앙에 로고 배치
        x_offset = (qr_width - logo_size) // 2
        y_offset = (qr_height - logo_size) // 2
        qr_img.paste(logo, (x_offset, y_offset))
    
    return qr_img

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        text = request.form.get('text', '').strip()
        if not text:
            return jsonify({'error': '변환할 링크나 텍스트를 입력하세요.'}), 400
        
        logo_file = request.files.get('logo')
        
        # QR 코드 생성
        qr_img = generate_qr_with_logo(text, logo_file)
        
        # 이미지를 바이트로 변환
        img_io = io.BytesIO()
        qr_img.save(img_io, 'PNG')
        img_io.seek(0)
        
        # Base64로 인코딩하여 반환
        img_base64 = base64.b64encode(img_io.getvalue()).decode('utf-8')
        
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{img_base64}'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)

