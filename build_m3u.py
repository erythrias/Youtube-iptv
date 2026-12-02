import subprocess

output = ["#EXTM3U"]

with open("channels.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        name, url = [x.strip() for x in line.split("|", 1)]
        try:
            stream_url = subprocess.check_output(
                ["yt-dlp", "-f", "best[protocol^=m3u8]/best", "-g", url],
                text=True,
                stderr=subprocess.DEVNULL,
                timeout=30,
            ).strip().splitlines()[0]
            output.append(f"#EXTINF:-1,{name}")
            output.append(stream_url)
        except Exception as e:
            print(f"Bo qua {name}: {e}")

with open("youtube.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(output) + "\n")
