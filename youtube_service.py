from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.proxies import WebshareProxyConfig
from pytubefix import YouTube
import re
import os

def extract_video_id(url):
    """
    Examples:
    - http://youtu.be/SA2iWivDJiE
    - http://www.youtube.com/watch?v=_oPAwA_Udwc&feature=feedu
    - http://www.youtube.com/embed/SA2iWivDJiE
    - http://www.youtube.com/v/SA2iWivDJiE?version=3&amp;hl=en_US
    """
    query = re.search(r'(?:v=|\/)([0-9A-Za-z_-]{11}).*', url)
    if query:
        return query.group(1)
    return None

def get_youtube_info(url, with_proxy=False):
    response_data = {
        "video_id": None,
        "details": {},
        # "transcript": None,
        "transcript_text": None,
        "error": None,
        "details_error": None,
        "transcript_error": None
    }

    video_id = extract_video_id(url)
    if not video_id:
        response_data["error"] = "Invalid YouTube URL"
        return response_data

    response_data["video_id"] = video_id

    # Fetch Video Details using pytubefix
    try:
        yt = YouTube(url)
        response_data["details"] = {
            "title": yt.title,
            "author": yt.author,
            "length_seconds": yt.length,
            "views": yt.views,
            "publish_date": str(yt.publish_date),
            "rating": yt.rating,
            "thumbnail_url": yt.thumbnail_url,
            "description": yt.description
        }
    except Exception as e:
        response_data["details_error"] = f"Failed to fetch details: {str(e)}"

    # Fetch Transcript
    try:
        # Configure proxy only if explicitly requested and credentials are available
        proxy_username = os.environ.get("WEBSHARE_PROXY_USERNAME")
        proxy_password = os.environ.get("WEBSHARE_PROXY_PASSWORD")
        
        if with_proxy and proxy_username and proxy_password:
            # Use Webshare proxy to avoid IP bans
            ytt_api = YouTubeTranscriptApi(
                proxy_config=WebshareProxyConfig(
                    proxy_username=proxy_username,
                    proxy_password=proxy_password,
                )
            )
        else:
            # Use without proxy (default behavior)
            ytt_api = YouTubeTranscriptApi()
        
        transcript_obj = ytt_api.fetch(video_id)
        transcript_list = transcript_obj.to_raw_data()
        
        # response_data["transcript"] = transcript_list
        # Merge transcript text
        response_data["transcript_text"] = " ".join([item['text'] for item in transcript_list]).replace('\n', ' ')
    except Exception as e:
        response_data["transcript_error"] = f"Failed to fetch transcript: {str(e)}"

    return response_data
