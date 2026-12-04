# def add(*nums):
#     print(type(nums))
#     print(nums)
#     print(sum(nums))
# add(1,2,3,4,5)


# from pytube import Playlist
# p=Playlist("https://www.youtube.com/watch?v=mkE8WSS51mA&list=RDmkE8WSS51mA&start_radio=1")
# for videos in p.videos:
#     print(videos.title)

import yt_dlp

url = "https://www.youtube.com/watch?v=mkE8WSS51mA&list=RDmkE8WSS51mA&start_radio=1"

ydl_opts = {
    'extract_flat': True,  # Fast extraction without downloading
    'playlistend': 25,     # Limit items since Mixes can be infinite
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    for entry in info.get('entries', []):
        print(entry.get('title'), "-", entry.get('url'))