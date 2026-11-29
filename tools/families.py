#!/usr/bin/env python3
"""Generate series pages from the family and params in problem records."""

import argparse
from collections import defaultdict
from dataclasses import dataclass

from problem_records import ROOT, holder_text, markdown_row, natural, records


@dataclass(frozen=True)
class Family:
    title: str
    statement: str
    source: str
    credit: str
    data: str = "The source tables hold the original data. We link to certificates without redistribution permission."


FAMILIES = {
    "equal-circles-square": Family(
        "Equal circles in a square",
        "For each N, pack N congruent circles inside a square of side length 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/csq/)",
        "Eckard Specht maintains the table.",
    ),
    "equal-circles-circle": Family(
        "Equal circles in a disk",
        "For each N, pack N congruent circles inside a disk of radius 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/cci/)",
        "Eckard Specht maintains the table.",
    ),
    "hard-spheres-cube": Family(
        "Equal spheres in a cube",
        "For each N, pack N congruent spheres inside a cube of side length 1, "
        "with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/scu/)",
        "Eckard Specht maintains the table.",
    ),
    "hard-balls-4d": Family(
        "Equal balls in a four-dimensional ball",
        "For each N, pack N congruent four-dimensional balls inside the unit "
        "four-dimensional ball, with disjoint interiors. Maximize their common radius.",
        "[Packomania](https://www.packomania.com/hsp4/)",
        "Eckard Specht maintains the table.",
    ),
    "tammes": Family(
        "Tammes problem",
        "Place N points on the unit sphere in three-dimensional Euclidean space. "
        "Maximize the smallest angle between any pair, equivalently minimizing the largest pairwise cosine.",
        "[Cohn's spherical codes](https://spherical-codes.org/) · "
        "[Kottwitz](https://doi.org/10.1107/S0108767390011370)",
        "Henry Cohn maintains the table. The problem pages credit the original constructions.",
    ),
    "spherical-code": Family(
        "Spherical codes",
        "For each D and N, place N points on the unit sphere in D-dimensional "
        "Euclidean space. Maximize their smallest mutual angle. Equivalently, "
        "minimize the largest cosine between distinct points.",
        "[Cohn's spherical codes](https://spherical-codes.org/) · "
        "[Sloane's archive](https://neilsloane.com/packings/)",
        "Henry Cohn maintains the current table. N. J. A. Sloane compiled the historical tables.",
    ),
    "thomson": Family(
        "Thomson problem",
        "Place N unit charges on the unit sphere in three-dimensional space. "
        "Minimize the sum of reciprocal straight-line distances over unordered pairs.",
        "[Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/) · "
        "[Wayne Deeter's table](https://deetour.net/oppp/thomson/)",
        "David J. Wales and collaborators curate the Cambridge table. Wayne Deeter maintains a separate table.",
        "Problem pages identify the published source of each bound and link to available certificates.",
    ),
    "lennard-jones": Family(
        "Lennard-Jones clusters",
        "For each N, minimize the total 12–6 Lennard-Jones energy of a free cluster of N identical atoms. "
        "Include every unordered pair, with distances in units of sigma and energies in pair-well-depth units.",
        "[Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html)",
        "David J. Wales, Jonathan P. K. Doye and collaborators curate the source table.",
    ),
    "morse": Family(
        "Morse clusters",
        "For each N and range parameter ρ₀, minimize the total Morse energy of a free cluster. "
        "Include all unordered pairs, with distances measured in equilibrium pair separations "
        "and energies in pair-well-depth units.",
        "[Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Morse/tables.html)",
        "Jonathan P. K. Doye and David J. Wales compiled the source table.",
    ),
    "gset-maxcut": Family(
        "Gset Max-Cut",
        "Split the vertices of each benchmark graph into two sides. Maximize the sum of "
        "the edge weights crossing the cut, counting each undirected edge once.",
        "[SuiteSparse Gset](https://sparse.tamu.edu/Gset) · "
        "[Stanford Gset](https://web.stanford.edu/~yyye/yyye/Gset/)",
        "Christoph Helmberg and Franz Rendl generated the graphs using Giovanni Rinaldi's rudy.",
        "The problem pages link to the licensed matrices, published bounds and available assignments.",
    ),
    "ising-spin-glass": Family(
        "3D Ising spin-glass ground-state search",
        "For each fixed interaction graph, choose spins ±1 to minimize the total zero-field "
        "Hamiltonian, the sum of J_ij s_i s_j over unordered pairs.",
        "[Zhang and Kamenev's benchmark](https://doi.org/10.5281/zenodo.16547191) "
        "([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))",
        "Hao Zhang and Alex Kamenev published the couplings and best-found spin assignments.",
        "The problem pages link to the fixed couplings, assignments and attribution.",
    ),
    'oeis-a096221': Family(
        'Prime-complete rulers',
        "Minimize the number of adjacent gaps in a ruler that uses each of the first N primes once as a gap, with any number of unit gaps. Its marks must realize every integer distance from 1 through the ruler's total length.",
        '[The On-Line Encyclopedia of Integer Sequences, A096221](https://oeis.org/A096221). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Ray G. Opao contributed A096221. Dmitry Kamenetsky published the upper bounds and rulers.',
    ),
    'oeis-a227133': Family(
        'Grid subsets avoiding axis-parallel squares',
        'Maximize the number of points in an N by N grid such that no four form an axis-parallel square.',
        '[The On-Line Encyclopedia of Integer Sequences, A227133](https://oeis.org/A227133). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Heinrich Ludwig contributed A227133. Peter Karpov published the staged configurations.',
    ),
    'oeis-a250000': Family(
        'Peaceable armies of queens',
        'Place equal numbers of white and black queens on an N by N chessboard. No queen may attack a queen of the other colour along a row, column or diagonal. Maximize the size of each army.',
        '[The On-Line Encyclopedia of Integer Sequences, A250000](https://oeis.org/A250000). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Stephen Ainley posed the problem and constructed most of the published incumbents. Dmitry Kamenetsky published the grids and the record for N = 27. Don Knuth, N. J. A. Sloane and the OEIS contributors compiled A250000.',
    ),
    'oeis-a276523': Family(
        'Mondrian art puzzle',
        'Tile an N by N square with at least two axis-aligned rectangles of positive integer side lengths, with no two congruent up to rotation. Minimize the difference between the largest and smallest rectangle areas.',
        '[The On-Line Encyclopedia of Integer Sequences, A276523](https://oeis.org/A276523). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Ed Pegg Jr. contributed A276523, with bounds from Roderick MacPhee and others. Mia Muessig supplied the staged tilings.',
    ),
    'oeis-a278299': Family(
        'Polyominoes with every colour contact',
        'Minimize the number of unit tiles in an edge-connected polyomino coloured with N colours so that every unordered pair of distinct colours shares a tile edge somewhere.',
        '[The On-Line Encyclopedia of Integer Sequences, A278299](https://oeis.org/A278299). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Alec Jones and Peter Kagey contributed A278299. Nels Buhrley published bounds, and Dmitry Kamenetsky published the staged witnesses.',
    ),
    'oeis-a279402': Family(
        'Toroidal queen domination',
        'Minimize the number of queens needed to occupy or attack every cell of an N by N toroidal chessboard. Rows, columns and both diagonals wrap modulo N.',
        '[The On-Line Encyclopedia of Integer Sequences, A279402](https://oeis.org/A279402). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Andrei Zabolotskii contributed A279402. Christina M. Mynhardt published the construction in Theorem 8 of Upper Bounds for the Domination Numbers of Toroidal Queens Graphs (2003).',
    ),
    'oeis-a294249': Family(
        'Matchstick squares',
        'Minimize the number of unit matchsticks used by the union of the perimeters of one lattice square of each side length 1 through N. The edges are axis-parallel and coincident unit edges share a matchstick.',
        '[The On-Line Encyclopedia of Integer Sequences, A294249](https://oeis.org/A294249). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Robert P. Vermillion Jr. suggested the problem. Colin D. Wright contributed A294249. Benjamin Chaffin supplied the staging bounds and coordinates.',
    ),
    'oeis-a337747': Family(
        'Four-point circles',
        'Place N distinct points in the Euclidean plane to maximize the number of distinct circles that contain exactly four of the points.',
        '[The On-Line Encyclopedia of Integer Sequences, A337747](https://oeis.org/A337747). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Dmitry Kamenetsky contributed A337747. Zhao Hui Du published the ellipse construction. G. C. Greubel supplied the A008610 table. Lin, Makhul, Nassajian Mojarrad, Schicho, Swanepoel and de Zeeuw proved the corresponding odd-order optimum for sufficiently large N.',
    ),
    'oeis-a399138': Family(
        'No three in line in a cubic grid',
        'Maximize the number of points in an N by N by N cubic grid such that no three of them lie on a straight line.',
        '[The On-Line Encyclopedia of Integer Sequences, A399138](https://oeis.org/A399138). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).',
        'Aleksei Kudriashov published the bounds and witnesses attached to A399138.',
    ),
    "covering-design": Family(
        "Covering designs",
        "Minimize the number of k-element blocks needed to cover every t-element subset of v points.",
        "[La Jolla Coverings Repository](https://doi.org/10.5281/zenodo.24119701) by Daniel M. Gordon "
        "([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))",
        "Many contributors constructed the archived designs.",
        "The problem pages link to the active block lists. "
        "Attribution for La Jolla certificates accompanies each block list.",
    ),
    "hp-lattice-square": Family(
        "Hydrophobic–polar protein folding on the square lattice",
        "Embed each benchmark HP sequence as a self-avoiding walk on the square lattice. "
        "Minimize the negative number of nonconsecutive hydrophobic nearest-neighbour contacts.",
        "[Lesh, Mitzenmacher and Whitesides](https://www.merl.com/publications/docs/TR2003-07.pdf) · "
        "[Wüst and Landau](https://arxiv.org/abs/1207.3974)",
        "Ken A. Dill introduced the hydrophobic–polar model.",
        "The problem pages link to the original figures. An openly licensed tie accompanies 2D100b.",
    ),
    "hp-lattice-cubic-long": Family(
        "Long hydrophobic–polar protein folds on the cubic lattice",
        "Embed each long benchmark sequence as a self-avoiding walk on the simple cubic lattice. "
        "Minimize the negative number of nonconsecutive hydrophobic nearest-neighbour contacts.",
        "[Thachuk, Shmygelska and Hoos](https://doi.org/10.1186/1471-2105-8-342) · "
        "[Farris and Landau](https://doi.org/10.1016/j.physa.2021.125778)",
        "Thachuk and colleagues published the sequence mappings. "
        "Farris and Landau reported lower energies using replica-exchange Wang–Landau sampling.",
        "The problem pages link to each published benchmark energy and credit the openly licensed sequence.",
    ),
    "treebase-parsimony": Family(
        "Maximum parsimony on TreeBASE alignments",
        "Minimize the uniform-cost Fitch score of an unrooted binary tree on the taxa "
        "of each published alignment.",
        "[MPBoot Additional file 2](https://doi.org/10.1186/s12862-018-1131-3) · "
        "[TreeBASE](https://treebase.org/)",
        "Hoang and colleagues reported the benchmark scores.",
        "Each problem page credits the alignment deposit and links to its data attribution.",
    ),
    "dna-gc-rc": Family(
        "Constant-GC reverse-complement DNA codes",
        "Maximize the size of a quaternary code with the specified length and GC count. "
        "Distinct words and every word paired with any reverse complement must meet "
        "the minimum Hamming distance.",
        "[King's definition](https://doi.org/10.37236/1726) · "
        "[Gaborit and King's bounds table](https://rambutan.umassmed.edu/king/dnacodes.html)",
        "Problem pages credit the researchers who published each lower bound.",
        "Each problem page identifies the published threshold and credits the separate certificate.",
    ),
    "golomb-ruler": Family(
        "Golomb rulers",
        "Minimize the span of an integer ruler with N marks and no repeated distances.",
        "[Rokicki and Dogon](https://cube20.org/golomb/)",
        "Tomas Rokicki and Gil Dogon publish the lengths and marks.",
    ),
    "ramsey-lower": Family(
        "Two-colour Ramsey lower bounds",
        "Maximize the order of a red-blue complete graph with no blue K_s or red K_t.",
        "[Small Ramsey Numbers](https://doi.org/10.37236/21) · [Leaps in Bounds](https://leapsinbounds.org/)",
        "Individual records identify the collection and original construction.",
    ),
    "vdw-lower": Family(
        "Van der Waerden lower bounds",
        "Maximize the length of an r-coloured interval with no monochromatic k-term arithmetic progression.",
        "[Monroe](https://doi.org/10.61091/jcmcc128-19) · [Leaps in Bounds](https://leapsinbounds.org/)",
        "Individual records credit the authors of the explicit colourings.",
    ),
}

