
from manim import *
import numpy as np
import math

# ============================================================
# EUCLIDEAN CONSTRUCTIONS
# Manim Community 0.22.1
#
# Un unico filmato:
#  1. Punto medio
#  2. Triangolo equilatero
#  3. Quadrato
#  4. Pentagono
#  5. Esagono
#  6. Ettagono: impossibilita'
#  7. Ottagono
#  8. Ennagono: impossibilita'
#  9. Decagono
# 10. Endecagono: impossibilita'
# 11. Dodecagono
#
# Le costruzioni numeriche utilizzano lunghezze
# esprimibili mediante operazioni euclidee.
# ============================================================

config.background_color = "#101827"

WHITE_ = "#F2F4F8"
BLUE_ = "#56B4E9"
GREEN_ = "#59D6A0"
YELLOW_ = "#FFD166"
RED_ = "#FF7777"
GRAY_ = "#8794A8"


def norm(v):
    return float(np.linalg.norm(v))


def unit(v):
    return v / norm(v)


def rot(v, angle):
    c, s = math.cos(angle), math.sin(angle)
    return np.array([
        c*v[0]-s*v[1],
        s*v[0]+c*v[1],
        0.0
    ])


def intersections(c1, r1, c2, r2):
    """Intersezioni esatte di due circonferenze nel piano."""
    v = c2-c1
    d = norm(v)

    if d < 1e-12:
        raise ValueError("Centri coincidenti")

    a = (r1*r1-r2*r2+d*d)/(2*d)
    h2 = r1*r1-a*a

    if h2 < -1e-9:
        raise ValueError("Circonferenze non incidenti")

    h = math.sqrt(max(0, h2))
    e = v/d
    p = c1+a*e
    n = np.array([-e[1], e[0], 0.0])

    return p+h*n, p-h*n


