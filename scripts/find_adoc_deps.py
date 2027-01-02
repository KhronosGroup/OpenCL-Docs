#!/usr/bin/env python3

# Copyright 2026-2027 The Khronos Group Inc.
# SPDX-License-Identifier: Apache-2.0

# find_adoc_deps.py - find direct dependencies of an asciidoc file
# Usage: find_adoc_deps.py file [-a var=path ]
# Prints a space-separated list of file dependencies determined from the
#   include:: constructs in 'file'.
# Each -a option specifies an asciidoc attribute 'var' and sets
#   it to a filesystem 'path'.
# The script makes the corresponding substitutions in include::
#   directives, returning those paths.

import argparse
import re
import sys

parser = argparse.ArgumentParser()

parser.add_argument('file', metavar='filename', nargs='*',
                    help='a filename to extract dependencies from')
parser.add_argument('-a', action='append',
                    default=[],
                    help='Specify an attribute assignment (var=value) to replace in dependencies')

results = parser.parse_args()

if results.file is None:
    raise RuntimeError('No file specified')
if len(results.file) > 1:
    raise RuntimeError('More than one file specified')

remap = {}
for option in results.a:
    (var, path) = option.split('=')
    remap[var] = path

includePat = re.compile(r'include::{([^}]+)}/([^[]+)')

with open(results.file[0], 'r', encoding='utf-8') as fp:
    for line in fp.readlines():
        match = includePat.match(line)
        if match is not None:
            var = match.group(1)
            if var in remap:
                relpath = match.group(2)
                print(f'{remap[var]}/{match.group(2)}')
