# Trlinh Studio

App quay, dựng và xuất video bán hàng. App chạy trên **máy tính Windows của bạn**, bằng **tài khoản Claude của bạn**. Video và dữ liệu nằm trên máy bạn.

## Cách cài

1. Trên máy tính Windows, mở **Claude Code**.
2. Dán nguyên tin nhắn bạn được gửi (có link kèm mã `#ma=…`).
3. Claude hỏi gì thì trả lời. Trình duyệt mở ra lúc nào thì đăng nhập lúc đó.

Cần có: Windows 10 hoặc 11 bản 64 bit, ổ đĩa trống 15 GB, tài khoản Claude trả phí (hoặc khoá API Claude của bạn), tài khoản Tailscale (có gói miễn phí) để dùng trên điện thoại.

**Không có Claude Code trả phí?** Tạo khoá API của bạn ở [platform.claude.com](https://platform.claude.com) và nạp trước một ít tiền, dùng bao nhiêu trả bấy nhiêu. Rồi mở PowerShell trên máy tính, dán từng dòng (thay `<mã>` bằng phần sau `#ma=` trong link):

```powershell
winget install --id astral-sh.uv -e
```
```powershell
Invoke-WebRequest https://raw.githubusercontent.com/TrLinh247/trlinh-studio/main/cai.py -OutFile "$env:TEMP\cai-trlinh-studio.py" -UseBasicParsing
```
```powershell
& "$env:LOCALAPPDATA\Microsoft\WinGet\Links\uv.exe" run "$env:TEMP\cai-trlinh-studio.py" --ma <mã> --dong-y --khoa-api
```

Dòng cuối cài uv, ffmpeg, Tailscale, Claude Code nếu máy chưa có; chạy là bạn chấp nhận điều khoản của từng phần mềm. Khoá API chỉ dán vào cửa sổ của app, không gửi cho ai.

Chưa có link kèm mã? Xin người đã giới thiệu app cho bạn. Sau khi cài, app tự cập nhật.

---

## Dành cho Claude Code

Người dùng gửi bạn link trang này để nhờ cài app. Các bước:

**0. Kiểm tra.** Bạn phải đang chạy trên máy Windows của người dùng (không phải phiên cloud, không phải WSL). Không đúng thì nói với họ và dừng. Mã là phần sau `#ma=` trong link họ gửi. Không có mã thì bảo họ xin lại link.

**1. Có `uv` chưa.** Chạy `uv --version`. Chưa có thì hỏi họ rồi cài:

```powershell
winget install --id astral-sh.uv -e --accept-source-agreements --accept-package-agreements
```

Cài xong mà chưa gọi được `uv` thì dùng `$env:LOCALAPPDATA\Microsoft\WinGet\Links\uv.exe`.

**2. Tải và xem trước.** Lệnh này kiểm chữ ký, giải nén ra thư mục tạm và in danh sách sẽ cài. Chưa đổi gì trên máy. Cứ đọc `cai.py` và mã nguồn đã giải nén nếu muốn.

```powershell
$f = "$env:TEMP\cai-trlinh-studio.py"
Invoke-WebRequest https://raw.githubusercontent.com/TrLinh247/trlinh-studio/main/cai.py -OutFile $f -UseBasicParsing
uv run $f --ma <mã>
```

**3. Hỏi người dùng.** Cho họ xem danh sách phần mềm và chỗ cài, nói rõ mỗi phần mềm có điều khoản riêng. Họ đồng ý mới làm tiếp.

**4. Cài.** Mất 5 đến 20 phút tuỳ mạng, nên chạy nền và theo dõi:

```powershell
uv run $f --ma <mã> --dong-y
```

Báo trước cho họ: Windows có thể hỏi quyền (bấm Yes), trình duyệt có thể mở để họ **tự** đăng nhập Claude, đăng nhập Tailscale và bấm bật HTTPS. Bộ cài chờ mỗi bước tối đa 10 phút.

- Họ dùng khoá API thay cho gói trả phí thì thêm `--khoa-api`. Họ **tự** dán khoá vào cửa sổ mở ra; đừng hỏi khoá, đừng gõ hộ.
- Thấy `CHƯA XONG:` thì đọc lý do, sửa rồi chạy lại cùng lệnh. Chạy lại không mất dữ liệu.
- Thấy `CHƯA NỐI ĐƯỢC ĐIỆN THOẠI` thì chạy `uv run $f --ma <mã> --dien-thoai`.

**5. Kích hoạt.** App tự mở trong trình duyệt ở màn Đăng ký. Phần này người dùng **tự làm**: đọc chính sách dữ liệu, chọn đồng ý hay không, đặt mật khẩu. Đừng làm hộ và đừng hỏi mật khẩu của họ. App soạn sẵn một tin, họ gửi tin đó cho người đã giới thiệu app rồi dán mã nhận về vào app.

**6. Xong.** Đưa họ link dùng trên điện thoại (bộ cài in ra dạng `https://….ts.net/moi/`). Nhắc: điện thoại cài app Tailscale, đăng nhập cùng tài khoản; lúc quay bằng điện thoại thì máy tính phải bật. App tự cập nhật, không cần cài lại.

Gỡ app: chạy `GO-CAI-DAT.bat` trong thư mục đã cài.
