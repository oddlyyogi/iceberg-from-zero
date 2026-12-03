from pyiceberg.catalog import load_catalog


def catalog():
    return load_catalog("lake")
