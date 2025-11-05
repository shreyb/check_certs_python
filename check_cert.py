#!/usr/bin/env python3

import argparse
import os
import pathlib
import subprocess
import sys


def main():
    # Parse args
    parser = argparse.ArgumentParser("Check certs")
    mug = parser.add_mutually_exclusive_group()
    mug.add_argument("--accountname", help="Account name to use")
    mug.add_argument("--filename", help="Filename to use")
    args = parser.parse_args()

    if (not args.accountname) and (not args.filename):
        raise Exception("Must specify either --accountname or --filename")

    # Find out path of cert
    c = os.getcwd()

    filename = ( pathlib.Path(c) / "certs" / f"{args.accountname}.cert"
            if args.accountname
            else pathlib.Path(args.filename)
            )

    if not filename.exists():
        raise Exception(f"Cert file {filename} doesn't exist")

    print("Filename:", filename)

    # Run command
    try:
        out = subprocess.run(["openssl",
            "x509",
            "-in", str(filename),
            "-noout",
            "-subject",
            "-dates",
            "-nameopt", "compat"
            ], capture_output=True, encoding='utf-8', check=True)
        print(out.stdout)
    except CalledProcessError as e:
        print(f"Error running command: {e}")


if __name__ == "__main__":
    main()
