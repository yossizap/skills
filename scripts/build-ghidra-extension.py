#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build the upstream GhidraMCP extension against an existing Ghidra/JDK."""
import argparse
from pathlib import Path
import shutil
import subprocess
import zipfile

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--source', type=Path, required=True, help='LaurieWired/GhidraMCP checkout')
p.add_argument('--ghidra', type=Path, required=True)
p.add_argument('--java-home', type=Path, required=True)
p.add_argument('--output', type=Path, required=True)
p.add_argument('--install-dir', type=Path, action='append', default=[], help='Optional Ghidra user Extensions directory')
a = p.parse_args()
extension = a.source / 'extension'
properties = dict(line.split('=', 1) for line in (a.ghidra / 'Ghidra/application.properties').read_text().splitlines() if '=' in line and not line.startswith('#'))
version = properties['application.version']
files = sorted((extension / 'src/main/java').rglob('*.java'))
jars = sorted(a.ghidra.rglob('*.jar'))
if not files or not jars:
    p.error('source Java files and Ghidra library jars are required')
a.output.mkdir(parents=True, exist_ok=True)
classes = a.output / 'classes'
if classes.exists():
    shutil.rmtree(classes)
classes.mkdir()
subprocess.run([str(a.java_home / 'bin/javac'), '-cp', __import__('os').pathsep.join(map(str, jars)), '-d', str(classes), *map(str, files)], check=True)
jar = a.output / 'GhidraMCP.jar'
subprocess.run([str(a.java_home / 'bin/jar'), '--create', '--file', str(jar), '-C', str(classes), '.'], check=True)
package = a.output / 'GhidraMCP'
(package / 'lib').mkdir(parents=True, exist_ok=True)
shutil.copy2(jar, package / 'lib/GhidraMCP.jar')
shutil.copy2(extension / 'Module.manifest', package / 'Module.manifest')
(package / 'extension.properties').write_text((extension / 'extension.properties').read_text().replace('@extname@', 'GhidraMCP').replace('@extversion@', version))
shutil.copy2(a.source / 'LICENSE', package / 'LICENSE')
archive = a.output / ('GhidraMCP-' + version + '.zip')
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for file in package.rglob('*'):
        if file.is_file():
            z.write(file, file.relative_to(a.output))
for directory in a.install_dir:
    destination = directory / 'GhidraMCP'
    if destination.exists():
        raise SystemExit('Retaining existing extension; choose another install directory: ' + str(destination))
    shutil.copytree(package, destination)
print('Built:', jar)
print('GUI extension:', archive)
