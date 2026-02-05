# We test for this already in tpx3HitParser.py and print warnings for which version is loaded
try:
    try:
        from target.release.libclfind import clfind
    except ModuleNotFoundError:
        from target.debug.libclfind import clfind
except ImportError:
    from .clfind_np import clfind