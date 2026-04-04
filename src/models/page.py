from dataclasses import dataclass, field
from typing import List


@dataclass
class TranscriptSegment:
    """A single speech-to-text segment with timestamps."""
    start: float   # seconds
    end: float     # seconds
    text: str


@dataclass
class PageNote:
    """Represents one slide/page in the lecture."""
    page_id: int
    start_time: float          # seconds, when this page begins
    end_time: float            # seconds, when the next page begins
    screenshot_path: str       # path to the representative screenshot
    segments: List[TranscriptSegment] = field(default_factory=list)
    summary: str = ""

    @property
    def transcript(self) -> str:
        """Full transcript text for this page, joined from segments."""
        return " ".join(seg.text.strip() for seg in self.segments)

    @property
    def duration(self) -> float:
        return self.end_time - self.start_time

    def format_time(self, seconds: float) -> str:
        m, s = divmod(int(seconds), 60)
        h, m = divmod(m, 60)
        if h:
            return f"{h}:{m:02d}:{s:02d}"
        return f"{m}:{s:02d}"

    @property
    def time_range(self) -> str:
        return f"{self.format_time(self.start_time)} - {self.format_time(self.end_time)}"

    def __repr__(self) -> str:
        return (
            f"PageNote(page_id={self.page_id}, "
            f"time={self.time_range}, "
            f"segments={len(self.segments)}, "
            f"chars={len(self.transcript)})"
        )
