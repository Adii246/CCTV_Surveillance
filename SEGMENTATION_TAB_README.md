# Segmentation Tab - Implementation Summary

## Overview

A comprehensive Tkinter-based segmentation tab has been implemented for the Intelligent CCTV Toolkit. The tab allows users to mark objects on video frames and track them across the entire video using GPU-accelerated models.

## Architecture

The implementation is modular, split into small, focused files:

### Core Modules

1. **`video_search/models/segmentation/model_loader.py`** (existing)
   - Handles loading YOLOv8 and SAM models
   - Provides unified inference interface
   - GPU/CUDA support

2. **`video_search/models/segmentation/tracker.py`** (new)
   - Object tracking across video frames
   - Supports YOLOv8 tracker, mask propagation, and hybrid methods
   - Handles frame-by-frame mask updates

3. **`video_search/models/segmentation/mask_utils.py`** (existing)
   - Mask propagation using optical flow
   - Coordinate transformations (canvas ↔ frame)
   - Mask blending and overlay utilities

4. **`video_search/io/segmentation_video_io.py`** (existing)
   - Video reading/writing with FPS preservation
   - Camera capture support
   - Frame-by-frame access

5. **`video_search/ui/widgets/progress_dialog.py`** (new)
   - Modal progress dialog with cancel support
   - Thread-safe progress updates
   - Percentage display

6. **`video_search/ui/tabs/segmentation_tab.py`** (new)
   - Main tab implementation
   - UI components and event handling
   - Background processing coordination

## Features

### UI Components

- **Input Controls**: Video upload, camera toggle, stop
- **Model Selection**: YOLOv8 / SAM radio buttons, load button
- **Resolution Presets**: Original, 720p, 480p, 360p
- **Frame Skip**: Slider to skip frames during playback
- **Playback Controls**: First, Previous, Play/Pause, Next, Last
- **Drawing Tools**: Polygon and Brush modes with size control
- **Object List**: Shows all marked objects with IDs and names
- **Tracking**: Track Object button
- **Export**: Save Video, Export Masks

### Functionality

1. **Video/Camera Input**
   - Upload video files (MP4, AVI, MOV, MKV)
   - Real-time camera capture
   - Frame-by-frame navigation

2. **Object Marking**
   - Polygon tool: Click points to create polygon mask
   - Brush tool: Draw freehand mask
   - Automatic SAM refinement when SAM model is loaded
   - Multiple objects per frame

3. **Object Tracking**
   - GPU-accelerated tracking using YOLOv8 or mask propagation
   - Hybrid method with automatic fallback
   - Progress dialog with cancel support
   - Background processing (non-blocking UI)

4. **Export Options**
   - Save video with mask overlays
   - Export masks as PNG images
   - Preserves original FPS and resolution

## Dependencies

### Required
- `torch` (with CUDA support)
- `ultralytics` (YOLOv8)
- `opencv-python`
- `numpy`
- `Pillow`

### Optional (for SAM)
- `segment-anything` (install via git)
- SAM checkpoint files (download separately)

See `video_search/models/segmentation/README.md` for detailed dependency information.

## Usage

### Basic Workflow

1. **Load Video or Start Camera**
   - Click "Upload Video" or "Start Camera"
   - Video frames appear on canvas

2. **Load Model**
   - Select model type (YOLOv8 or SAM)
   - Click "Load Model"
   - Wait for confirmation

3. **Mark Object**
   - Pause video (if playing)
   - Select drawing tool (Polygon or Brush)
   - Draw on canvas to mark object
   - Object appears in object list

4. **Track Object**
   - Select object from list
   - Click "Track Object"
   - Wait for processing (progress dialog shown)
   - Review tracked masks

5. **Export**
   - Click "Save Video" to export with masks
   - Or "Export Masks" to save mask images

### Testing

#### Test with Sample Video

```bash
python main_ui.py
```

1. Navigate to Segmentation tab
2. Click "Upload Video" and select a video file
3. Load YOLOv8 model (click "Load Model")
4. Navigate to a frame with an object
5. Draw polygon around object
6. Click "Track Object"
7. Wait for processing
8. Export result

#### Test with Camera

1. Click "Start Camera"
2. Wait for camera feed
3. Draw on current frame
4. Note: Tracking requires video file (not camera)

## Technical Details

### Threading Model

- **Main Thread**: UI updates, widget manipulation
- **Background Thread**: Video processing, model inference
- **Communication**: Queue-based (result_queue, progress_queue)
- **Synchronization**: tk.after() for UI updates from background threads

### Coordinate Transformations

- Canvas coordinates ↔ Frame coordinates
- Handles scaling, centering, and aspect ratio
- Used for drawing tools and mask display

### GPU Usage

- Models run on GPU when available
- Automatic fallback to CPU with warning
- CUDA OOM error handling
- Memory management for large videos

### Error Handling

- CUDA out of memory: User-friendly error message
- Model load failures: Detailed error with suggestions
- Missing dependencies: Clear installation instructions
- Invalid inputs: Validation and warnings

## File Structure

```
video_search/
├── models/
│   └── segmentation/
│       ├── __init__.py
│       ├── model_loader.py      (existing)
│       ├── mask_utils.py         (existing)
│       ├── tracker.py            (new)
│       └── README.md             (new)
├── io/
│   └── segmentation_video_io.py  (existing)
└── ui/
    ├── tabs/
    │   ├── __init__.py           (updated)
    │   └── segmentation_tab.py   (new)
    └── widgets/
        ├── __init__.py           (new)
        └── progress_dialog.py    (new)
```

## Integration

The tab is integrated into the main application:

1. Added to `video_search/ui/tabs/__init__.py`
2. Imported in `video_search/ui/main_window.py`
3. Added to tab creation in `_create_tabs()`
4. Appears as "Segmentation" tab in UI

## Performance Considerations

1. **Resolution Presets**: Use lower resolutions for faster processing
2. **Frame Skip**: Skip frames during playback to reduce processing
3. **Model Selection**: YOLOv8 is faster, SAM provides higher quality
4. **GPU Memory**: Monitor VRAM usage, reduce image size if needed
5. **Background Processing**: UI remains responsive during tracking

## Future Enhancements

Potential improvements:
- Multi-frame mask storage (currently stores single mask per object)
- Batch processing for multiple objects
- Mask editing tools (erode, dilate, refine)
- Timeline scrubber for video navigation
- Project save/load functionality
- More tracking algorithms (DeepSORT, etc.)

## Troubleshooting

### GPU Not Detected
- Check CUDA installation: `python -c "import torch; print(torch.cuda.is_available())"`
- Verify GPU drivers are installed
- Application will work on CPU but will be slow

### Model Load Fails
- Check that model files exist
- For SAM: Download checkpoint from official repository
- Verify CUDA version compatibility

### Tracking Fails
- Ensure video is loaded (not camera)
- Check that object is marked correctly
- Verify model is loaded
- Check GPU memory availability

### Performance Issues
- Reduce resolution preset
- Use smaller YOLOv8 model (n instead of x)
- Enable frame skip
- Close other GPU applications

## License

Same as main project.

