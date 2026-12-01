#!/bin/bash
cd "$(dirname "$0")"
"/Applications/PsychoPy.app/Contents/MacOS/python" -m discrimination.main
read -p "Pressione Enter para fechar..."