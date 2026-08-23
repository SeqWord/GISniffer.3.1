#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import argparse


# -----------------------------------------------------------------------------
# Add ./lib to sys.path using an absolute path relative to this script
# -----------------------------------------------------------------------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LIB_DIR = os.path.join(SCRIPT_DIR, "lib")

if not os.path.isdir(LIB_DIR):
    sys.exit(f"ERROR: Library folder does not exist: {LIB_DIR}")

sys.path.insert(0, LIB_DIR)

import cli


__version__ = "3.1"
__date_of_creation__ = "August 23, 2026"
__author__ = "Oleg N. Reva"
__contact__ = "oleg.reva@up.ac.za"


# -----------------------------------------------------------------------------
# Help
# -----------------------------------------------------------------------------

def show_help():
    help_file = os.path.join(LIB_DIR, "help")

    if not os.path.isfile(help_file):
        sys.exit(f"ERROR: Help file does not exist: {help_file}")

    with open(help_file, "r", encoding="utf-8") as f:
        print(f.read())


# -----------------------------------------------------------------------------
# Command-line arguments
# -----------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        add_help=False,
        description="SeqWord GI Sniffer"
    )

    parser.add_argument(
        "-h", "-H", "--help",
        action="store_true",
        dest="show_help",
        help="Show help and exit"
    )

    parser.add_argument(
        "-V", "--version",
        action="store_true",
        dest="show_version",
        help="Show program version and exit"
    )

    parser.add_argument(
        "-M", "--menu",
        action="store_true",
        dest="show_menu",
        help="Show menu of program parameters"
    )

    parser.add_argument(
        "-p",
        default="",
        help="Project folder inside the input folder"
    )

    parser.add_argument(
        "-i",
        default="input",
        help="Input folder (default: input)"
    )

    parser.add_argument(
        "-o",
        default="output",
        help="Output folder (default: output)"
    )

    parser.add_argument(
        "-n",
        choices=["yes", "no"],
        default="no",
        help="Use BLASTN to search for tRNA at GI borders (default: no)"
    )

    parser.add_argument(
        "-l",
        type=int,
        default=8000,
        help="Sliding window length (default: 8000)"
    )

    parser.add_argument(
        "-b",
        type=int,
        default=2000,
        help="Sliding window big step (default: 2000)"
    )

    parser.add_argument(
        "-m",
        type=int,
        default=500,
        help="Sliding window medium step (default: 500)"
    )

    parser.add_argument(
        "-s",
        type=int,
        default=100,
        help="Sliding window small step (default: 100)"
    )

    parser.add_argument(
        "-e",
        choices=[
            "No",
            "Contrasting",
            "Iteration",
            "Contrasting/Iteration"
        ],
        default="Contrasting/Iteration",
        help="Refinement mode (default: Contrasting/Iteration)"
    )

    parser.add_argument(
        "-f",
        choices=["no", "fasta", "gbk", "gbk+fasta"],
        default="no",
        help="Save GI sequences (default: no)"
    )

    parser.add_argument(
        "-v",
        choices=["yes", "no"],
        default="yes",
        help="Save SVG file (default: yes)"
    )

    return parser.parse_args()


# -----------------------------------------------------------------------------
# Interactive mode
# -----------------------------------------------------------------------------

def interactive_mode():
    while True:
        print(f"SeqWord GI Sniffer.{__version__} {__date_of_creation__}")
        print()
        print(
            "Copy genome sequence in GenBank or FASTA format to the folder "
            "'./input' and press Y+Enter"
        )
        print(
            "To show the menu of program run parameters or specify an "
            "./input/project folder with input files, press M+Enter"
        )
        print("To exit, press Q+Enter")
        print()

        response = input("Y | M | Q: ").strip().upper()

        if response == "Q":
            return

        elif response == "M":
            cli.Interface(show_menu=True)

        elif response == "Y":
            cli.Interface()


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------

def main():
    # No command-line arguments -> interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
        return

    args = parse_args()

    if args.show_help:
        show_help()
        return

    if args.show_version:
        print(
            f"SeqWord GI Sniffer.{__version__}\n"
            f"Date of creation: {__date_of_creation__}\n"
            f"Author: {__author__}\n"
            f"Contact: {__contact__}"
        )
        return

    if args.show_menu:
        cli.Interface(show_menu=True)
        return

    options = {
        "-p": args.p,
        "-i": args.i,
        "-o": args.o,
        "-n": args.n,
        "-l": str(args.l),
        "-b": str(args.b),
        "-m": str(args.m),
        "-s": str(args.s),
        "-e": args.e,
        "-f": args.f,
        "-v": args.v
    }

    cli.Interface(options)


if __name__ == "__main__":
    main()
    
