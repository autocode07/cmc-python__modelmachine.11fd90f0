# -*- coding: utf-8 -*-

"""Modelmachine - model machine emulator."""

from modelmachine.ide import get_program, get_cpu, debug
import pytest, os, sys, argparse

VERSION = "0.1.0" # Don't forget fix in setup.py

def run_program(args):
    cpu = get_program(args.filename, args.protect_memory)
    if args.debug:
        debug(cpu)
    else:
        cpu.run_file(args.filename)

def run_tests(args):
    path = os.path.abspath(os.path.dirname(__file__))
    pytest.main([path])

def main(argv, stdout):
    """Execute, when user call modelmachine."""
    parser = argparse.ArgumentParser(description='Run modelmachine.', add_help=False)

    group = parser.add_mutually_exclusive_group()

    group.add_argument('-h', '--help', action='store_true', default=False,
                       help='show this help message and exit')
    group.add_argument('-v', '--version', action='store_true', default=False,
                       help='print version and exit')

    parser.add_argument('-m', '--protect_memory', action='store_true', default=False,
                        help='raise an error, if program tries read dirty memory')

    subparsers = parser.add_subparsers(title='commands')

    parser_run = subparsers.add_parser('run', help='run program')
    parser_run.add_argument('filename', help='filename to run')
    parser_run.set_defaults(func=run_program)

    parser_debug = subparsers.add_parser('debug', help='debug program')
    parser_debug.add_argument('filename', help='filename to debug')
    parser_debug.set_defaults(func=run_program, debug=True)

    parser_test = subparsers.add_parser('test', help='run internal tests')
    parser_test.set_defaults(func=run_tests)

    args = parser.parse_args(argv[1:])

    if args.version:
        print("ModelMachine", VERSION, file=stdout)
    elif args.help:
        parser.print_help(stdout)
    else:
        args.func(args)

def exec_main():
    """Hook for testability."""
    main(sys.argv, sys.stdout)