class CostruzioniEuclidee(Scene):

    def construct(self):
        self.intro()
        self.midpoint()
        self.equilateral()
        self.square()
        self.pentagon()
        self.hexagon()
        self.impossible(7, "HEPTAGON")
        self.octagon()
        self.impossible(9, "NONAGON")
        self.decagon()
        self.impossible(11, "HENDECAGON")
        self.dodecagon()
        self.outro()

    # --------------------------------------------------------
    # INTERFACCIA
    # --------------------------------------------------------

    def heading(self, number, name):
        title = Text(
            f"{number}. {name}",
            font_size=34,
            color=WHITE_
        ).to_edge(UP, buff=0.28)

        self.play(Write(title), run_time=0.8)
        return title

    def step(self, text):
        new = Text(
            text,
            font_size=21,
            color=WHITE_
        ).to_edge(DOWN, buff=0.28)

        if hasattr(self, "current_step"):
            self.play(
                ReplacementTransform(self.current_step, new),
                run_time=0.35
            )
        else:
            self.play(FadeIn(new), run_time=0.35)

        self.current_step = new

    def clear(self):
        self.play(
            *[FadeOut(m) for m in list(self.mobjects)],
            run_time=0.7
        )
        if hasattr(self, "current_step"):
            del self.current_step

    def dot(self, p, label=None, direction=DOWN):
        d = Dot(p, color=YELLOW_, radius=0.055)

        if label is None:
            self.play(FadeIn(d), run_time=0.25)
            return d

        t = MathTex(
            label,
            font_size=27,
            color=WHITE_
        ).next_to(d, direction, buff=0.12)

        self.play(FadeIn(d), FadeIn(t), run_time=0.35)
        return VGroup(d, t)

    def line(self, a, b, color=WHITE_, dashed=False):
        cls = DashedLine if dashed else Line
        obj = cls(
            a, b,
            color=color,
            stroke_width=2.7
        )
        self.play(Create(obj), run_time=0.75)
        return obj

    def circle(self, center, radius, color=BLUE_,
               opacity=0.58):
        obj = Circle(
            radius=radius,
            color=color,
            stroke_width=2.1,
            stroke_opacity=opacity
        ).move_to(center)

        self.play(Create(obj), run_time=1.15)
        return obj

    def polygon_edges(self, vertices, color=YELLOW_):
        edges = VGroup(*[
            Line(
                vertices[i],
                vertices[(i+1) % len(vertices)],
                color=color,
                stroke_width=4.3
            )
            for i in range(len(vertices))
        ])
        self.play(
            LaggedStart(
                *[Create(e) for e in edges],
                lag_ratio=0.15
            ),
            run_time=2.8
        )
        return edges

    def result(self, formula):
        t = MathTex(
            formula,
            font_size=35,
            color=YELLOW_
        ).move_to([0, -2.65, 0])
        self.play(Write(t), run_time=0.8)
        self.wait(1.2)

    # --------------------------------------------------------
    # COSTRUZIONE AUSILIARIA:
    # ASSE DI UN SEGMENTO
    # --------------------------------------------------------

    def perpendicular_bisector(
        self, a, b, radius_factor=0.72,
        draw_line=True
    ):
        d = norm(b-a)
        r = radius_factor*d

        c1 = self.circle(a, r, BLUE_)
        c2 = self.circle(b, r, GREEN_)

        p, q = intersections(a, r, b, r)

        dots = VGroup(
            Dot(p, color=RED_, radius=0.05),
            Dot(q, color=RED_, radius=0.05)
        )

        self.play(FadeIn(dots), run_time=0.3)

        axis = None
        if draw_line:
            axis = self.line(p, q, YELLOW_, dashed=True)

        return (a+b)/2, p, q, VGroup(c1, c2, dots), axis

    # --------------------------------------------------------
    # INTRODUZIONE
    # --------------------------------------------------------

    def intro(self):
        t = Text(
            "EUCLIDEAN CONSTRUCTIONS",
            font_size=42,
            color=BLUE_
        )

        s = Text(
            "Unmarked straightedge and compass",
            font_size=26,
            color=WHITE_
        ).next_to(t, DOWN, buff=0.35)

        self.play(Write(t), run_time=1.5)
        self.play(FadeIn(s))
        self.wait(1.5)
        self.clear()

    # --------------------------------------------------------
    # 1. PUNTO MEDIO
    # --------------------------------------------------------

    def midpoint(self):
        self.heading(1, "MIDPOINT")

        a = np.array([-1.8, 0.0, 0.0])
        b = np.array([ 1.8, 0.0, 0.0])

        self.step("Draw the given segment AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        self.step("Draw equal-radius circles from A and B")

        m, p, q, aux, axis = (
            self.perpendicular_bisector(a, b)
        )

        self.step("Their common chord is perpendicular to AB")
        self.dot(m, "M", DOWN)

        self.result("AM=MB")
        self.clear()

    # --------------------------------------------------------
    # 2. TRIANGOLO EQUILATERO
    # --------------------------------------------------------

    def equilateral(self):
        self.heading(2, "EQUILATERAL TRIANGLE")

        a = np.array([-1.55, -1.05, 0.0])
        b = np.array([ 1.55, -1.05, 0.0])
        s = norm(b-a)

        self.step("Draw the given segment AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        self.step("Draw a circle centered at A with radius AB")
        self.circle(a, s)

        self.step("Draw a circle centered at B with radius BA")
        self.circle(b, s, GREEN_)

        c, _ = intersections(a, s, b, s)
        self.step("Choose the upper intersection C")
        self.dot(c, "C", UP)

        self.step("Join AC and BC")
        self.line(a, c, YELLOW_)
        self.line(b, c, YELLOW_)

        self.result("AB=BC=CA")
        self.clear()

    # --------------------------------------------------------
    # 3. QUADRATO
    # --------------------------------------------------------

    def square(self):
        self.heading(3, "SQUARE")

        s = 2.65
        a = np.array([-1.3, -1.35, 0.0])
        b = a + np.array([s, 0, 0])

        self.step("Draw the given side AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        # Prolungamento BA verso sinistra:
        # L, A, B sono allineati e LA=AB.
        l = a + np.array([-s, 0, 0])

        self.step("Extend AB and mark L with LA = AB")
        self.line(l, a, GRAY_, dashed=True)
        self.dot(l, "L")

        # L'asse del segmento LB passa per A.
        self.step("Construct the perpendicular at A")
        _, p, q, _, _ = (
            self.perpendicular_bisector(l, b, 0.75, False)
        )
        self.line(q, p, YELLOW_, dashed=True)

        d = a + np.array([0, s, 0])

        self.step("Transfer length AB onto the perpendicular")
        self.circle(a, s)
        self.dot(d, "D", LEFT)

        # La parallela per B e la parallela per D
        # completano il quadrato.
        c = b + np.array([0, s, 0])

        self.step("Construct parallels through B and D")
        self.line(b, c, GREEN_)
        self.line(d, c, GREEN_)
        self.dot(c, "C", RIGHT)

        self.step("The four sides are equal")
        self.line(a, d, YELLOW_)
        self.line(a, b, YELLOW_)

        self.result("AB=BC=CD=DA")
        self.clear()

    # --------------------------------------------------------
    # SEZIONE AUREA
    #
    # Dato AB=s:
    #
    # M punto medio di AB
    # BP=s, BP perpendicolare ad AB
    # MP=sqrt(5)s/2
    # AX=AM+MP=phi*s
    #
    # phi=(1+sqrt(5))/2
    # --------------------------------------------------------

    def golden_ratio(self, a, b):
        s = norm(b-a)
        e = unit(b-a)
        n = rot(e, PI/2)

        m = (a+b)/2
        p = b+s*n

        self.step("Bisect AB to obtain M")
        self.dot(m, "M")

        self.step("Construct BP perpendicular to AB, BP = AB")
        self.line(b, p, GREEN_)
        self.dot(p, "P", RIGHT)

        self.step("Join M to P")
        self.line(m, p, BLUE_)

        mp = norm(p-m)
        self.step("Transfer MP onto the ray from M through B")
        self.circle(m, mp, BLUE_)

        x = m+mp*e

        self.dot(x, "X", DOWN)

        self.step("The constructed length AX is the golden ratio")
        self.line(a, x, YELLOW_)

        f = MathTex(
            r"AX=\varphi\,AB,\quad"
            r"\varphi=\frac{1+\sqrt5}{2}",
            font_size=31,
            color=YELLOW_
        ).move_to([0, -2.6, 0])

        self.play(Write(f))
        self.wait(1.1)
        self.play(FadeOut(f))

        return norm(x-a)

    # --------------------------------------------------------
    # 4. PENTAGONO
    #
    # Diagonale d=phi*s.
    # C: |AC|=d, |BC|=s
    # E: |AE|=s, |BE|=d
    # D: |AD|=|BD|=d
    # --------------------------------------------------------

    def pentagon(self):
        self.heading(4, "REGULAR PENTAGON")

        s = 2.05
        a = np.array([-s/2, -1.45, 0.0])
        b = np.array([ s/2, -1.45, 0.0])

        self.step("Start with the given side AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        d = self.golden_ratio(a, b)

        self.step("Construct C: AC = diagonal, BC = side")
        self.circle(a, d, BLUE_)
        self.circle(b, s, GREEN_)

        c, _ = intersections(a, d, b, s)
        self.dot(c, "C", RIGHT)

        self.step("Construct E: AE = side, BE = diagonal")
        self.circle(a, s, GREEN_)
        self.circle(b, d, BLUE_)

        e, _ = intersections(a, s, b, d)
        self.dot(e, "E", LEFT)

        self.step("Construct D from two diagonal-length circles")
        self.circle(a, d, BLUE_)
        self.circle(b, d, GREEN_)

        dpt, _ = intersections(a, d, b, d)
        self.dot(dpt, "D", UP)

        self.step("Join the five consecutive vertices")
        vertices = [a, b, c, dpt, e]
        self.polygon_edges(vertices)

        self.result(r"\frac{\text{diagonal}}{\text{side}}=\varphi")
        self.clear()

    # --------------------------------------------------------
    # COSTRUZIONE PER PASSI SU CIRCONFERENZA
    #
    # La circonferenza e' costruita con un centro
    # ottenuto geometricamente. I vertici sono
    # intersezioni di circonferenze di raggio s.
    # --------------------------------------------------------

    def walk_polygon(self, n, a, b, center, radius):
        self.step("Draw the circumcircle")
        self.circle(center, radius, BLUE_, 0.85)
        self.dot(center, "O", DOWN)

        vertices = [a, b]
        prev = a
        current = b

        self.step("Transfer the side length around the circle")

        for k in range(2, n):
            compass = self.circle(
                current, norm(b-a), GREEN_, 0.30
            )

            p, q = intersections(
                center, radius,
                current, norm(b-a)
            )

            # Scegli l'intersezione diversa dal vertice
            # precedente, in modo da proseguire lungo
            # la circonferenza.
            next_point = (
                p if norm(p-prev) > norm(q-prev) else q
            )

            vertices.append(next_point)

            self.play(
                FadeIn(
                    Dot(next_point, radius=0.045,
                        color=YELLOW_)
                ),
                run_time=0.18
            )

            self.play(FadeOut(compass), run_time=0.12)
            prev, current = current, next_point

        self.step("Join consecutive intersections")
        self.polygon_edges(vertices)
        return vertices

    # --------------------------------------------------------
    # 5. ESAGONO
    #
    # Il centro O e' una delle intersezioni delle
    # circonferenze di raggio AB centrate in A e B.
    # Il raggio circoscritto e' R=s.
    # --------------------------------------------------------

    def hexagon(self):
        self.heading(5, "REGULAR HEXAGON")

        s = 1.85
        a = np.array([-s/2, -1.45, 0])
        b = np.array([ s/2, -1.45, 0])

        self.step("Draw the given side AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        self.step("Intersect two circles of radius AB")
        self.circle(a, s, BLUE_)
        self.circle(b, s, GREEN_)

        o, _ = intersections(a, s, b, s)
        self.dot(o, "O", UP)

        self.step("The intersection O is the circumcenter")
        self.walk_polygon(6, a, b, o, s)

        self.result("R=s")
        self.clear()

    # --------------------------------------------------------
    # CASI NON COSTRUIBILI
    # --------------------------------------------------------

    def impossible(self, n, name):
        self.heading(n, f"REGULAR {name}")

        t = Text(
            "This regular polygon cannot be",
            font_size=29,
            color=RED_
        )
        u = Text(
            "constructed exactly using only",
            font_size=29,
            color=WHITE_
        )
        v = Text(
            "an unmarked straightedge and compass.",
            font_size=27,
            color=WHITE_
        )

        group = VGroup(t, u, v).arrange(
            DOWN, buff=0.26
        ).move_to(ORIGIN)

        self.play(
            LaggedStart(
                *[Write(x) for x in group],
                lag_ratio=0.3
            ),
            run_time=2.5
        )

        self.wait(2.2)
        self.clear()

    # --------------------------------------------------------
    # COSTRUZIONE PER BISEZIONE DI ARCHI
    #
    # Partiamo da un poligono costruibile di m lati.
    # Ogni arco viene bisecato mediante l'asse della
    # corda, ottenendo un poligono di 2m lati.
    #
    # Se il lato ottenuto e' t, il poligono viene
    # riportato al lato dato s mediante similitudine:
    #
    #             R'/R = s/t
    #
    # Il rapporto e' costruibile con il teorema
    # di Talete (rette parallele).
    # --------------------------------------------------------

    def doubled_polygon(self, n, number, name):
        self.heading(number, name)

        m = n//2
        s = 1.6

        # Raggio del poligono iniziale:
        # quadrato: s/sqrt(2)
        # esagono: s
        r0 = s/(2*math.sin(PI/m))

        o = np.array([0, 0.35, 0])
        start = -PI/2-PI/m

        base = [
            o+r0*np.array([
                math.cos(start+2*PI*k/m),
                math.sin(start+2*PI*k/m),
                0
            ])
            for k in range(m)
        ]

        self.step(
            f"First construct a regular {m}-gon"
        )

        self.circle(o, r0, BLUE_, 0.75)
        self.polygon_edges(base, GREEN_)

        self.step("Bisect every arc using its chord bisector")

        refined = []

        for k in range(m):
            a = base[k]
            b = base[(k+1) % m]

            refined.append(a)

            mid = (a+b)/2
            radial = unit(mid-o)

            # La retta dal centro al punto medio della
            # corda biseca l'arco minore.
            arc_mid = o+r0*radial

            bisector = DashedLine(
                mid, arc_mid,
                color=YELLOW_,
                stroke_width=2
            )

            self.play(Create(bisector), run_time=0.22)

            self.play(
                FadeIn(
                    Dot(
                        arc_mid,
                        radius=0.045,
                        color=RED_
                    )
                ),
                run_time=0.18
            )

            refined.append(arc_mid)

        self.step(
            f"The arc bisectors give {n} equally spaced vertices"
        )

        self.polygon_edges(refined, YELLOW_)

        # Il nuovo lato t e' minore del lato dato s.
        t = norm(refined[1]-refined[0])
        scale = s/t
        r1 = r0*scale

        self.step(
            "Use similar triangles to transfer the given side"
        )

        # Diagramma schematico della proporzione
        # fra lato e raggio. Tutte le lunghezze
        # derivano dalla similitudine euclidea.
        formula = MathTex(
            r"\frac{R'}{R}=\frac{s}{t}",
            font_size=38,
            color=YELLOW_
        ).to_edge(DOWN, buff=0.48)

        self.play(Write(formula))
        self.wait(1.0)

        self.step(
            "Scale the circumradius so the new side equals AB"
        )

        # Per mantenere il poligono finale nel quadro
        # utilizziamo una scala grafica uniforme.
        display_scale = min(1.0, 2.25/r1)
        display_radius = r1*display_scale

        final_vertices = [
            o+display_radius*unit(p-o)
            for p in refined
        ]

        final_circle = Circle(
            radius=display_radius,
            color=BLUE_,
            stroke_width=2.5
        ).move_to(o)

        final_edges = VGroup(*[
            Line(
                final_vertices[k],
                final_vertices[(k+1) % n],
                color=YELLOW_,
                stroke_width=4
            )
            for k in range(n)
        ])

        self.play(
            FadeOut(formula),
            FadeOut(*[
                x for x in list(self.mobjects)
                if isinstance(x, (Line, DashedLine, Circle, Dot))
                or isinstance(x, VGroup)
            ]),
            run_time=0.6
        )

        self.play(Create(final_circle))
        self.play(
            LaggedStart(
                *[Create(e) for e in final_edges],
                lag_ratio=0.1
            ),
            run_time=2.2
        )

        self.step(
            f"Completed: regular {n}-gon"
        )
        self.wait(1.5)
        self.clear()

    # --------------------------------------------------------
    # 7. OTTAGONO
    # --------------------------------------------------------

    def octagon(self):
        self.doubled_polygon(
            8, 7, "REGULAR OCTAGON"
        )

    # --------------------------------------------------------
    # 9. DECAGONO
    #
    # Per il decagono:
    #
    # s = 2R sin(18 gradi)
    # 2sin(18 gradi) = 1/phi
    #
    # dunque R=phi*s.
    #
    # Il raggio e' costruito mediante la sezione
    # aurea. Il centro e' l'intersezione di due
    # circonferenze di raggio R centrate in A e B.
    # --------------------------------------------------------

    def decagon(self):
        self.heading(9, "REGULAR DECAGON")

        s = 1.35
        a = np.array([-s/2, -1.65, 0])
        b = np.array([ s/2, -1.65, 0])

        self.step("Draw the given side AB")
        self.line(a, b)
        self.dot(a, "A")
        self.dot(b, "B")

        r = self.golden_ratio(a, b)

        self.step("For a decagon, R equals the golden diagonal")
        self.circle(a, r, BLUE_)
        self.circle(b, r, GREEN_)

        o, _ = intersections(a, r, b, r)

        self.step("Intersect the radius circles to obtain O")
        self.dot(o, "O", UP)

        self.walk_polygon(10, a, b, o, r)

        self.result(r"R=\varphi s")
        self.clear()

    # --------------------------------------------------------
    # 11. DODECAGONO
    # --------------------------------------------------------

    def dodecagon(self):
        self.doubled_polygon(
            12, 11, "REGULAR DODECAGON"
        )

    # --------------------------------------------------------
    # CONCLUSIONE
    # --------------------------------------------------------

    def outro(self):
        t = Text(
            "GAUSS-WANTZEL THEOREM",
            font_size=38,
            color=BLUE_
        )

        s = Text(
            "Exact straightedge-and-compass constructibility",
            font_size=24,
            color=WHITE_
        ).next_to(t, DOWN, buff=0.35)

        self.play(Write(t))
        self.play(FadeIn(s))
        self.wait(2.5)
        self.clear()

