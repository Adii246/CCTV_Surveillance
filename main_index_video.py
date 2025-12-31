#!/usr/bin/env python3
"""
Command-line script to index a video for semantic search.

Usage:
    python main_index_video.py --video path/to/video.mp4 --id my_video
    python main_index_video.py --video video.mp4 --id test --model ViT-B-32 --fp16

This will:
1. Extract frames from the video at 3 FPS
2. Encode all frames using the specified CLIP model
3. Build a FAISS index for fast similarity search
4. Save everything to data/indexed/<video_id>/
"""

import argparse
import sys
from pathlib import Path

from video_search.config import DEFAULT_CLIP_MODEL, AVAILABLE_MODELS, get_display_name
from video_search.indexing.index_builder import build_index_for_video


def main() -> int:
    """Main entry point for video indexing."""
    # Build model choices help text
    model_help_lines = ["Available models:"]
    for key in AVAILABLE_MODELS:
        display = get_display_name(key)
        model_help_lines.append(f"  {key}: {display}")
    model_choices_text = "\n".join(model_help_lines)
    
    parser = argparse.ArgumentParser(
        description="Index a video for semantic search using CLIP and FAISS.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
{model_choices_text}

Examples:
  python main_index_video.py --video my_video.mp4 --id my_video
  python main_index_video.py --video videos/demo.mp4 --id demo --model ViT-B-32
  python main_index_video.py --video test.mp4 --id test --model EVA02-L-14 --fp16
        """,
    )
    
    parser.add_argument(
        "--video",
        type=str,
        required=True,
        help="Path to the video file to index",
    )
    
    parser.add_argument(
        "--id",
        type=str,
        required=True,
        help="Unique identifier for this video (used as folder name)",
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
    
    # Validate video path
    video_path = Path(args.video)
    if not video_path.exists():
        print(f"Error: Video file not found: {video_path}")
        return 1
    
    # Validate video ID
    if not args.id:
        print("Error: Video ID cannot be empty")
        return 1
    
    # Run indexing
    try:
        build_index_for_video(
            video_path=video_path,
            video_id=args.id,
            model_name=args.model,
            use_fp16=args.fp16,
        )
        print("\n✓ Indexing completed successfully!")
        print(f"  You can now search this video using: python main_search_video.py --id {args.id} --query \"your query\"")
        return 0
        
    except RuntimeError as e:
        print(f"\n✗ Error during indexing: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
