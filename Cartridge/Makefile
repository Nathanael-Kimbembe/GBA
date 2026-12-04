##
## EPITECH PROJECT, 2024
## Plazza
## File description:
## Makefile
##

SRC		=

OBJ     =   $(SRC:.S=.elf)

BIN_NAME    =

%.elf : %.S
	arm-none-eabi-gcc -mcpu=arm7tdmi -mlittle-endian -nostdlib -T gba.ld -o $@ $<

$(BIN_NAME) :   $(OBJ)
	arm-none-eabi-objcopy -O binary $(OBJ) $(BIN_NAME)

all :       $(BIN_NAME)

clean :
	rm -f *~
	rm -f #*#
	rm -f vgcore.*
	rm -f $(OBJ)

fclean :    clean
	rm -f $(BIN_NAME)

re :        fclean all

.PHONY :    all clean fclean re