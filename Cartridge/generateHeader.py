from constant import opcodeSize, opcodeJumpPos
from constant import logoSize, debugPos, cartKeyNumberPos, nintendoLogo
from constant import gameTitleSize
from constant import gameCodeSize, gameCodeU, gameCodeD
from constant import markerCodeSize, developerCode
from constant import fixedValueSize, fixedValue
from constant import unitCodeSize
from constant import deviceTypeSize
from constant import reservedArea1Size
from constant import softVerionSize
from constant import checksumSize, computeChecksum
from constant import reservedArea2Size
from constant import headerEnd
import os

def genOpcode():
    return bytes([int((headerEnd - 8) / 4), 0x00, 0x00, 0xea])


def genLogo(debug : bool) -> bytes:
    logo = nintendoLogo
    
    if (debug):
        logo[debugPos] = logo[debugPos] | (4 | 128)

    return logo

def genTitle(title : str) -> bytes:
    titleSize = len(title)
    if (titleSize > gameTitleSize):
        print("Game title too long")
        return []

    byteTitle = title.encode("utf-8")

    if (titleSize < gameTitleSize):
        byteTitle += bytes(gameTitleSize - titleSize)

    return byteTitle

def genGameCode(date : str, sTitle : str, language : str) -> bytes:
    if (len(date) > 1):
        print("Date to long")
        return
    if (len(sTitle) != 2):
        print("The short title should be 2 character")
        return
    if (len(language) > 1):
        print("Language to long")
        return

    code = bytes(0)
    code += date.encode("utf-8")
    code += sTitle.encode("utf-8")
    code += language.encode("utf-8")
    return code

def genMarkerCode(code : str):
    return bytes(code.encode("utf-8"))

def genFixedValue():
    return bytes([fixedValue])

def genUnitCode(code : int):
    return bytes([code])

def genDeviceType(debug : bool):
    if (debug):
        return bytes([128])
    return bytes([0])

def genReservedArea1():
    return bytes(reservedArea1Size)

def genSoftVerion(softVerion : int):
    return bytes([softVerion])

def genChecksum(hdr):
    return bytes([computeChecksum(hdr)])

def genReservedArea2():
    return bytes(reservedArea2Size)

def generateHeader(inputFile : str, outputFile : str, name : str):
    try:
        reader = open(inputFile, 'rb')
    except OSError:
        print("Could not open/read input file: ", inputFile)
        return

    if (name == ""):
        name = os.path.basename(outputFile)
        name = name.split(".")[0][:12]

    if (not outputFile.find(".gba")):
        outputFile += ".gba"

    try:
        writer = open(outputFile, 'xb')
    except OSError:
        try:
            writer = open(outputFile, 'wb')
        except:
            print("Could not open output file: ", outputFile)
            return

    inp = reader.read()

    debug = False

    fixedPart = genOpcode() + genLogo(debug)

    dynamicPart = genTitle(name)
    dynamicPart += genGameCode("A", name[:2].upper(), "F")
    dynamicPart += genMarkerCode("01")
    dynamicPart += genFixedValue()
    dynamicPart += genUnitCode(0)
    dynamicPart += genDeviceType(debug)
    dynamicPart += genReservedArea1()
    dynamicPart += genSoftVerion(0)
    dynamicPart += genChecksum(dynamicPart)
    dynamicPart += genReservedArea2()

    bin = fixedPart + dynamicPart + inp

    writer.write(bin)
