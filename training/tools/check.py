"""全スライドの「画面のクリック数」と「台本の［クリック］の数」が合っているか、合計時間を確認する。
使い方（training/ で実行）: python3 tools/check.py ch02_eisei.html
"""
import re, sys
s = open(sys.argv[1], encoding='utf-8').read()
secs = re.findall(r'<section[\s\S]*?</section>', s); tot = 0; ng = 0
for i, x in enumerate(secs, 1):
    m = re.search(r'<aside class="notes">([\s\S]*?)</aside>', x)
    n = m.group(1).count('［クリック］') if m else 0
    st = [int(v) for v in re.findall(r'data-step="(\d+)"', x)]; mx = max(st) if st else 0
    mm = re.search(r'data-min="([\d.]+)"', x); tot += float(mm.group(1)) if mm else 0
    if n != mx: ng += 1; print(f'NG スライド{i}: 台本［クリック］{n} / 画面 {mx}')
print(f'{len(secs)}枚・合計{tot:g}分・クリック不一致{ng}件')
