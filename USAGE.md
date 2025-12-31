# Semantic Video Search - Usage Guide

## 1. Environment Setup

### Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux/macOS
```

### Install PyTorch with CUDA

```bash
# For CUDA 12.1 (adjust version as needed: cu118, cu121, cu124)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

### Install Other Dependencies

```bash
pip install -r requirements.txt
```

### Install FFmpeg

FFmpeg must be available in your system PATH.

**Windows:**
```bash
winget install ffmpeg
# or
choco install ffmpeg
```

**Verify installation:**
```bash
ffmpeg -version
```

---

## 2. Index a Video (CLI)

Before searching, you must index your video to extract frames and build embeddings.

### Basic Command

```bash
python main_index_video.py --video "C:\path\to\video.mp4" --id demo1
```

### With FP16 (faster, less memory)

```bash
python main_index_video.py --video "C:\path\to\video.mp4" --id demo1 --fp16
```

### With Different Model

```bash
python main_index_video.py --video "C:\path\to\video.mp4" --id demo1 --model ViT-B-32
```

### What Happens

1. Frames are extracted at 3 FPS to `data/indexed/demo1/frames/`
2. CLIP model encodes all frames into embeddings
3. FAISS index is saved to `data/indexed/demo1/ViT-L-14.index`
4. Metadata is saved to `data/indexed/demo1/ViT-L-14_meta.json`

---

## 3. Search via CLI

### Basic Command

```bash
python main_search_video.py --id demo1 --query "person walking"
```

### With Custom K and Model

```bash
python main_search_video.py --id demo1 --query "red car on the road" --k 10 --model ViT-B-32
```

### With FP16

```bash
python main_search_video.py --id demo1 --query "sunset" --k 5 --fp16
```

### Output

Results show:
- Rank (#1, #2, etc.)
- Similarity score (higher = more relevant)
- Timestamp in seconds
- Frame file path

---

## 4. Run the Tkinter GUI

### Launch

```bash
python main_ui.py
```

### Indexing a Video (GUI)

The GUI now includes a full indexing panel:

1. **Browse**: Click "Browse..." to select a video file (.mp4, .avi, .mkv, etc.)
2. **Video ID**: Auto-generated from filename, or enter your own
3. **Model**: Select the CLIP model (ViT-L-14 is most accurate, ViT-B-32 is faster)
4. **Use FP16**: Check for faster GPU inference
5. **Index Video**: Click to start indexing

A progress bar shows during indexing. When complete, the Video ID is automatically filled in the search panel.

### Searching a Video (GUI)

1. **Video ID**: Enter the ID you used during indexing (e.g., `demo1`)
2. **Model**: Select the CLIP model (must match what was used for indexing)
3. **Top-K**: Choose how many results to show (1-50)
4. **Use FP16**: Check for faster inference on GPU
5. **Query**: Type your natural language search (e.g., "man holding a bag")
6. **Search**: Click the button or press Enter

### Results

- Thumbnails of matching frames (200x200)
- Timestamp in seconds
- Similarity score
- Frame filename
- Scrollable results area

---

## 5. Project Structure

```
project/
├── main_index_video.py     # CLI: Index a video
├── main_search_video.py    # CLI: Search indexed video
├── main_ui.py              # GUI entry point
├── requirements.txt        # Dependencies
├── data/
│   └── indexed/            # Indexed video data
│       └── <video_id>/
│           ├── frames/     # Extracted frames
│           ├── ViT-L-14.index
│           └── ViT-L-14_meta.json
└── video_search/
    ├── config.py           # Configuration
    ├── models/
    │   └── clip_model.py   # CLIP wrapper
    ├── io/
    │   ├── video_io.py     # FFmpeg extraction
    │   └── metadata.py     # JSON handling
    ├── indexing/
    │   └── index_builder.py
    ├── search/
    │   └── searcher.py
    └── ui/
        └── tk_app.py       # Tkinter GUI
```

---

## 6. Tips

- **Short videos work best**: System is optimized for videos < 10 minutes
- **Use FP16 on GPU**: Significantly faster with minimal quality loss
- **ViT-L-14 is more accurate**: But slower than ViT-B-32
- **Same model for index and search**: Must use the same CLIP model for both
- **Multiple indices**: You can index the same video with different models
- **GUI indexing**: The GUI automatically copies the video ID to search after indexing

---

## 7. People Counting (New)

A new People Counting CLI is available for real-time counting on video files and live webcam/CCTV streams.

Usage examples:

```bash
# Run on webcam (index 0), interactively set ROI and counting line
python main_people_count.py --source 0 --roi --line

# Run on a video file and save counts to CSV
python main_people_count.py --source "C:\path\to\video.mp4" --save people_counts.csv --model yolov8n-seg.pt --conf 0.45

# Use CPU if GPU not available
python main_people_count.py --source 0 --device cpu
```

Features:

- Uses YOLOv8 (ultralytics) for person detection (filters class 0 = person)
- Lightweight IoU tracker for ID assignment
- Support for interactive ROI selection and interactive counting line placement
- Real-time in/out counters displayed on the video feed
- CSV logging of events (timestamp, frame, id, event, counts)
- Options for model path, confidence threshold, image size, and FP16

Performance tips:

- Use `yolov8n-seg.pt` or `yolov8s-seg.pt` for real-time on laptop GPUs (e.g., RTX 3050)
- Enable `--half` on CUDA devices for FP16 inference (may improve speed)
- Reduce `--imgsz` to 512 or 416 for faster inference at some accuracy cost

---

End of usage guide.

