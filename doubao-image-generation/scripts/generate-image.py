#!/usr/bin/env python3
import argparse
import os
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

def main():
    # Load .env file from project root
    env_path = Path(__file__).parent.parent.parent / '.env'
    load_dotenv(env_path)
    
    parser = argparse.ArgumentParser(description='Doubao Seedream Image Generation')
    parser.add_argument('--model', default='doubao-seedream-5-0-260128', 
                        help='Model name: doubao-seedream-4-0-250828, doubao-seedream-4-5-251128, doubao-seedream-5-0-260128')
    parser.add_argument('--prompt', required=True, help='Text prompt for image generation')
    parser.add_argument('--size', default='2K', help='Image size: 2K, 4K, or custom like 2048x2048')
    parser.add_argument('--images', help='Comma-separated list of input image URLs')
    parser.add_argument('--max-images', type=int, default=1, help='Maximum images for sequential generation (1-15)')
    parser.add_argument('--watermark', action='store_true', default=False, help='Add watermark to image')
    parser.add_argument('--sequential', action='store_true', default=False, help='Enable sequential image generation')
    parser.add_argument('--output', help='Output file to save JSON response')
    args = parser.parse_args()

    # Get API credentials from environment
    api_key = os.getenv('DOUBBAO_API_KEY')
    api_base = os.getenv('DOUBBAO_API_BASE', 'https://api.cozex.cn/v1/images/generations')
    
    if not api_key:
        print("Error: DOUBBAO_API_KEY not found in .env file or environment variables")
        print(f"Please create a .env file at: {env_path}")
        exit(1)

    # Build request payload
    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "size": args.size,
        "watermark": args.watermark,
        "stream": False,
        "response_format": "url"
    }

    # Handle images
    if args.images:
        images = args.images.split(',')
        if len(images) == 1:
            payload["image"] = images[0].strip()
        else:
            payload["image"] = [img.strip() for img in images]
    
    # Handle sequential generation
    if args.sequential or args.max_images > 1:
        payload["sequential_image_generation"] = "auto"
        payload["sequential_image_generation_options"] = {
            "max_images": min(args.max_images, 15)
        }
    else:
        payload["sequential_image_generation"] = "disabled"

    # Send request
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    print(f"Sending request to {api_base}...")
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

    # Print image URLs
    if 'data' in result:
        print("\nGenerated image URLs:")
        for i, img in enumerate(result['data']):
            print(f"{i+1}. {img.get('url')} (size: {img.get('size')})")
        print("\nNote: URLs are valid for 24 hours only.")

if __name__ == "__main__":
    main()
