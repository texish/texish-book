#!/usr/bin/env python3
"""coast.py: cut a piece out of Natural Earth's land and write it as the \\basemap of texish's map package.

    curl -LO https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_land.geojson
    curl -LO https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_minor_islands.geojson
    python3 coast.py WEST SOUTH EAST NORTH WIDTH ne_10m_land.geojson ne_10m_minor_islands.geojson > cape.texish

The window is in degrees and the width of the map in points. Natural Earth is in the public domain. The places are
projected as the package projects them, so that what a document adds by longitude and latitude falls on the same map.
Needs nothing but Python.
"""
import json
import sys
from math import log, pi, radians, tan

west, south, east, north, width = map(float, sys.argv[1:6])


def up(lat):
    return log(tan(pi / 4 + radians(lat) / 2))


scale = width / radians(east - west)
height = (up(north) - up(south)) * scale


def place(lon, lat):
    return radians(lon - west) * scale, (up(lat) - up(south)) * scale


def clip(ring):
    """The part of a ring in the window, by the method of Sutherland and Hodgman."""
    for axis, limit, sign in ((0, west, 1), (0, east, -1), (1, south, 1), (1, north, -1)):
        kept = []
        for a, b in zip(ring, ring[1:] + ring[:1]):
            ina, inb = sign * (a[axis] - limit) >= 0, sign * (b[axis] - limit) >= 0
            if ina:
                kept.append(a)
            if ina != inb:
                t = (limit - a[axis]) / (b[axis] - a[axis])
                kept.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        ring = kept
        if not ring:
            break
    return ring


paths = []
for name in sys.argv[6:]:
    for feature in json.load(open(name))["features"]:
        shape = feature["geometry"]
        polygons = [shape["coordinates"]] if shape["type"] == "Polygon" else shape["coordinates"]
        for polygon in polygons:
            for ring in polygon:
                ring = clip([(x, y) for x, y, *_ in ring[:-1]])
                if len(ring) > 2:
                    points = ["%.2f %.2f" % place(*point) for point in ring]
                    paths.append("\\moveto{%s}%s\\close" % (points[0], "".join("\\lineto{%s}" % p for p in points[1:])))

print("// The coast in the window, from Natural Earth (public domain), written by coast.py.")
print("\\set mapMaxW {%g}" % width)
print("\\set mapMaxH {%.2f}" % (height + 1))
print("\\mapbounds{%g}{%g}{%g}{%g}" % (west, south, east, north))
print("\\def basemap {")
print("  \\fill{\\maplandfill} \\stroke{\\mapcoastcolor} \\linewidth{0.5pt}")
for path in paths:
    print("  \\path{" + path + "}")
print("}")
