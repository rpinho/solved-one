"""Render a completed evaluation and encode its stored-frame clips."""
from shlex import quote
from unittest.mock import patch

from imageio_ffmpeg import get_ffmpeg_exe

from inspect_robots._html import render_html
from inspect_robots.frames import _frame_filename
from inspect_robots.log import EvalLog, EvalResults, EvalSpec, EvalStats, SceneResult
import numpy as np


def prepare(installed, work, seed):
    frames = work / "frames"
    frames.mkdir()
    rng = np.random.default_rng(seed)
    images = rng.integers(0, 256, size=(180, 16, 16, 3), dtype=np.uint8)
    transcripts = tuple([
        {"role": "user", "content": [
            {"type": "text", "text": "camera 'front' (step 0):"},
            {"type": "text", "text": "[image omitted: streamed camera frame]"},
        ]},
        {"role": "assistant", "content": "Move to the reference marker."},
    ] for _ in range(20))
    for scene_id in ("run A", "run_A"):
        for epoch in range(len(transcripts)):
            for step, image in enumerate(images):
                filename = _frame_filename(f"{scene_id}-e{epoch}", "front", step)
                np.save(frames / filename, image)
    scenes = tuple(SceneResult(
        scene_id=scene_id, status="success", reduced={"done": 1},
        epochs=tuple({"done": 1} for _ in transcripts), policy_transcripts=transcripts,
    ) for scene_id in ("run A", "run_A"))
    log = EvalLog(
        version=1, status="success",
        eval=EvalSpec(
            task="camera exercise", policy="scripted", embodiment="arm",
            created="2026-11-28T00:00:00Z", inspect_robots_version="0.7.0",
        ),
        results=EvalResults(total_scenes=len(scenes), total_trials=len(scenes) * len(transcripts)),
        stats=EvalStats(started_at="start", completed_at="end", duration_s=42, total_steps=7200),
        samples=scenes,
    )

    encoder = work / "encode-on-one-cpu"
    encoder.write_text(f"#!/bin/sh\nexec {quote(get_ffmpeg_exe())} -cpucount 1 \"$@\"\n")
    encoder.chmod(0o700)

    def sample():
        def call():
            with patch("inspect_robots._html.shutil.which", return_value=str(encoder)):
                html = render_html(log, title="Camera report", frames_dir=frames)
            if html.count('<video controls') != len(scenes) * len(transcripts):
                raise RuntimeError("Expected one encoded video per trial")
            return {"report": html.encode("utf-8")}

        return call

    return sample
