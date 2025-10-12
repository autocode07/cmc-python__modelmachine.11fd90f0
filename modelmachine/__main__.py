# -*- coding: utf-8 -*-

"""Modelmachine - model machine emulator."""

from modelmachine.ide import get_program, get_cpu, debug
import pytest, os, sys

VERSION = "0.0.6" # Don't forget fix in setup.py

USAGE = '''Usage: modelmachine command [file]
Available commands:
    test             : run internal tests
    run <filename>   : execute filename
    debug <filename> : debug filename
    version          : print version and exit
    help             : print this help and exit'''


def main(argv, stdin, stdout):
    """Execute, when user call modelmachine."""
    """TODO: Implement this function"""
    if len(argv) < 2:
        stdout.write(USAGE + '\n')
        return
    
    command = argv[1]
    
    if command == 'help':
        stdout.write(USAGE + '\n')
    elif command == 'version':
        stdout.write(f"modelmachine version {VERSION}\n")
    elif command == 'test':
        pytest.main([])
    elif command == 'run':
        if len(argv) < 3:
            stdout.write("Error: run command requires a filename\n")
            stdout.write(USAGE + '\n')
            return
        filename = argv[2]
        try:
            program = get_program(filename)
            cpu = get_cpu()
            cpu.run(program)
        except Exception as e:
            stdout.write(f"Error: {e}\n")
    elif command == 'debug':
        if len(argv) < 3:
            stdout.write("Error: debug command requires a filename\n")
            stdout.write(USAGE + '\n')
            return
        filename = argv[2]
        try:
            debug(filename)
        except Exception as e:
            stdout.write(f"Error: {e}\n")
    else:
        stdout.write(f"Error: unknown command '{command}'\n")
        stdout.write(USAGE + '\n')

def exec_main():
    """Hook for testability."""
    main(sys.argv, sys.stdin, sys.stdout)
