"""配布用の1ファイルHTMLを作る（CSS・JS・ロゴ・画像を埋め込む）。
使い方（training/ で実行）:
  python3 tools/build.py ch02_eisei.html     … 1章だけ
  python3 tools/build.py all                 … 全章＋zip
出力: training/dist/研修スライド/<配布名>.html（編集用データ/ に元ファイルも保存）
"""
import base64, re, os, sys, shutil
NAMES = {
  'ch00_kickoff.html': '00_キックオフ_コンプライアンス・ガバナンス研修',
  'ch01_bosai.html': '第1章_防災管理',
  'ch02_eisei.html': '第2章_衛生・安全管理',
  'ch03_roumu.html': '第3章_労務管理',
  'ch03-2_harassment.html': '第3-2章_ハラスメントからアジャストメントへ',
  'ch04_keiri.html': '第4章_経理管理',
  'ch05_houmu.html': '第5章_法務実務',
  'ch05-2_menu.html': '第5-2章_メニューコンプライアンス',
  'ch06_joho.html': '第6章_情報管理・SNS運用',
}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'dist', '研修スライド')
MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'svg': 'image/svg+xml', 'webp': 'image/webp', 'mp4': 'video/mp4'}

def b64(p): return base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()

def build(src):
    s = open(os.path.join(ROOT, src), encoding='utf-8').read()
    s = s.replace('<link rel="stylesheet" href="assets/deck.css">', '<style>\n' + open(os.path.join(ROOT, 'assets/deck.css'), encoding='utf-8').read() + '\n</style>', 1)
    s = s.replace('<script src="assets/deck.js"></script>', '<script>\n' + open(os.path.join(ROOT, 'assets/deck.js'), encoding='utf-8').read() + '\n</script>', 1)
    s = s.replace('<div class="deck" ', '<div class="deck" data-logo="data:image/svg+xml;base64,' + b64('assets/logo.svg') + '" ', 1)
    s = re.sub(r'src="(assets/(?:img|video)/[^"]+\.(png|jpe?g|svg|webp|mp4))"', lambda m: 'src="data:%s;base64,%s"' % (MIME[m.group(2)], b64(m.group(1))), s)
    if not s.lstrip().lower().startswith('<!doctype'): s = '<!doctype html>\n<html lang="ja">\n' + s
    os.makedirs(os.path.join(D, '編集用データ'), exist_ok=True)
    out = os.path.join(D, NAMES[src] + '.html')
    open(out, 'w', encoding='utf-8').write(s)
    shutil.copy(os.path.join(ROOT, src), os.path.join(D, '編集用データ', src))
    print(out)

if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if arg == 'all':
        for f in NAMES: build(f)
        z = os.path.join(ROOT, 'dist', '研修スライド_全章')
        print(shutil.make_archive(z, 'zip', os.path.join(ROOT, 'dist'), '研修スライド'))
    else:
        build(os.path.basename(arg))
