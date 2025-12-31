#!/usr/bin/env python3
"""
GUI entry point for the Intelligent CCTV Toolkit.

Usage:
    python main_ui.py

This launches a tabbed GUI with:
- Search: Index videos and search with natural language queries
- Segmentation: Instance segmentation on video frames
- Settings: FPS configuration, GPU info, and more
"""

from video_search.ui import run_app


if __name__ == "__main__":
    run_app()
