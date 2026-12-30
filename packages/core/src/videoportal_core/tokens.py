import base64
import hashlib
import time


def nginx_secure_hash(payload: str) -> str:
    digest = hashlib.md5(payload.encode("utf-8")).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def media_prefix(asset_id: str, version: int) -> str:
    return f"hls/{asset_id}/{version}"


def issue_media_token(
    prefix: str,
    secret: str,
    ttl_seconds: int,
    now: int | None = None,
) -> tuple[str, int]:
    expires = int(now if now is not None else time.time()) + ttl_seconds
    token = nginx_secure_hash(f"{expires}/{prefix}/{secret}")
    return token, expires


def media_playback_path(
    asset_id: str,
    version: int,
    secret: str,
    ttl_seconds: int,
) -> tuple[str, int]:
    prefix = media_prefix(asset_id, version)
    token, expires = issue_media_token(prefix, secret, ttl_seconds)
    return f"/media/{token}/{expires}/{prefix}/master.m3u8", expires


def hash_refresh_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()
