"""
Step 1: Read video file and extract basic metadata.

Standalone usage:
    python -m src.video.reader
    python -m src.video.reader path/to/video.mp4
"""

import sys
from dataclasses import dataclass
import cv2


@dataclass
class VideoInfo:
    path: str
    duration: float    # seconds
    fps: float
    frame_count: int
    width: int
    height: int

    def __str__(self) -> str:
        m, s = divmod(int(self.duration), 60)
        h, m = divmod(m, 60)
        duration_str = f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
        return (
            f"Path:        {self.path}\n"
            f"Duration:    {duration_str} ({self.duration:.2f}s)\n"
            f"FPS:         {self.fps:.2f}\n"
            f"Frames:      {self.frame_count}\n"
            f"Resolution:  {self.width}x{self.height}"
        )


def read_video_info(video_path: str) -> VideoInfo:
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    duration = frame_count / fps if fps > 0 else 0.0

    cap.release()

    return VideoInfo(
        path=video_path,
        duration=duration,
        fps=fps,
        frame_count=frame_count,
        width=width,
        height=height,
    )


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/input/lesson.mp4"
    info = read_video_info(path)
    print(info)
