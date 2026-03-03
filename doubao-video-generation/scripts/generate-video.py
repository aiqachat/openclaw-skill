#!/usr/bin/env python3
import argparse
import os
import requests
import json
import time
from pathlib import Path
from dotenv import load_dotenv

def main():
    # Load .env file from project root
    env_path = Path(__file__).parent.parent.parent / '.env'
    load_dotenv(env_path)
    
    parser = argparse.ArgumentParser(description='Doubao Seedance Video Generation')
    parser.add_argument('--model', default='doubao-seedance-1-5-pro-251215', 
                        help='Model name: doubao-seedance-1-0-pro-250528, doubao-seedance-1-0-pro-fast-251015, doubao-seedance-1-5-pro-251215')
    parser.add_argument('--prompt', help='Text prompt for video generation')
    parser.add_argument('--resolution', default='1080p', help='Video resolution: 480p, 720p, 1080p')
    parser.add_argument('--ratio', default='16:9', help='Video aspect ratio: 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, adaptive')
    parser.add_argument('--duration', type=int, default=12, help='Video duration in seconds (2-12)')
    parser.add_argument('--images', help='Comma-separated list of input image URLs (1 or 2 images)')
    parser.add_argument('--fps', type=int, help='Video frame rate')
    parser.add_argument('--seed', type=int, default=-1, help='Random seed (-1 for random)')
    parser.add_argument('--watermark', action='store_true', default=False, help='Add watermark to video')
    parser.add_argument('--camera-fixed', action='store_true', default=False, help='Fixed camera with reduced movement')
    parser.add_argument('--generate-audio', action='store_true', default=False, help='Generate audio with video (only doubao-seedance-1-5-pro-251215)')
    parser.add_argument('--draft', action='store_true', default=False, help='Enable draft mode for quick preview (only 480p)')
    parser.add_argument('--draft-task-id', help='Draft task ID for generating final high-quality video')
    parser.add_argument('--service-tier', help='Service tier: flex for offline mode')
    parser.add_argument('--task-id', help='Task ID to query (for task status mode)')
    parser.add_argument('--poll', action='store_true', default=False, help='Poll task until completion (requires --task-id)')
    parser.add_argument('--poll-interval', type=int, default=10, help='Poll interval in seconds')
    parser.add_argument('--output', help='Output file to save JSON response')
    args = parser.parse_args()

    # Get API credentials from environment
    api_key = os.getenv('DOUBBAO_API_KEY')
    api_base = os.getenv('DOUBBAO_VIDEO_API_BASE', 'https://api.cozex.cn/v1/video/generations')
    
    if not api_key:
        print("Error: DOUBBAO_API_KEY not found in .env file or environment variables")
        print(f"Please create a .env file at: {env_path}")
        exit(1)

    # If task ID is provided, query task instead of creating new one
    if args.task_id:
        query_task(args.task_id, api_key, api_base, args.poll, args.poll_interval, args.output)
        return

    # Validate required parameters for video generation
    if not args.prompt and not args.draft_task_id:
        print("Error: Either --prompt or --draft-task-id is required")
        exit(1)

    # Build request payload
    payload = {
        "model": args.model,
        "resolution": args.resolution,
        "ratio": args.ratio,
        "duration": max(2, min(args.duration, 12)),
        "watermark": args.watermark,
        "camerafixed": args.camera_fixed
    }

    if args.prompt:
        payload["prompt"] = args.prompt
    
    if args.draft_task_id:
        payload["draft_task_id"] = args.draft_task_id
    
    if args.images:
        images = [img.strip() for img in args.images.split(',')]
        payload["images"] = images
    
    if args.fps:
        payload["fps"] = args.fps
    
    if args.seed != -1:
        payload["seed"] = args.seed
    
    if args.generate_audio:
        payload["generate_audio"] = True
    
    if args.draft:
        payload["draft"] = True
    
    if args.service_tier:
        payload["service_tier"] = args.service_tier

    # Send request
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    print(f"Sending video generation request to {api_base}...")
    response = requests.post(api_base, headers=headers, json=payload)
    try:
        response.raise_for_status()
        result = response.json()
    except Exception as e:
        print(f"Request failed. Response content:")
        print(response.text)
        raise

    # Print result
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # Save to output if requested
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"\nResponse saved to {args.output}")

    # Print task information
    task_id = result.get('id') or result.get('task_id')
    if task_id:
        print(f"\nTask ID: {task_id}")
        print("Use this task ID to query the status with --task-id")

def query_task(task_id, api_key, api_base, poll=False, poll_interval=10, output=None):
    """Query task status with optional polling"""
    # Use task query endpoint
    query_base = os.environ.get('DOUBBAO_VIDEO_QUERY_BASE', 'https://api.cozex.cn/v1/video/generations')
    url = f"{query_base}/{task_id}"
    
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    
    print(f"Querying task: {task_id}")
    
    while True:
        response = requests.get(url, headers=headers)
        try:
            response.raise_for_status()
            result = response.json()
        except Exception as e:
            print(f"Request failed. Response content:")
            print(response.text)
            raise
        
        # Parse nested response structure: result.data.status
        data = result.get('data', {})
        status = data.get('status', 'UNKNOWN')
        print(f"Status: {status}")
        
        if status in ['SUCCESS', 'FAILED'] or not poll:
            break
        
        print(f"Waiting {poll_interval} seconds...")
        time.sleep(poll_interval)
    
    # Print final result
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # Save to output if requested
    if output:
        with open(output, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"\nResponse saved to {output}")
    
    # Print video URL if available
    if status == 'SUCCESS':
        # Try multiple possible URL locations in the nested structure
        video_url = (
            data.get('url') or 
            data.get('data', {}).get('content', {}).get('video_url')
        )
        if video_url:
            print(f"\nGenerated video URL: {video_url}")
            print("Note: URLs are valid for 24 hours only.")

if __name__ == "__main__":
    main()
