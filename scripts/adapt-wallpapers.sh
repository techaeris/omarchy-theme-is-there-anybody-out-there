#!/usr/bin/env bash
# Regenerate all 27 framed 2880x1800 (16:10) WebP wallpapers for
# "Is There Anybody Out There?" (`is-there-anybody-out-there`) from curated source art.
#
# Usage:
#   ./scripts/adapt-wallpapers.sh [SOURCE_DIR] [OUTPUT_DIR]
#
# Defaults:
#   SOURCE_DIR: "$HOME/Pictures/Is There Anybody Out There"
#   OUTPUT_DIR: "<repo>/backgrounds"

set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SOURCE_DIR="${1:-$HOME/Pictures/Is There Anybody Out There}"
OUTPUT_DIR="${2:-$REPO_DIR/backgrounds}"
ASSETS_DIR="${ASSETS_DIR:-$REPO_DIR/assets}"
WATERMARK_TEXT="${WATERMARK_TEXT:-BUILT BY TECHAERIS}"

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "Error: Source artwork directory not found: $SOURCE_DIR" >&2
  echo "Usage: $0 [SOURCE_DIR] [OUTPUT_DIR]" >&2
  exit 1
fi

if ! command -v rsvg-convert >/dev/null 2>&1; then
  echo "Error: rsvg-convert (librsvg) is required to render the vector brick & prism frames." >&2
  exit 1
fi

echo "==> Adapting 27 Is There Anybody Out There? plates into 2880x1800 WebP..."
echo "    Source:    $SOURCE_DIR"
echo "    Output:    $OUTPUT_DIR"
echo "    Watermark: $WATERMARK_TEXT"

if command -v uv >/dev/null 2>&1; then
  uv run --with pillow --with numpy python3 "$SCRIPT_DIR/generate-wallpapers.py" \
    --source-dir "$SOURCE_DIR" \
    --output-dir "$OUTPUT_DIR" \
    --assets-dir "$ASSETS_DIR" \
    --watermark "$WATERMARK_TEXT"
else
  python3 "$SCRIPT_DIR/generate-wallpapers.py" \
    --source-dir "$SOURCE_DIR" \
    --output-dir "$OUTPUT_DIR" \
    --assets-dir "$ASSETS_DIR" \
    --watermark "$WATERMARK_TEXT"
fi
