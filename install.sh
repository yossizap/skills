#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
repo=https://github.com/yossizap/skills.git
ref=main
checkout=
install_dir=${XDG_DATA_HOME:-"$HOME/.local/share"}/engineering-skills
while [ "$#" -gt 0 ]; do
    case "$1" in
        --repo|--ref|--checkout|--install-dir)
            option=$1
            [ "$#" -ge 2 ] || { echo "Missing value for $1" >&2; exit 2; }
            case "$option" in
                --repo) repo=$2;;
                --ref) ref=$2;;
                --checkout) checkout=$2;;
                --install-dir) install_dir=$2;;
            esac
            shift 2;;
        --) shift; break;;
        *) break;;
    esac
done
command -v python3 >/dev/null 2>&1 || { echo 'python3 is required' >&2; exit 1; }
if [ -z "$checkout" ]; then
    if [ -e "$install_dir" ]; then
        echo "Checkout already exists: $install_dir. Update it with git, then use --checkout explicitly." >&2
        exit 1
    fi
    command -v git >/dev/null 2>&1 || { echo 'git is required' >&2; exit 1; }
    mkdir -p "$(dirname "$install_dir")"
    git clone --depth 1 --branch "$ref" -- "$repo" "$install_dir"
    checkout=$install_dir
fi
[ -f "$checkout/scripts/install.py" ] || { echo 'Checkout lacks scripts/install.py' >&2; exit 1; }
case "${1:-}" in
    --workstation)
        [ "$#" -eq 1 ] || { echo '--workstation takes no other install options' >&2; exit 2; }
        python3 "$checkout/scripts/install.py" --host all --profiles
        exec python3 "$checkout/scripts/install-routing.py" --host all ;;
    --code-search)
        shift
        exec bash "$checkout/scripts/install-code-search.sh" "$@" ;;
esac
exec python3 "$checkout/scripts/install.py" "$@"
