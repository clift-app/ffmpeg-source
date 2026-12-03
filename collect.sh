#!/bin/bash
# Runs inside the FFmpeg-Builds base image: fetches the sources of every stage enabled for win64 lgpl 9.0,
# using each script's own download commands (the same ones download.sh runs).
set -eo pipefail
shopt -s dotglob
cd /builds
source util/vars.sh win64 lgpl 9.0
: > /out/stages.txt
for STAGE in scripts.d/*.sh scripts.d/*/*.sh; do
    NAME="$(basename "$STAGE" .sh)"
    STG="$(
        SELF="$STAGE"; STAGENAME="$NAME"
        source util/dl_functions.sh
        source "$STAGE"
        ffbuild_enabled || exit 0
        ffbuild_dockerdl
    )"
    [[ -z "$STG" ]] && continue
    echo "== $NAME"
    W="$(mktemp -d)"
    ( cd "$W"; eval "set -e; $STG" )
    tar -I "xz -T0" -cf "/out/lib/$NAME.tar.xz" -C "$W" .
    CONF="$(SELF="$STAGE"; source util/dl_functions.sh; source "$STAGE"; ffbuild_configure || true)"
    echo "$NAME $CONF" >> /out/stages.txt
    rm -rf "$W"
done