for q in (2, 3, 4):
    FAMILIES[f"linear-code-q{q}"] = Family(
        f"Linear codes over GF({q})",
        "Maximize minimum Hamming distance at the specified length n and dimension k.",
        "[CodeTables](https://www.codetables.de/BKLC/index.html)",
        "Markus Grassl maintains CodeTables. Individual records credit the constructors.",
        "CodeTables holds the source bounds and constructions. We link to those constructions because redistribution permission was not established.",
    )


def group_records(problem_records):
    groups = defaultdict(list)
    for slug, record in problem_records.items():
        if "family" in record:
            groups[record["family"]].append((slug, record))
    return groups


def page_path(family):
    return ROOT / "families" / f"{family}.md"


def sorted_params(record):
    return sorted(record["params"].items())


def render_page(family, instances):
    metadata = FAMILIES[family]
    lines = [
        f"# {metadata.title}",
        "",
        metadata.statement,
        "",
        f"{metadata.credit} The individual record holders are credited below. {metadata.source}",
        "",
        metadata.data,
        "",
        "| Parameters | Current best | Holder | Link |",
        "| --- | --- | --- | --- |",
    ]
    for slug, record in sorted(
        instances,
        key=lambda entry: [(key, natural(str(value))) for key, value in sorted_params(entry[1])],
    ):
        params = ", ".join(f"{key} = {value}" for key, value in sorted_params(record))
        lines.append(markdown_row((params, record["value"], holder_text(record),
                                   f"[Problem](../problems/{slug}/PROBLEM.md)")))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report missing or stale pages without writing")
    args = parser.parse_args()
    groups = group_records(records())
    stale = []
    for family, instances in sorted(groups.items()):
        path = page_path(family)
        rendered = render_page(family, instances)
        if path.is_file() and path.read_text(encoding="utf-8") == rendered:
            continue
        if args.check:
            stale.append(family)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(rendered, encoding="utf-8")
    if stale:
        parser.exit(1, "Run python3 tools/families.py for: " + ", ".join(stale) + "\n")
    print(f"{len(groups)} family pages")


if __name__ == "__main__":
    main()
