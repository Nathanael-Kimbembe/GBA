from generateHeader import generateHeader
import subprocess
from os import environ, chdir, devnull
import pathlib

projectRoot = str(pathlib.Path(__file__).parent.resolve())
tempFilePath = projectRoot + "/temp.bin"

def buildROM(inputFile : str, outputFile : str, name : str, clean : bool):
    absoluteInputFile = str(pathlib.Path(inputFile).resolve())

    env = environ.copy()
    env["SRC"] = absoluteInputFile
    env["BIN_NAME"] = tempFilePath

    trash = open(devnull, 'w')
    proc = subprocess.call(args=["make",  "-e", "-C", projectRoot], env=env, stdout=trash, stderr=trash)

    if (proc == 0):
        generateHeader(tempFilePath, outputFile, name)
    else:
        print("Something bad happend")

    if (clean):
        subprocess.call(args=["make",  "-e", "-C", projectRoot, "fclean"], env=env, stdout=trash, stderr=trash)

    trash.close()
