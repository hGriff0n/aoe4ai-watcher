"""`fingerprint`: the hash of a component's code that `bump.py` records in the version lock. It scans
every local module, which takes too long for a running agent: trace headers read the lock instead.
"""
import functools
import hashlib
import importlib.util
import modulefinder
import re
import sys
import sysconfig
from pathlib import Path

# ponytail: third-party packages aren't fingerprinted, only stdlib/site-packages are skipped by path;
# add a uv.lock hash to the header if a dependency upgrade needs to show in traces.
_SKIPPED_ROOTS = [Path(p).resolve() for k, p in sysconfig.get_paths().items()
                  if k in ('stdlib', 'platstdlib', 'purelib', 'platlib')]


# A class's semver `VERSION` literal
_VERSION = re.compile(rb"""^([ \t]+VERSION\b[^=\n]*=[ \t]*)(["'])\d+\.\d+\.\d+\2""", re.MULTILINE)


def _skipped(path: str) -> bool:
    return any(Path(path).resolve().is_relative_to(root) for root in _SKIPPED_ROOTS)


class _LocalFinder(modulefinder.ModuleFinder):
    """Doesn't scan stdlib or site-packages modules: they aren't hashed, and scanning the stdlib's
    imports takes seconds."""

    def load_module(self, fqname, fp, pathname, file_info):
        if pathname and _skipped(pathname):
            module = self.add_module(fqname)
            module.__file__ = None
            return module
        return super().load_module(fqname, fp, pathname, file_info)


def source_file(module: str) -> str:
    """The file `module` is imported from."""
    loaded = sys.modules.get(module)
    return getattr(loaded, '__file__', None) or importlib.util.find_spec(module).origin


@functools.cache
def fingerprint(module: str) -> str:
    """sha256 of `module`'s source and of every module it imports, transitively, from outside the
    stdlib and site-packages: local helpers and a path-installed `aoe4ai` count. Line endings are
    normalized, so a CRLF checkout hashes the same. `VERSION` literals are left out: bumping one
    component mustn't change the fingerprint of another in its file, or of one that imports it."""
    finder = _LocalFinder()
    finder.run_script(source_file(module))
    files = {module if name == "__main__" else name: m.__file__
             for name, m in finder.modules.items() if m.__file__}
    digest = hashlib.sha256()
    for name in sorted(files):
        digest.update(name.encode() + b"\0")
        source = Path(files[name]).read_bytes().replace(b"\r\n", b"\n")
        digest.update(_VERSION.sub(rb"\1", source))
    return digest.hexdigest()
