import os, io, requests
from PIL import Image

BASE = "https://aka.doubaocdn.com/l/"
DATA = {
 "hanli": ["620UbPKpFV", "yjDdayeB25", "NUPS2MEq1F"],
 "nangongwan": ["Mx0S3VoyVl", "aeVyVwcPz2", "ZsruqwPzed"],
 "mojuren": ["egqyU3QzT3", "shUAlMmadF", "DZdL2EZj4H"],
 "zhangtie": ["UbAaMi9mqh", "czBFFYfUcN", "O0Y7SInb3B"],
 "lifeiyu": ["S6POp4hnTW", "n5IVQJbRcl"],
 "chenqiaoqian": ["8hnRBuB5mw", "zB4Yznq2KR", "KphDTUxKZY"],
 "dongxuaner": ["rHNWUvA8N2", "YtedKFMsS2"],
 "mocaihuan": ["3SlgHatUYv", "WM5WgyiRCg"],
 "ziling": ["igO227obgP", "hpIidFQ5ur", "zaYus133Lp"],
 "yuanyao": ["k3C5w6Hu0C", "h5Yx2yljpM"],
 "yinyue": ["A1UVi5EPiV", "nXSRamDs9M", "hQR9ugkRLw"],
 "hanyunzhi": ["uZuu3hHFBb", "bRzz88gTh4", "5PGdUo6fV1"],
 "lihuayuan": ["qIHNsg2nyl", "4gjeD1nSYL", "SKg9phxvK9"],
 "hongfu": ["cdbKy4kDkC", "s5vVSlc8mO", "7ixjgzW9Cm"],
 "xuangu": ["KwqUNDMIoG", "Lk5MhMTi3v", "BybVRvmI48"],
 "jiyin": ["yuVFpDbwMN", "7RZSWNUYf6"],
 "jinguang": ["Op9ymUiWYX", "pKPgBAmCRf"],
 "wangchan": ["NJZ4evQ632", "IG0QcNX298", "VHTCgUMV7S"],
}
os.makedirs("assets", exist_ok=True)
hd = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"}
fails = []
for k, ids in DATA.items():
    for i, url_id in enumerate(ids, 1):
        out = f"assets/{k}_{i}.jpg"
        if os.path.exists(out):
            continue
        try:
            r = requests.get(BASE + url_id, headers=hd, timeout=30)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content)).convert("RGB")
            w, h = im.size
            if w > 900:
                im = im.resize((900, int(h * 900 / w)), Image.LANCZOS)
            im.save(out, "JPEG", quality=82, optimize=True)
            print("ok", out, im.size, os.path.getsize(out) // 1024, "KB")
        except Exception as e:
            fails.append((out, str(e)))
            print("FAIL", out, e)
print("FAILS", fails)