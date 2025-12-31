#!/usr/bin/env python3
"""
Command-line script to search within an indexed video.

Usage:
    python main_search_video.py --id my_video --query "a person walking"
    python main_search_video.py --id demo --query "red car" --k 10 --model ViT-B-32

This requires the video to have been previously indexed using main_index_video.py.
"""

import argparse
import sys
from pathlib import Path

from video_search.config import DEFAULT_CLIP_MODEL, AVAILABLE_MODELS, get_display_name
from video_search.search.searcher import VideoSearcher


def format_timestamp(seconds: float) -> str:
    """Format timestamp as MM:SS.ms"""
    minutes = int(seconds // 60)
    secs = seconds % 60
    return f"{minutes:02d}:{secs:05.2f}"


def main() -> int:
    """Main entry point for video search."""
    # Build model choices help text
    model_help_lines = ["Available models:"]
    for key in AVAILABLE_MODELS:
        display = get_display_name(key)
        model_help_lines.append(f"  {key}: {display}")
    model_choices_text = "\n".join(model_help_lines)
    
    parser = argparse.ArgumentParser(
        description="Search for frames in an indexed video using natural language.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
{model_choices_text}

Examples:
  python main_search_video.py --id my_video --query "a person walking"
  python main_search_video.py --id demo --query "red car on the road" --k 10
  python main_search_video.py --id test --query "sunset" --model ViT-B-32
        """,
    )
    
    parser.add_argument(
        "--id",
        type=str,
        required=True,
        help="Video ID (folder name under data/indexed/)",
    )
    
    parser.add_argument(
        "--query",
        type=str,
        required=True,
        help="Natural language search query",
    )
    
    parser.add_argument(
        "--k",
        type=int,
        default=5,
        help="Number of top results to return (default: 5)",
    )
    
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_CLIP_MODEL,
        choices=AVAILABLE_MODELS,
        help=f"Model to use (default: {DEFAULT_CLIP_MODEL})",
    )
    
    parser.add_argument(
        "--fp16",
        action="store_true",
        help="Use FP16 precision for faster GPU inference",
    )
    
    args = parser.parse_args()
    
    # Validate inputs
    if not args.id:
        print("Error: Video ID cannot be empty")
        return 1
    
    if not args.query:
        print("Error: Query cannot be empty")
        return 1
    
    if args.k < 1:
        print("Error: k must be at least 1")
        return 1
    
    # Run search
    try:
        print("=" * 60)
        print(f"Video Search")
        print("=" * 60)
        print(f"Video ID: {args.id}")
        print(f"Query: \"{args.query}\"")
        print(f"Model: {get_display_name(args.model)}")
        print(f"Top-K: {args.k}")
        print("=" * 60)
        print()
        
        # Initialize searcher
        searcher = VideoSearcher(
            video_id=args.id,
            model_name=args.model,
            use_fp16=args.fp16,
        )
        
        # Perform search
        results = searcher.search(args.query, k=args.k)
        
        # Display results
        print("\n" + "=" * 60)
        print(f"Search Results ({len(results)} found)")
        print("=" * 60)
        
        if not results:
            print("No results found.")
            return 0
        
        for i, result in enumerate(results, 1):
            score = result["score"]
            timestamp = result["timestamp"]
            frame_path = Path(result["frame_path"])
            
            print(f"\n  #{i}")
            print(f"  Score:     {score:.4f}")
            print(f"  Timestamp: {format_timestamp(timestamp)} ({timestamp:.2f}s)")
            print(f"  Frame:     {frame_path.name}")
            print(f"  Path:      {frame_path}")
        
        print("\n" + "=" * 60)
        return 0
        
    except FileNotFoundError as e:
        print(f"\n✗ Error: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ Error during search: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
