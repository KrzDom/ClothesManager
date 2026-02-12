import subprocess
import os
import json

file_path = os.path.dirname(os.path.realpath(__file__))
file_path = os.path.dirname(os.path.realpath(__file__))

def compile(barcodes):
    path = os.path.join(file_path, "typst")
    template = os.path.join(file_path, "templates/frontend/barcodes.typ")
    result = subprocess.run([path, "compile", template, "-", "--input", "barcodes=" + json.dumps(barcodes)], stdout=subprocess.PIPE)
    return result.stdout
