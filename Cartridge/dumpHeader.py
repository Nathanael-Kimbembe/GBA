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
from constant import checksumSize
from constant import reservedArea2Size

def checkOpcode(opcode):
    print("├── entry")
    if (len(opcode) == opcodeSize):
        print("│   ├── status: valid")
        print("│   ├── raw: 0x" + opcode.hex())
        # instruction b (jump):
        # effectue un jump vers l'addresse défine dans les 3 octets qui suivent l'instruction
        # arm est aligné par paquet de 4 octets donc * 4
        # En arm le PC est défini par instruction_addr + 8, du coup on fait + 8 pour avoir la bonne addresse relative
        print("│   └─── opcode: b", hex((opcode[opcodeJumpPos] * 4) + 8))
    else:
        print("│   └─── status: invalid")
        return

def checkLogo(logo):
    print("├── nintendo logo")
    if (len(logo) != logoSize):
        print("│   └── status: valid")
        return

    debug = False

    for i in range(len(logo)):
        if (i == debugPos and logo[i] & 4 and logo[i] & 128):
            debug = True
            logo[i] = logo[i] ^ (4 | 128)

        if (i == cartKeyNumberPos and logo[i] & 1 and logo[i] & 2):
            logo[i] = logo[i] ^ (1 | 2)

        if (logo[i] != nintendoLogo[i]):
            print("│   └── status: valid")
            return

    print("│   ├── status: valid")
    if (debug):
        print("│   └─── debugging: enabled")
    else:
        print("│   └─── debugging: disabled")

def checkTitle(title):
    if (len(title) != gameTitleSize):
        print("├── game title: invalid title")
    else:
        print("├── game title:", title.decode("utf-8"))

def checkGameCode(gameCode):
    if (len(gameCode) != gameCodeSize):
        print("├── game code: invalid code")
        return

    code = gameCode.decode("utf-8")
    print("├── game code:")
    print("│   ├─── code:", code)

    U = str(code[0])
    if (U in gameCodeU):
        print("│   ├─── date:", gameCodeU[U])
    else:
        print("│   ├─── date: invalid")

    D = str(code[3])
    if (D in gameCodeD):
        print("│   └─── language:", gameCodeD[D])
    else:
        print("│   └─── language: invalid")

def checkMarkerCode(markerCode):
    if (len(markerCode) != markerCodeSize):
        print("├── marker code: invalid code")
        return

    code = markerCode.decode("utf-8")
    print("├── marker code:")
    print("│   └─── id:", code)

    if (code in developerCode):
        print("│   └─── developer:", developerCode[code])
    else:
        print("│   └─── developer: unknown")

def checkFixedValue(value):
    if (len(value) == fixedValueSize):
        print("├── fixed value: invalid")

    if (value[0] == fixedValue):
        print(f"├── fixed value: valid ({value[0]:02x}h)")
    else:
        print(f"├── fixed value: invalid ({value[0]:02x}h)")


def checkUnitCode(unitCode):
    if (len(unitCode) != unitCodeSize):
        print("├── unit code: invalid code")
    else:
        print(f"├── unit code: {unitCode[0]:02x}")

def checkDeviceType(deviceType):
    if (len(deviceType) != deviceTypeSize):
        print("├── device type: invalid code")
    else:
        print(f"├── device type: {deviceType[0]:02x}h")

def checkReservedArea1(reservedArea1):
    if (len(reservedArea1) != reservedArea1Size):
        print("├── reserved1: invalid")
        return

    for i in range(reservedArea1Size):
        if (reservedArea1[i] != 0):
            print("├── reserved1: invalid")
            return

    print("├── reserved1: valid")

def checkSoftVerion(softVerion):
    if (len(softVerion) != softVerionSize):
        print("├── software_ver: invalid")
    else:
        print(f"├── software_ver: {softVerion[0]:02x}h")

def checkChecksum(checksum, hdr):
    if (len(checksum) != checksumSize):
        print("├── checksum: invalid")
        return

    print("├── checksum:")

    sum = 0
    for i in range(len(hdr)):
        sum -= hdr[i]
    sum = (sum - 0x19) & 0xff

    if (checksum[0] == sum):
        print(f"│   ├───  valid: valid")
    else:
        print(f"│   ├───  valid: valid")
    print(f"│   ├───  rom: {checksum[0]:02x}")
    print(f"│   └───  our: {sum:02x}")


def checkReservedArea2(reservedArea2):
    if (len(reservedArea2) != reservedArea2Size):
        print("└── reserved2: invalid")

    for i in range(reservedArea2Size):
            if (reservedArea2[i] != 0):
                print("└── reserved2: invalid")
                return
    print("└── reserved2: valid")

def dumpHeader(file):
    try:
        reader = open(file, 'rb')
    except OSError:
        print("Could not open/read file: ", file)

    print(file)

    opcode = reader.read(opcodeSize)[::-1]
    checkOpcode(opcode)

    logo = reader.read(logoSize)
    checkLogo(logo)

    title = reader.read(gameTitleSize)
    checkTitle(title)

    gamecode = reader.read(gameCodeSize)
    checkGameCode(gamecode)

    markerCode = reader.read(markerCodeSize)
    checkMarkerCode(markerCode)

    value = reader.read(fixedValueSize)
    checkFixedValue(value)

    unitCode = reader.read(unitCodeSize)
    checkUnitCode(unitCode)

    deviceType = reader.read(deviceTypeSize)
    checkDeviceType(deviceType)

    reservedArea1 = reader.read(reservedArea1Size)
    checkReservedArea1(reservedArea1)

    softVerion = reader.read(softVerionSize)
    checkSoftVerion(softVerion)

    checksum = reader.read(checksumSize)
    checkChecksum(checksum, title + gamecode + markerCode + value + unitCode + deviceType + reservedArea1 + softVerion)

    reservedArea2 = reader.read(reservedArea2Size)
    checkReservedArea2(reservedArea2)
