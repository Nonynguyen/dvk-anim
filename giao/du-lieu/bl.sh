#!/bin/bash
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
exec 2>&1; "$DVK_BLENDER" -b --factory-startup "$@" 2>&1 | grep --line-buffered -v "^Fra:\|^Saved\|^ Time\|^Time\|^$\|Read blend\|Blender quit\|^Info" 
