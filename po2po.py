#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 2015,16 - Walter Bender <walter@sugarlabs.org>
# This is for the .po file.
# How to use: script.py file-old.po file-new.po

# This script will mine an old po file for any untranslated strings in a new po file.

import os
import re
import sys
import codecs


def mine_from_po_to_po(oldfilename, newfilename, ignore_case):
    oldfd = codecs.open(oldfilename, "r", "UTF-8")
    newfd = codecs.open(newfilename, "r", "UTF-8")
    output = codecs.open('tmp.po', "w", "UTF-8")

    olddict = {}
    for line in oldfd:
        line = line.rstrip('\r\n')
        if line[0:5] == 'msgid':
            key = line[7:-1]
        if line[0:6] == 'msgstr':
            value = line[8:-1]
            if value == '':
                continue;
            if ignore_case:
                olddict[key.lower()] = value;
            else:
                olddict[key] = value;

    lines = newfd.readlines()
    for i, line in enumerate(lines):
        if line[0:5] == 'msgid':
            key = line.rstrip('\r\n')[7:-1]
        elif line.rstrip('\r\n') == 'msgstr ""':
            continued = i + 1 < len(lines) and lines[i + 1].startswith('"')
            translation = olddict.get(key.lower() if ignore_case else key)
            if not continued and translation:
                print(f'found a match for {key}')
                line = line.replace('""', f'"{translation}"', 1)
        output.write(line)

    output.close()


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("po2po source target [ignorecase]")
    elif len(sys.argv) == 4:
        ini = mine_from_po_to_po(sys.argv[1], sys.argv[2], True)
        print("Finished")
    else:
        ini = mine_from_po_to_po(sys.argv[1], sys.argv[2], False)
        print("Finished")
