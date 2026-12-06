"""ffmpeg and ffprobe as measuring instruments (stream facts, loudness, the level of sound over time, still frames, speech audio to send elsewhere, pictures of sound), and the encoder that turns rendered graphics into the alpha intermediate FilmCraft composites. Nothing here edits the user's media."""

from .encode import AlphaWriter
from .envelope import envelope
from .extract import extract_audio, extract_frame
from .loudness import Loudness, loudness
from .pictures import spectrum_picture, wave_picture
from .probe import AudioStream, Media, VideoStream, probe, status, tool

__all__ = ["probe", "Media", "VideoStream", "AudioStream", "loudness", "Loudness", "extract_frame", "extract_audio", "envelope", "wave_picture", "spectrum_picture", "tool", "status", "AlphaWriter"]
