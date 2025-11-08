import qrcode
from PIL import Image
import os
import tkinter as tk
from tkinter import filedialog, messagebox

# 기본 설정값
selected_logo_path = None
selected_save_path = None

def generate_qr():
    """QR 코드 생성 및 중앙에 로고 추가"""
    global selected_logo_path, selected_save_path

    # 입력한 텍스트 가져오기
    text = entry_url.get().strip()
    if not text:
        messagebox.showerror("입력 오류", "변환할 링크나 텍스트를 입력하세요.")
        return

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

    # 로고 추가 (사용자가 선택한 경우)
    if selected_logo_path:
        logo = Image.open(selected_logo_path)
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

    # 저장 경로 선택
    if not selected_save_path:
        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All Files", "*.*")]
        )
        if not save_path:
            return  # 취소 시 중단
    else:
        save_path = selected_save_path

    # QR 코드 저장
    qr_img.save(save_path)
    messagebox.showinfo("완료", f"✅ QR 코드 저장 완료!\n{save_path}")

def select_logo():
    """사용자가 로고 이미지 선택"""
    global selected_logo_path
    selected_logo_path = filedialog.askopenfilename(
        title="로고 이미지 선택",
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg"), ("All Files", "*.*")]
    )
    if selected_logo_path:
        label_logo.config(text=f"✅ 선택됨: {os.path.basename(selected_logo_path)}")

def select_save_path():
    """사용자가 QR 코드 저장 경로 선택"""
    global selected_save_path
    selected_save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All Files", "*.*")]
    )
    if selected_save_path:
        label_save.config(text=f"📁 저장 위치: {os.path.basename(selected_save_path)}")

# Tkinter GUI 창 생성
root = tk.Tk()
root.title("QR 코드 생성기")
root.geometry("500x350")

# UI 구성
label_url = tk.Label(root, text="🔗 변환할 링크 또는 텍스트 입력:")
label_url.pack(pady=5)
entry_url = tk.Entry(root, width=50)
entry_url.pack(pady=5)

btn_logo = tk.Button(root, text="📌 로고 이미지 선택", command=select_logo)
btn_logo.pack(pady=5)
label_logo = tk.Label(root, text="❌ 선택된 로고 없음")
label_logo.pack(pady=5)

btn_save = tk.Button(root, text="📁 저장 위치 선택", command=select_save_path)
btn_save.pack(pady=5)
label_save = tk.Label(root, text="💾 기본 저장 위치 (선택하지 않으면 직접 입력)")
label_save.pack(pady=5)

btn_generate = tk.Button(root, text="🚀 QR 코드 생성", command=generate_qr, bg="green", fg="white")
btn_generate.pack(pady=20)

# Tkinter 실행
root.mainloop()
