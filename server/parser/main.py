from googleapiclient.discovery import build
import os
import dotenv
import re

tag_regexp = r'^[a-zA-Z0-9_.-]*$'

dotenv.load_dotenv()

API_KEY = os.environ.get("YOUTUBE_API_KEY")

def parse_tags(q: str, key: str = API_KEY):
    try:
        youtube = build("youtube", "v3", developerKey=key)

        search_response = youtube.search().list(
            q=q,
            part="snippet",
            maxResults=50,
            type="video"
        ).execute()
    except:
        return Exception("Failed get tags from API")
    
    ids = []

    for item in search_response.get("items", []):
        print(f"Title: {item['snippet']['title']}")
        print(f"Video ID: {item['id']['videoId']}")
        ids.append(item['id']['videoId'])
        print("-" * 20)

    tags_stats = dict()

    videos = youtube.videos().list(
            part="snippet",
            id= ",".join(ids),
    ).execute()

    for video in videos.get("items", []):
        print(video['snippet']['title'])
        if 'tags' in video['snippet']:
            for tag in video['snippet']['tags']:
                if re.match(tag_regexp, tag):
                    if tag not in tags_stats:
                        tags_stats[tag] = 1
                    else:
                        tags_stats[tag] += 1
    sorted_tags = sorted(tags_stats, key=lambda item: tags_stats[item], reverse=True)

    return ", ".join(sorted_tags[0:min(50, len(sorted_tags)-1)])