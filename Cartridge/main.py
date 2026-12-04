from sys import argv
from dumpHeader import dumpHeader
from generateHeader import generateHeader
from buildROM import buildROM

def help(hdr, dump, gen, build):
    if (hdr and dump):
        print("Usage: cartridge hdr dump [OPTIONS] [GBA_FILES]...\n")
        print("\tDisplay cartridge header information\n")
        print("Options:")
        print("\t--help Show this message and exit.")
    elif (hdr and gen):
        print("Usage: cartridge hdr gen [OPTIONS]\n")
        print("\theader generation\n")
        print("Options:")
        print("\t-b, --binary FILE input binary file [required]")
        print("\t-o, --output FILE ouput filename [required]")
        print("\t-n, --name TEXT internal cartridge name (default: filename)")
        print("\t--help Show this message and exit")
    elif (hdr):
        print("Usage: cartridge hdr [OPTIONS] COMMAND [ARG]...\n")
        print("\tCartridge header interface\n")
        print("Options:")
        print("\t--help Show this message and exit.")
        print("Commands:")
        print("\tdump / display cartridge header information\n")
        print("\tgen  / header generation\n")
    elif (build):
        print("Usage: cartridge build [OPTIONS]")
        print("\tbuild abstraction")
        print("Options:")
        print("\t-b, --binary FILE input binary file [required]")
        print("\t-o, --output FILE ouput filename [required]")
        print("\t-n, --name TEXT internal cartridge name (default: filename)")
        print("\t-c, --clean remove all temporary file after build")
        print("\t--help Show this message and exit")
    else:
        print("Usage: cartridge [OPTIONS] COMMAND [ARGS]...\n")
        print("\tCartridge SDK CLI entry\n")
        print("Options:")
        print("\t--help Show this message and exit.\n")
        print("Commands:")
        print("\thdr Cartridge header interface")

def main():
    nbArg = len(argv)

    hdr = False

    dump = False
    filesToDump = []

    gen = False
    inputFile = ""
    outputFile = ""
    cartName = ""

    build = False
    clean = False

    skip = False

    if (nbArg >= 2):
        if (argv[1] == "hdr"):
            hdr = True
        if (argv[1] == "build"):
            build = True

    for i in range(2, nbArg):
        if (skip):
            skip = False
            continue;
        if (argv[i] == "-h" or argv[i] == "--help"):
            help(hdr, dump, gen)
            return
        elif (hdr and argv[i] == "dump"):
            dump = True
        elif (hdr and argv[i] == "gen"):
            gen = True
        elif (build and (argv[i] == "-c" or argv[i] == "--clean")):
            clean = True
        elif ((gen or build) and (argv[i] == "-b" or argv[i] == "--binary") and nbArg > i + 1):
            inputFile = argv[i + 1]
            skip = True
        elif ((gen or build) and (argv[i] == "-o" or argv[i] == "--output") and nbArg > i + 1):
            outputFile = argv[i + 1]
            skip = True
        elif ((gen or build) and (argv[i] == "-n" or argv[i] == "--name") and nbArg > i + 1):
            cartName = argv[i + 1]
            skip = True
        elif (hdr and dump):
            filesToDump.append(argv[i])
        else:
            help(hdr, dump, gen)
            return

    if (dump and len(filesToDump) == 0):
        print("No ROM to dump")
        return

    if ((gen or build) and inputFile == ""):
        print("No binary file to use for generation")
        return
    if ((gen or build) and outputFile == ""):
        print("No output file to use for generation")
        return

    if (dump):
        for i in range(len(filesToDump)):
            dumpHeader(filesToDump[i])
    elif (gen):
        generateHeader(inputFile, outputFile, cartName)
    elif (build):
        buildROM(inputFile, outputFile, cartName, clean)
    else:
        help(hdr, dump, gen)

if __name__ == '__main__':
    main()
