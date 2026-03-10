import subprocess
import os
import glob


def main():
    save_path = "songs"
    if not os.path.exists(save_path):
        os.makedirs(save_path)

    if not os.path.exists("songs.txt"):
        print("❌ Error: songs.txt not found!")
        return

    with open("songs.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            data = [d.strip() for d in line.split("|")]
            if len(data) < 4:
                continue

            url = data[0]
            start = 0 if data[1] == "-" else data[1]
            end = "inf" if data[2] == "-" else data[2]
            name = data[3]

            output_path = os.path.join(save_path, f"{name}.mp3")

            if os.path.exists(output_path):
                print(f"⏭️ Skipping {name} (Already exists)")
                continue

            command = [
                "yt-dlp",
                "--quiet",
                "--no-warnings",
                "--force-keyframes-at-cuts",
                "-x",
                "--audio-format",
                "mp3",
                "--audio-quality",
                "0",
                "--download-sections",
                f"*{start}-{end}",
                "--output",
                os.path.join(save_path, f"{name}.%(ext)s"),
                "--extractor-args",
                "youtube:player_client=default,-android_sdkless",
                url,
            ]

            print(f"⏳️ Processing: {name}")
            try:
                subprocess.run(command, check=True)
                print(f"✅ Successfully downloaded: {name}\n")
            except subprocess.CalledProcessError:
                print(f"❌ Failed to download: {name}\n")

                leftover_files = glob.glob(os.path.join(save_path, f"{name}.*"))
                for f in leftover_files:
                    if not f.endswith(".mp3"):
                        os.remove(f)


if __name__ == "__main__":
    main()
