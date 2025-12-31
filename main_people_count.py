"""CLI entrypoint for People Counting feature."""
import argparse
from video_search.people_counting.people_counter import PeopleCounter


def parse_args():
    p = argparse.ArgumentParser(description="People Counting - real-time counting using YOLOv8 and a simple tracker")
    p.add_argument("--source", default="0", help="Video source: filepath or webcam index (default 0)")
    p.add_argument("--model", default="yolov8n-seg.pt", help="YOLOv8 model path or name")
    p.add_argument("--device", default=None, help="Device to use (cuda or cpu). Auto-detected if not set")
    p.add_argument("--conf", type=float, default=0.4, help="Confidence threshold")
    p.add_argument("--imgsz", type=int, default=640, help="Inference image size")
    p.add_argument("--half", action="store_true", help="Use FP16 if supported (CUDA only)")
    p.add_argument("--roi", action="store_true", help="Interactively select ROI on first frame")
    p.add_argument("--line", action="store_true", help="Interactively set counting line (default is center line)")
    p.add_argument("--save", default=None, help="CSV file to log counts")
    p.add_argument("--no-display", dest="display", action="store_false", help="Disable display window")
    return p.parse_args()


def main():
    args = parse_args()
    device = args.device
    pc = PeopleCounter(model_path=args.model, device=device, conf_thresh=args.conf, imgsz=args.imgsz, half=args.half)
    pc.run(source=args.source, interactive_roi=args.roi, interactive_line=args.line, save_csv=args.save, display=args.display) 


if __name__ == "__main__":
    main()
