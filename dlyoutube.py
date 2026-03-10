import yt_dlp

url = input("กรอกลิงก์ YouTube: ")

ydl_opts = {
    'outtmpl': '%(title)s.%(ext)s'
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("ดาวน์โหลดเสร็จแล้ว")