# YouTube Transcript & Details API

A simple, containerized Python Flask API that retrieves YouTube video details (title, views, etc.) and transcripts (subtitles).

## Features
- Fetches video metadata using `pytubefix`.
- Fetches transcripts using `youtube-transcript-api`.
- Returns full merged transcript text for easy processing.
- Dockerized for easy deployment (Local & Production).
- Fault-tolerant: Returns 200 OK even on partial failures, with error messages in the response body.

## Prerequisites
- Docker & Docker Compose
- Or Python 3.11+

## Quick Start (Docker)

### Local Development
To run the API locally with hot-reloading (changes to code reflect immediately):

```bash
docker-compose up --build
```
The API serves at `http://localhost:8000`.

### Production Deployment
For production, you can run the Docker container in detached mode. The `docker-compose.yml` is already configured for a basic setup.

```bash
# Start in background
docker-compose up --build -d
```

## API Usage

**Endpoint**: `POST /get_video_info`

**Description**: Get video details and transcript.

**Request Body**:
```json
{
  "url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

**Example Request**:
```bash
curl -X POST -H "Content-Type: application/json" \
     -H "x-api-key: super-secret-key-123" \
     -d '{"url":"https://www.youtube.com/watch?v=qYNweeDHiyU"}' \
     http://localhost:8000/get_video_info
```

**Security**:
The API requires an `x-api-key` header. The key is configured via the `API_SECRET_KEY` environment variable in `docker-compose.yml`.
- Default in docker-compose: `super-secret-key-123`

**Response Format**:
```json
{
  "video_id": "qYNweeDHiyU",
  "details": {
    "title": "Video Title",
    "author": "Channel Name",
    "views": 123456,
    "description": "...",
    "thumbnail_url": "...",
    "length_seconds": 600
  },
  "transcript": [
    {
      "text": "Hello world",
      "start": 0.0,
      "duration": 2.0
    },
    ...
  ],
  "transcript_text": "Hello world ... (all text merged)",
  "error": null,
  "details_error": null,
  "transcript_error": null
}
```

## Error Handling
The API always returns HTTP Code `200 OK`. Check the `error`, `details_error`, or `transcript_error` fields in the JSON response for any issues.

Example Failure Response:
```json
{
    "error": "Invalid YouTube URL"
}
```

### Invalid Route
If you try to access a non-existent route, you will receive:
```json
{
  "error": "Invalid route"
}
```
