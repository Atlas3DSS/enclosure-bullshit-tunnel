"""Module entrypoint for ``python -m bullshit_tunnel``."""

from .falsifier import main

if __name__ == "__main__":
    raise SystemExit(main())
