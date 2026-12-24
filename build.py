"""3キャラ分の配布ページを作る。文言を直すときはここを編集して実行し直す。"""
import pathlib

CHARS = [("genshin", "玄真"), ("shion", "紫苑"), ("yura", "柚螺")]

PAGE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{name}からのプレゼント</title>
<style>
  body{{margin:0;background:#1d2433;color:#eef1f7;font-family:system-ui,sans-serif;line-height:1.8}}
  main{{max-width:28rem;margin:0 auto;padding:2rem 1.25rem;text-align:center}}
  h1{{font-size:1.4rem}} h2{{font-size:1.05rem;margin-top:2.5rem}}
  audio,video{{width:100%;margin:.5rem 0 1rem}}
  a{{display:inline-block;padding:.7rem 1.4rem;border-radius:2rem;background:#b9c8ee;color:#1d2433;text-decoration:none;font-weight:bold}}
</style>
</head>
<body>
<main>
  <h1>{name}からのプレゼント</h1>
  <p>お受け取りありがとうございます。</p>
  <h2>音声版</h2>
  <audio controls preload="metadata" src="{slug}.mp3"></audio>
  <a href="{slug}.mp3" download>音声を保存する</a>
  <h2>動画版</h2>
  <video controls playsinline preload="metadata" src="{slug}.mp4"></video>
  <a href="{slug}.mp4" download>動画を保存する</a>
</main>
</body>
</html>
"""

here = pathlib.Path(__file__).parent
for slug, name in CHARS:
    d = here / "docs" / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(PAGE.format(slug=slug, name=name), encoding="utf-8")
    print(d / "index.html")
