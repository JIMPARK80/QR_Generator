# QR 코드 생성기 / QR Code Generator

QR 코드를 생성하고 중앙에 로고를 추가할 수 있는 GUI 프로그램입니다.
A GUI application to generate QR codes with optional logo in the center.

## 설치 방법 / Installation

필요한 패키지를 설치하세요:
Install required packages:

**Windows PowerShell:**
```bash
py -m pip install qrcode[pil] pillow
```

**일반적인 방법:**
```bash
pip install qrcode[pil] pillow
```

또는 / or:

```bash
python -m pip install qrcode[pil] pillow
```

## 실행 방법 / How to Run

터미널에서 다음 명령어를 실행하세요:
Run the following command in terminal:

**Windows PowerShell (권장):**
```bash
py QR_Generator.py
```

**일반적인 방법:**
```bash
python QR_Generator.py
```

또는 파일을 더블클릭하여 실행할 수 있습니다.
Or double-click the file to run it.

## 사용 방법 / How to Use

1. **링크 또는 텍스트 입력** / Enter link or text
   - 변환할 링크나 텍스트를 입력 필드에 입력하세요
   - Enter the link or text you want to convert

2. **로고 이미지 선택 (선택사항)** / Select logo image (optional)
   - "📌 로고 이미지 선택" 버튼을 클릭하여 로고 이미지를 선택하세요
   - Click "📌 로고 이미지 선택" button to select a logo image

3. **저장 위치 선택 (선택사항)** / Select save location (optional)
   - "📁 저장 위치 선택" 버튼을 클릭하여 저장 위치를 미리 선택할 수 있습니다
   - Click "📁 저장 위치 선택" button to pre-select save location

4. **QR 코드 생성** / Generate QR code
   - "🚀 QR 코드 생성" 버튼을 클릭하여 QR 코드를 생성하세요
   - Click "🚀 QR 코드 생성" button to generate QR code

## 기능 / Features

- ✅ 텍스트/링크를 QR 코드로 변환
- ✅ QR 코드 중앙에 로고 추가 기능
- ✅ 사용자 친화적인 GUI 인터페이스
- ✅ PNG 형식으로 저장

- ✅ Convert text/link to QR code
- ✅ Add logo in the center of QR code
- ✅ User-friendly GUI interface
- ✅ Save as PNG format

## 웹 버전 실행 방법 / Web Version

웹 버전을 로컬에서 실행하려면:
To run the web version locally:

```bash
py -m pip install -r requirements.txt
py app.py
```

그 다음 브라우저에서 `http://localhost:5000`을 열어주세요.
Then open `http://localhost:5000` in your browser.

## Vercel 배포 방법 / Deploy to Vercel

1. **Vercel CLI 설치** / Install Vercel CLI:
```bash
npm i -g vercel
```

2. **프로젝트 배포** / Deploy project:
```bash
vercel
```

3. **프로덕션 배포** / Deploy to production:
```bash
vercel --prod
```

또는 GitHub에 푸시하고 Vercel 대시보드에서 프로젝트를 연결하세요.
Or push to GitHub and connect your project in the Vercel dashboard.

## 파일 구조 / File Structure

- `QR_Generator.py` - 데스크톱 GUI 버전 (tkinter)
- `app.py` - 웹 버전 (Flask)
- `templates/index.html` - 웹 UI
- `requirements.txt` - Python 패키지 목록
- `vercel.json` - Vercel 배포 설정

## 요구사항 / Requirements

**데스크톱 버전:**
- Python 3.x
- qrcode
- Pillow (PIL)
- tkinter (일반적으로 Python에 포함됨 / Usually included with Python)

**웹 버전:**
- Python 3.x
- Flask
- flask-cors
- qrcode[pil]
- Pillow

