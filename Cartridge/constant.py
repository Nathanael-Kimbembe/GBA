# header region start index
opcodeStart = 0x0
logoStart = 0x4
gameTitleStart = 0xa0
gameCodeStart = 0xac
markerCodeStart = 0xb0
fixedValueStart = 0xb2
unitCodeStart = 0xb3
deviceTypeStart = 0xb4
reservedArea1Start = 0xb5
softVerionStart = 0xbc
checksumStart = 0xbd
reservedArea2Start = 0xbe
headerEnd = 0xc0

# header region size
opcodeSize = logoStart - opcodeStart
logoSize = gameTitleStart - logoStart
gameTitleSize = gameCodeStart - gameTitleStart
gameCodeSize = markerCodeStart - gameCodeStart
markerCodeSize = fixedValueStart - markerCodeStart
fixedValueSize = unitCodeStart - fixedValueStart
unitCodeSize = deviceTypeStart - unitCodeStart
deviceTypeSize = reservedArea1Start - deviceTypeStart
reservedArea1Size = softVerionStart - reservedArea1Start
softVerionSize = checksumStart - softVerionStart
checksumSize = reservedArea2Start - checksumStart
reservedArea2Size = headerEnd - reservedArea2Start

# opcode important address
opcodeJumpPos = 0x3 - opcodeStart

# logo important address
debugPos = 0x9c - logoStart
cartKeyNumberPos = 0x9e - logoStart

# compressed nintendo logo
nintendoLogo = bytes([36, 255, 174, 81, 105, 154, 162, 33, 61, 132, 130, 10, 132, 228, 9, 173, 17, 36, 139, 152, 192, 129, 127, 33, 163, 82, 190, 25, 147, 9, 206, 32, 16, 70, 74, 74, 248, 39, 49, 236, 88, 199, 232, 51, 130, 227, 206, 191, 133, 244, 223, 148, 206, 75, 9, 193, 148, 86, 138, 192, 19, 114, 167, 252, 159, 132, 77, 115, 163, 202, 154, 97, 88, 151, 163, 39, 252, 3, 152, 118, 35, 29, 199, 97, 3, 4, 174, 86, 191, 56, 132, 0, 64, 167, 14, 253, 255, 82, 254, 3, 111, 149, 48, 241, 151, 251, 192, 133, 96, 214, 128, 37, 169, 99, 190, 3, 1, 78, 56, 226, 249, 162, 52, 255, 187, 62, 3, 68, 120, 0, 144, 203, 136, 17, 58, 148, 101, 192, 124, 99, 135, 240, 60, 175, 214, 37, 228, 139, 56, 10, 172, 114, 33, 212, 248, 7])

# game code meaning
gameCodeU = {
    "A": "2001..2003 (old)",
    "B": "2003.. (new)",
    "C": "?.. (newer)",
    "F": "emulated NES games",
    "K": "acceleration sensor games",
    "P": "e-Reader",
    "R": "Warioware Twisted",
    "U": "Boktai",
    "V": "Drill Dozer",
}
gameCodeD = {
    "J": "Japan",
    "E": "USA/English",
    "P": "Europe/Elswhere",
    "D": "German",
    "F": "French",
    "I": "Italian",
    "S": "Spanish"
}

# developper code meaning
developerCode = {
    "01": "Nintendo"
}

# Fixed byte value
fixedValue = 0x96

def computeChecksum(hdr):
    sum = 0

    for i in range(len(hdr)):
        sum -= hdr[i]
    sum = (sum - 0x19) & 0xff

    return sum
