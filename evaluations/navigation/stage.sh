#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
dest=$1
mkdir -p "$dest"
tmp=$(mktemp -d "$dest/.stage.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
export_tree() {
    path=$1 project=$2 ref=$3
    if [ -n "${MIRROR:-}" ]; then
        repo="$MIRROR/$project.git"
        archive="$MIRROR/$project.tar.gz"
        if [ -f "$archive" ]; then
            gzip -dc "$archive" > "$tmp/files.tar"
            test "$(git get-tar-commit-id < "$tmp/files.tar")" = "$ref"
            echo "$ref" >> "$tmp/revisions"
            mkdir -p "$tmp/tree/$path"
            tar -xf "$tmp/files.tar" --strip-components=1 -C "$tmp/tree/$path"
            rm -f "$tmp/files.tar"
            return
        fi
    else
        url="https://github.com/$project.git"
        if [ "$project" = yoctoproject/poky ]; then url=https://git.yoctoproject.org/poky; fi
        repo="$tmp/source"
        git init -q --bare "$repo"
        git -C "$repo" fetch --quiet --depth=1 "$url" "$ref"
        ref=FETCH_HEAD
    fi
    git -C "$repo" rev-parse "$ref^{commit}" >> "$tmp/revisions"
    git -C "$repo" archive "$ref" > "$tmp/files.tar"
    mkdir -p "$tmp/tree/$path"
    tar xf "$tmp/files.tar" -C "$tmp/tree/$path"
    rm -f "$tmp/files.tar"
    rm -rf "$tmp/source"
}
export_tree uhd EttusResearch/uhd 006d7f7646fb66f2ae635cb44ef6442a6ad4fba7
export_tree u-boot u-boot/u-boot 6d41f0a39d6423c8e57e92ebbe9f8c0333a63f72
export_tree ImageMagick ImageMagick/ImageMagick a2d96f40e707ba54b57e7d98c3277d3ea6611ace
export_tree cpu Zshoham/c64xemu 6ef32d3c52387f4962b83236a5ed3a6913fca394
export_tree carrier/meta-tracy yossizap/meta-tracy 557bc1b0b95e9201f9e67e77dbba996f80f29712
export_tree carrier/meta-tegra OE4T/meta-tegra 94e3db3146dc273ec1df463426c0fcaeacc51b5f
export_tree carrier/poky yoctoproject/poky 393064579dfdd0ed2d4ed4c27d238d7d2292c08b
export_tree carrier/kernel OE4T/linux-tegra-4.9 d4116ecb5c13fe3136840fc409c8018c090ebaed
if [ "${CPU_GUIDES:-keep}" = omit ]; then
    rm -rf "$tmp/tree/cpu/skills"
fi
cp -R "$here/fixtures/." "$tmp/tree/"
for path in "$tmp/tree"/* "$tmp/revisions"; do
    test ! -e "$dest/${path##*/}" || exit 1
done
mv "$tmp/tree"/* "$tmp/revisions" "$dest/"
