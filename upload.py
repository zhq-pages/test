import json, subprocess, os, glob
mapping = {}
files = sorted(glob.glob("assets/*.jpg"))
for f in files:
    key = os.path.basename(f).replace(".jpg", "")
    if key in mapping: continue
    r = subprocess.run(["lark-cli","drive","+html-image-upload","--file",f], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        url = d["data"]["url"]
        mapping[key] = url
        print(key, "ok")
    except Exception as e:
        print(key, "FAIL", r.stdout[:200], r.stderr[:200])
    json.dump(mapping, open("images.json","w"), ensure_ascii=False, indent=1)
print("total", len(mapping))
