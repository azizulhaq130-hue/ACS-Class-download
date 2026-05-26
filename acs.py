import yt_dlp
import os
import sys

# Base CDN domain (from your network logs)
BASE_URL = "https://vz-5168a5d5-71d.b-cdn.net"

def build_url(path):
    path = path.strip()

    # If user already pastes full URL, use it directly
    if path.startswith("http"):
        return path

    # Otherwise build full URL
    return BASE_URL + path

def download(url):
    download_path = os.path.expanduser("~/Documents")

    ydl_opts = {
        "format": "best",
        "merge_output_format": "mp4",

        "http_headers": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "https://iframe.mediadelivery.net/",
            "Origin": "https://iframe.mediadelivery.net",
        },

        # Optimization: Use aria2c for extremely fast multi-threaded downloads
        "concurrent_fragment_downloads": 10,
        "external_downloader": "aria2c",
        "external_downloader_args": {
            "default": ["-x", "16", "-k", "1M"]
        },

        # Use native downloader to handle AES-128 and .dts segments natively
        "hls_use_native": True,
        "fixup": "detect_or_warn",

        "outtmpl": os.path.join(download_path, "%(title)s.%(ext)s"),
        "quiet": False,
        "no_warnings": False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    while True:
        try:
            print("\n=== CDN HLS Downloader ===")
            print("Paste ONLY path like:")
            print("/abc123/720p/video.m3u8 (or type 'exit' to quit)\n")

            user_input = input("URL/Path: ").strip()

            if not user_input or user_input.lower() == 'exit':
                print("Exiting.")
                break

            full_url = build_url(user_input)

            print("\nFinal URL:")
            print(full_url)
            print("\nDownloading...\n")

            download(full_url)

            print("\n✅ Done!")

        except KeyboardInterrupt:
            print("\nCancelled.")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")